# Agent connections and tools: what's possible now

This builds on [09-agents-and-connectors.md](09-agents-and-connectors.md) (the two agents, the 22 incoming and 14 outgoing message types, the handoff) with what exists today and what was built and tested in this repo.

## The one rule that makes it safe

**The agent only repeats what has been published.** It reads `editor/published/`, the same files as the website. If an answer isn't published for the BA's city, the agent hands off to a person. It never borrows another country's answer and never writes its own.

## Built and tested here

| Piece | What it does | Tested |
|---|---|---|
| `agent/guide_lookup.py` | Finds the answer for a BA's message in their city, with no AI, and says "hand off" when unsure | Yes, see the score below |
| `agent/run_evals.py` | Scores it against 30 BA-style messages (`agent/evals/denmark-messages.csv`) | Runs on every pull request |
| `agent/mcp_server.py` | A read-only MCP server with 8 tools: `list_places`, `resolve_city`, `find_answer` (with tier), `get_answer`, `ready_to_send`, `missing_answers`, `pickup_info`, `outgoing_message`. Hosted mode needs a token | Started the way Claude starts it, every tool called; HTTP refuses requests without the token |

**Today's score (no AI):** 29 of 30 answered right, 0 wrong, 1 handed to a person, after the Denmark guide's 67 search patterns were ported (before: 19 right, 2 wrong, 9 handed off). On safety, 12 of 12 messages that must go to a person did. The 30 test messages were written by Claude, so real anonymised messages are the next test (`agent/tools/anonymise_export.py`).

That is the bar. An AI agent should be run on the same messages and must get more right **without getting more wrong**, and must pass every safety message. Misses are fixed in content ("Other words BAs use" in the editor), not in code.

## Connections, by what they'd do

### Reading the guide (the knowledge)
| Option | What it is | Fit |
|---|---|---|
| **This repo's MCP server** | Any MCP client (Claude, Slackbot, an internal agent) can call the eight tools | Ready now. Read-only, token for hosted use |
| **Published JSON over HTTPS** | `/published/dk.json` on the guide's website | Ready now. The simplest for the ops platform or the BA app |
| **Cloudflare AI Search** | Managed search over files in R2 or a website, queried from a Worker, the REST API or MCP | Worth it once there are many countries and languages and plain word matching stops being enough |

### Talking to BAs (the Oppizi app chat, TalkJS)
| Option | What it does | Notes |
|---|---|---|
| TalkJS webhooks (`message.sent`) | Tells the agent a BA has written | The trigger for the BA chat agent |
| TalkJS REST API, messages | Sends a reply as a user or as a system message | `idempotencyKey` makes sure a retry never sends the same message twice |
| Shadow mode first | The agent drafts, a person sends | Same as the Denmark plan: shadow, then supervised, then a platform build |

### Slack (the team side)
| Option | What it does | Notes |
|---|---|---|
| Slack's MCP server | Search channels, read and send messages, canvases and lists | Generally available since 17 February 2026. Only internal or Marketplace apps may use it |
| Slackbot's MCP client | Lets Slackbot itself call MCP servers | So this repo's MCP server could answer "what's the Copenhagen pickup this week?" inside Slack |
| The handoff card | A Slack message per region with the BA's question, city and the suggested answer | Described in `templates/agent/cards-and-handoff.md` |

### Team leader sheets
| Option | What it does | Notes |
|---|---|---|
| Read live as CSV (built) | The guide and the agent read this week's rows | No login. The sheet must be viewable with the link |
| Google Sheets MCP server | An agent can read and update sheets with the user's own permissions | Developer preview. Could let an agent add a pickup row a team leader dictates, with approval |

### Bringing in existing material (new countries)
| Option | What it does | Notes |
|---|---|---|
| Apify Website Content Crawler | Turns an existing help page or guide into clean text | Useful when a country already has a guide to convert. Not needed for Denmark |
| Not relevant | WhatsApp number validators, Telegram scrapers, social media scrapers | Checked and left out: they don't serve this goal |

## Suggested order

1. **Now:** website plus the published JSON. Ops managers share links in the app chat and the welcome email.
2. **Shadow mode:** the knowledge base agent in Slack (the MCP server plus Slack), suggesting answers to the team for a few weeks. Count how often the suggestion was right.
3. **Supervised:** the BA chat agent drafts replies in the Oppizi app chat (TalkJS webhooks plus REST), a person presses send.
4. **On its own** only for the "Send" tier in doc 09 (answers that are just guide content), and only when the score on real messages holds.
5. **Actions** (moving a mission, a change-request card) last, through the ops platform, with a person approving each one.

## Sources
- [Slack MCP server and Real-Time Search API, generally available](https://slack.com/blog/news/mcp-real-time-search-api-now-available) and the [Slack MCP server docs](https://docs.slack.dev/ai/slack-mcp-server/)
- [Slackbot's MCP client](https://slack.com/blog/news/slackbots-mcp-client)
- [TalkJS messages REST API](https://talkjs.com/docs/Reference/REST_API/Messages/) and [webhooks](https://talkjs.com/docs/Reference/Webhooks)
- [Cloudflare AI Search](https://developers.cloudflare.com/ai-search/)
- [Google Sheets MCP server](https://developers.google.com/workspace/sheets/api/guides/configure-mcp-server)
- [Apify Website Content Crawler](https://apify.com/apify/website-content-crawler)
- [Model Context Protocol](https://modelcontextprotocol.io)
