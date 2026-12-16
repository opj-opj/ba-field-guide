"""A read-only MCP server for the BA Field Guide, so any agent (a Slack bot, Claude, the ops platform's own agent)
can use the published guide as its one source of truth.

    pip install mcp
    python3 agent/mcp_server.py                      # stdio, for Claude Desktop or Claude Code
    python3 agent/mcp_server.py --http               # streamable HTTP on port 8000, for a hosted agent

Tools (all read-only, all from editor/published/, so an agent can only repeat approved answers):
  list_places         countries and cities in the guide, with how many answers each has ready
  find_answer         the best answer for a BA's message in their city, or a hand-off when it isn't sure
  get_answer          one answer in full, by its link name
  missing_answers     what a city is still missing (for the knowledge base agent and the ops manager)
  pickup_info         how pickups work in a city and where this week's times come from
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import guide_lookup as G

try:                                    # mcp 2.x
    from mcp.server.mcpserver import MCPServer as Server
except ImportError:                     # mcp 1.x
    from mcp.server.fastmcp import FastMCP as Server

server = Server('ba-field-guide', instructions=(
    'Answers for brand ambassadors (BAs), by city. Always pass the BA\'s city. Only repeat what the tools return. '
    'If find_answer says handoff, do not guess: pass the conversation to a person.'))

def _countries():
    out = {}
    for p in sorted(os.listdir(G.PUB)):
        if p.endswith('.json') and p not in ('index.json', 'ids.lock.json'):
            out[p[:-5]] = json.load(open(os.path.join(G.PUB, p), encoding='utf-8'))
    return out

@server.tool()
def list_places() -> dict:
    """Countries and cities in the guide, with answers ready out of the total each city needs."""
    return {cc: {'country': d['country']['name'], 'cities': {k: f"{c['ready']} of {c['total']} ready" for k, c in d['cities'].items()}}
            for cc, d in _countries().items()}

@server.tool()
def find_answer(city: str, message: str) -> dict:
    """Find the published answer for a BA's message. city is the city link name, for example copenhagen.
    Returns the answer with its link, up to two alternatives, and handoff=true when a person should reply."""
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
def missing_answers(city: str) -> dict:
    """What a city is still missing, and why, so the right owner can write it."""
    _, c = G.load_city(city)
    return {'ready': c['ready'], 'total': c['total'], 'missing': c['missing']}

@server.tool()
def pickup_info(city: str) -> dict:
    """How pickups work in a city: the team leader sheet that holds this week's times, or the fixed weekly times."""
    _, c = G.load_city(city)
    return {'method': c['pickup_method'], 'team_leader_sheet': c['pickup_sheet'], 'fixed_times': c['pickups'],
            'note': 'With a sheet, read this week\'s rows from it (Type, Day or date, Start, End, Note).' if c['pickup_sheet'] else ''}

if __name__ == '__main__':
    server.run('streamable-http' if '--http' in sys.argv else 'stdio')
