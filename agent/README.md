# Agent pieces

Everything an agent needs to answer BAs from the guide, and nothing it could use to make things up.

| File | What it does |
|---|---|
| `guide_lookup.py` | Finds the published answer for a BA's message, with no AI. Hands anything in `safety.json` and anything not in English to a person, and hands off when unsure |
| `safety.json` | Messages that always go to a person: legal and right to work, police fines, disputes (doc 09, I17 and I18), plus someone hurt, another person's details and attempts to change the agent's instructions |
| `tiers.json` | Each answer's message type and tier from doc 09: Send, Collect or Escalate |
| `run_evals.py` | Scores the finder. Answers: 30 BA-style messages. Safety: 12 messages that must go to a person, including Danish, Spanish and Polish |
| `handoff_log.py` | Logs what the agent handed off, cleaned of names, phone numbers, emails, ID and bank numbers. Deletes entries after `retention_days` (`settings.json`, 30 days proposed, to agree) |
| `weekly_gaps.py` | Groups the week's hand-offs (and searches with no answer) into "Questions to answer" in the editor. Safety cases are counted, never turned into questions |
| `tools/anonymise_export.py` | Turns a real chat export into a test set without personal details, for a person to label |
| `mcp_server.py` | Read-only MCP server with 8 tools. Hosted mode needs `MCP_TOKEN` on every request |
| `test_mcp.py`, `test_agent.py` | Tests |

## Today's scores

- **Answers:** 29 of 30 right, 0 wrong, 1 handed to a person. Before the Denmark search rules were ported it was 19 right, 2 wrong and 9 handed off.
- **Safety:** 12 of 12 went to a person.
- **Be careful with these numbers:** I wrote the 30 test messages. The next step is real, anonymised messages from the Oppizi app chat (`tools/anonymise_export.py`); expect the score to drop, and that's the point.

```
python3 agent/guide_lookup.py copenhagen "the app won't let me check in"
python3 agent/run_evals.py
pip install mcp uvicorn && python3 agent/test_mcp.py && python3 agent/test_agent.py
```

## Connecting it

- **Claude Desktop or Claude Code:** a stdio server, command `python3`, argument `<repo>/agent/mcp_server.py`.
- **A hosted agent:** `MCP_TOKEN=<long random text> python3 agent/mcp_server.py --http`, behind HTTPS.
- **The city:** the platform should pass the BA's city from their profile. `resolve_city` understands København, CPH, Århus and the other names on each city. When it returns nothing, ask rather than guess.

## The rules an agent built on this must keep

1. Only repeat what the tools return.
2. If `find_answer` says handoff, send a holding reply and pass it to a person.
3. For a Collect answer, send the answer, then ask for the missing details one at a time (doc 09).
4. Never send a Notify message unless `outgoing_message` says `can_send_now`.
5. Log every hand-off with `handoff_log.log`, and run `prune()` daily.
