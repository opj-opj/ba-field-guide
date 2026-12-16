"""Starts the MCP server the way Claude would (stdio) and calls each tool.  python3 agent/test_mcp.py"""
import asyncio, json, os, sys
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
HERE = os.path.dirname(os.path.abspath(__file__))
async def main():
    params = StdioServerParameters(command=sys.executable, args=[os.path.join(HERE, 'mcp_server.py')])
    async with stdio_client(params) as (r, w):
        async with ClientSession(r, w) as s:
            await s.initialize()
            tools = [t.name for t in (await s.list_tools()).tools]
            print('tools:', tools)
            def text(res): return json.loads(res.content[0].text)
            places = text(await s.call_tool('list_places', {}))
            print('places:', json.dumps(places)[:200])
            f = text(await s.call_tool('find_answer', {'city': 'copenhagen', 'message': "the app won't let me check in"}))
            print('find_answer:', f['answer']['id'], '| handoff:', f['handoff'], '|', f['answer']['link'])
            m = text(await s.call_tool('missing_answers', {'city': 'new-york'}))
            print('missing in New York:', m['ready'], 'of', m['total'])
            p = text(await s.call_tool('pickup_info', {'city': 'aalborg'}))
            print('pickup_info aalborg:', p['method'], bool(p['team_leader_sheet']))
            ok = set(tools) == {'list_places', 'find_answer', 'get_answer', 'missing_answers', 'pickup_info'} and f['answer']['id'] == 'cant-check-in' and m['total'] == 29
            print('all passed' if ok else 'FAILED'); return 0 if ok else 1
sys.exit(asyncio.run(main()))
