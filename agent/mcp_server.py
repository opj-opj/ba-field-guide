"""A read-only MCP server for the BA Field Guide, so any agent (a Slack bot, Claude, the ops platform's own agent)
uses the published guide as its one source of truth.

    pip install mcp
    python3 agent/mcp_server.py                       # stdio, for Claude Desktop or Claude Code (on your own computer)
    MCP_TOKEN=<long random text> python3 agent/mcp_server.py --http    # hosted: every request needs that token

Tools (all read-only; an agent can only repeat approved content):
  list_places       countries and cities, with how many answers each has ready
  resolve_city      the guide's city for a name the platform or a BA uses (København, CPH, Århus)
  find_answer       the best answer for a BA's message in their city, its tier (Send, Collect, Escalate), or a hand-off
  get_answer        one answer in full
  ready_to_send     the messages a BA can copy for an answer, with who to send them to
  missing_answers   what a city is still missing (for the knowledge base agent and the ops manager)
  pickup_info       how pickups work in a city, and where this week's times come from
  outgoing_message  a Notify message (O1 to O14) and whether the agent may send it on its own
"""
import hmac, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import guide_lookup as G

try:                                    # mcp 2.x
    from mcp.server.mcpserver import MCPServer as Server
except ImportError:                     # mcp 1.x
    from mcp.server.fastmcp import FastMCP as Server

PRIV = os.path.join(G.REPO, 'editor', 'build', 'private.json')
def _private():
    return json.load(open(PRIV, encoding='utf-8')) if os.path.exists(PRIV) else {'sheets': {}, 'outgoing': {}}

server = Server('ba-field-guide', instructions=(
    "Answers for brand ambassadors (BAs), by city. Always pass the BA's city. Only repeat what the tools return. "
    'If find_answer says handoff, do not guess: pass the conversation to a person with a holding reply. '
    'Never send an outgoing message unless outgoing_message says can_send_now is true.'))

@server.tool()
def list_places() -> dict:
    """Countries and cities in the guide, with answers ready out of the total each city needs."""
    return {cc: {'country': d['country']['name'], 'cities': {k: f"{c['ready']} of {c['total']} ready" for k, c in d['cities'].items()}}
            for cc, d in G._countries().items()}

@server.tool()
def resolve_city(name: str) -> dict:
    """The guide's city code for a city name (any spelling the platform or a BA uses). city is null when unknown: ask, don't guess."""
    return {'city': G.resolve_city(name)}

@server.tool()
def find_answer(city: str, message: str) -> dict:
    """Find the published answer for a BA's message. city is the city link name, for example copenhagen.
    Returns the answer and link, up to two alternatives, its tier, and handoff=true when a person should reply."""
    return G.find(city, message)

@server.tool()
def get_answer(city: str, answer_id: str) -> dict:
    """One published answer in full (short answer, steps, good to know, link) for a city."""
    _, c = G.load_city(city)
    for a in c['answers']:
        if a['id'] == answer_id:
            return dict(a, link=G.SITE + '/#' + a['link'])
    missing = [m for m in c['missing'] if m['id'] == answer_id]
    return {'missing': True, 'why': missing[0]['why'] if missing else 'no answer with that link name'}

@server.tool()
def ready_to_send(city: str, answer_id: str) -> dict:
    """The ready-to-send messages for an answer: what the BA copies, who to send it to and when."""
    d, c = G.load_city(city)
    keys = next((a['messages'] for a in c['answers'] if a['id'] == answer_id), [])
    return {'messages': [m for m in d['messages'] if m['key'] in keys]}

@server.tool()
def missing_answers(city: str) -> dict:
    """What a city is still missing, and why, so the right owner can write it."""
    _, c = G.load_city(city)
    return {'ready': c['ready'], 'total': c['total'], 'missing': c['missing']}

@server.tool()
def pickup_info(city: str) -> dict:
    """How pickups work in a city: the team leader sheet that holds this week's times, or the fixed weekly times."""
    d, c = G.load_city(city)
    code = city if city in d['cities'] else G.resolve_city(city)
    key = f"{d['country']['code']}/{code}"
    sheet = _private()['sheets'].get(key)
    return {'method': c['pickup_method'], 'fixed_times': c['pickups'],
            'team_leader_sheet_csv': f'https://docs.google.com/spreadsheets/d/{sheet}/gviz/tq?tqx=out:csv&sheet=Pickups' if sheet else None,
            'site_api': f'{G.SITE}/api/pickups/{key}' if sheet else None,
            'note': "With a sheet, read this week's rows from it (Type, Day or date, Start, End, Note)." if sheet else ''}

@server.tool()
def outgoing_message(country: str, message_type: str) -> dict:
    """A Notify message (O1 to O14, doc 09) for a country. can_send_now is true only when it is approved AND marked
    for the agent. Otherwise draft it for a person."""
    for o in _private()['outgoing'].get(country, []):
        if o['type'] == message_type:
            return dict(o, can_send_now=o['status'] == 'approved' and o['sent_by'] == 'agent')
    return {'error': f'No {message_type} for {country}'}

def http_app():
    token = os.environ.get('MCP_TOKEN', '')
    if len(token) < 24:
        raise SystemExit('Set MCP_TOKEN to a long random value (24+ characters) before serving over HTTP.')
    inner = server.streamable_http_app()
    async def app(scope, receive, send):    # every HTTP request must carry "Authorization: Bearer <MCP_TOKEN>"
        if scope['type'] == 'http':
            auth = dict(scope.get('headers', [])).get(b'authorization', b'').decode()
            if not hmac.compare_digest(auth, f'Bearer {token}'):
                await send({'type': 'http.response.start', 'status': 401, 'headers': [(b'content-type', b'text/plain')]})
                await send({'type': 'http.response.body', 'body': b'Unauthorized'})
                return
        await inner(scope, receive, send)
    return app

if __name__ == '__main__':
    if '--http' in sys.argv:
        import uvicorn
        uvicorn.run(http_app(), host=os.environ.get('HOST', '127.0.0.1'), port=int(os.environ.get('PORT', '8000')))
    else:
        server.run('stdio')
