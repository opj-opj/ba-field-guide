"""Starts the MCP server the way Claude would (stdio) and calls each tool, then checks the HTTP mode needs its token.
    python3 agent/test_mcp.py"""
import asyncio, json, os, subprocess, sys, time, urllib.request, urllib.error
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
HERE = os.path.dirname(os.path.abspath(__file__))
fails = 0
def ok(c, m):
    global fails; fails += not c; print(('PASS ' if c else 'FAIL ') + m)
async def main():
    params = StdioServerParameters(command=sys.executable, args=[os.path.join(HERE, 'mcp_server.py')])
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            tools = {t.name for t in (await s.list_tools()).tools}
            ok(tools == {'list_places', 'resolve_city', 'find_answer', 'get_answer', 'ready_to_send', 'missing_answers', 'pickup_info', 'outgoing_message'}, 'All 8 tools are there')
            call = lambda n, a: s.call_tool(n, a)
            t = lambda res: json.loads(res.content[0].text)
            f = t(await call('find_answer', {'city': 'copenhagen', 'message': "the app won't let me check in"}))
            ok(f['answer']['id'] == 'cant-check-in' and f['tier'] == 'Collect', 'find_answer: "the app won\'t let me check in" -> cant-check-in, tier Collect')
            h = t(await call('find_answer', {'city': 'København', 'message': 'I got hurt on my mission'}))
            ok(h['handoff'] and h['tier'] == 'Escalate', 'find_answer: someone hurt goes to a person (and "København" is understood)')
            m = t(await call('ready_to_send', {'city': 'aarhus', 'answer_id': 'cant-check-in'}))
            ok(len(m['messages']) == 2, 'ready_to_send: both check-in messages (in hours, and the weekend manual check-in)')
            ok(t(await call('missing_answers', {'city': 'new-york'}))['total'] == 29, 'missing_answers: New York 13 of 29')
            p = t(await call('pickup_info', {'city': 'aalborg'}))
            ok(p['method'] == 'team-leader' and p['team_leader_sheet_csv'], 'pickup_info: Aalborg reads its team leader sheet')
            o = t(await call('outgoing_message', {'country': 'dk', 'message_type': 'O10'}))
            ok(o['can_send_now'] is False and o['sent_by'] == 'person', 'outgoing_message: O10 (results nudge) is never sent by the agent')
asyncio.run(main())
env = dict(os.environ, MCP_TOKEN='t' * 32, PORT='8765')
srv = subprocess.Popen([sys.executable, os.path.join(HERE, 'mcp_server.py'), '--http'], env=env, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
time.sleep(3)
def post(token):
    req = urllib.request.Request('http://127.0.0.1:8765/mcp', data=b'{"jsonrpc":"2.0","id":1,"method":"tools/list"}', method='POST',
                                 headers={'content-type': 'application/json', 'accept': 'application/json, text/event-stream', **({'authorization': 'Bearer ' + token} if token else {})})
    try: return urllib.request.urlopen(req, timeout=5).status
    except urllib.error.HTTPError as e: return e.code
ok(post(None) == 401, 'HTTP mode: a request without the token is refused')
ok(post('t' * 32) != 401, 'HTTP mode: a request with the token gets through')
srv.terminate()
r = subprocess.run([sys.executable, os.path.join(HERE, 'mcp_server.py'), '--http'], env=dict(os.environ, MCP_TOKEN='short'), capture_output=True, text=True)
ok(r.returncode != 0, 'HTTP mode: will not start without a long token')
print('all passed' if not fails else f'{fails} failed'); sys.exit(1 if fails else 0)
