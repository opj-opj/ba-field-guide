# Agent pieces

Everything an agent needs to answer BAs from the guide, and nothing it could use to make things up.

| File | What it does |
|---|---|
| `guide_lookup.py` | Finds the published answer for a BA's message in their city. No AI. Says "hand off" when unsure. |
| `run_evals.py` + `evals/denmark-messages.csv` | Scores it against 30 BA-style messages. Today: 19 right, 2 wrong, 9 handed to a person; the right answer is in the top 3 for 28 of 30. |
| `mcp_server.py` | A read-only MCP server, so Claude, a Slack bot or the ops platform's agent can use the guide: `list_places`, `find_answer`, `get_answer`, `missing_answers`, `pickup_info`. |
| `test_mcp.py` | Starts the server the way Claude would and calls every tool. |

```
python3 agent/guide_lookup.py copenhagen "the app won't let me check in"
python3 agent/run_evals.py
pip install mcp && python3 agent/test_mcp.py
```

To add it to Claude Desktop or Claude Code: a stdio server with command `python3` and argument
`<repo>/agent/mcp_server.py`. For a hosted agent, `python3 agent/mcp_server.py --http`.

Why a no-AI finder first: it sets the bar. Any AI agent should be measured on the same test messages and must
answer more of them right without answering more of them wrong. A wrong answer sent to a BA costs more than a
hand-off. See `docs/16-agent-connections-and-tools.md`.
