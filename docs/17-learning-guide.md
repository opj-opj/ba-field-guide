# Learning guide: the ideas behind this, in plain words

For Olivia. Each idea is something this repo actually does, so it can be shown, not just described.

## The ideas

| Idea | Plain words | Where it is here |
|---|---|---|
| **Single source of truth** | One place holds the answers. The website, the agent and any app read from it, so they never disagree | `editor/published/` |
| **Structured content** | Answers are stored as fields (question, short answer, steps), not as pages. The same answer can then be shown on a site, sent in a chat, or read by an agent | `editor/content/shared/*.json` |
| **Shared core plus local layer** | Write once, change only what's different. Resolution order: city > country > shared | `editor/tools/publish.py` |
| **Git-based CMS** | The editor saves to files in git, so every change has a history, an author and an undo | `editor/admin/` (Decap CMS) |
| **Editorial workflow** | Draft > In review > Ready. Under the hood each draft is a pull request | The board in the editor |
| **Guardrails as checks** | Rules a script enforces on every change, instead of rules people remember | `publish.py --check`, `.github/workflows/checks.yml` |
| **CI (continuous integration)** | The checks run automatically on every proposed change. Red cross means "can't publish" | GitHub Actions |
| **Static site with live data** | The site is built once on publish, and only the fast-changing part (pickups) is read live, through a small server function so the sheet links stay private | `editor/tools/build_site.py`, `functions/api/pickups/` |
| **Building blocks** | Reusable parts each country switches on and orders, with a few locked for safety | `content/blocks.json`, `site-src/app.js`, `#/blocks` |
| **Guardrails as code** | Rules a check enforces, each with its reason, instead of rules people remember | `content/wording-rules.json`, `publish.py` |
| **Safety evals** | Messages that must always go to a person, tested on every change. Allowed failures: none | `agent/evals/must-hand-off.csv` |
| **Personal data handling** | Clean before storing, keep for a set time, never commit logs | `agent/handoff_log.py`, decision D6 |
| **Provenance** | Every ported value says where it came from, and the port can be re-run safely | `editor/tools/port_denmark.py` |
| **Offline first** | A service worker keeps the guide working on a weak signal | `editor/site-src/sw.js` |
| **MCP (Model Context Protocol)** | A standard plug so any AI agent can use a tool or data source. Write the server once and Claude, Slackbot or another agent can use it | `agent/mcp_server.py` |
| **RAG (retrieval-augmented generation)** | The agent looks up the right answer first, then replies using only that. It cuts made-up answers | The agent's `find_answer`; Cloudflare AI Search later |
| **Evals** | A fixed set of test questions with the right answers, so changes can be scored rather than argued about | `agent/run_evals.py` |
| **Baseline before AI** | Measure the simple version first. AI has to beat it to be worth it | 29 right, 0 wrong, 1 hand-off, with no AI (19 right before the Denmark search rules) |
| **Human in the loop / shadow mode** | The agent suggests, a person decides, until the numbers show it can be trusted | doc 09 tiers and doc 16 order |
| **Idempotency** | Sending the same request twice has the same effect as once, so a retry never double-sends a message to a BA | TalkJS `idempotencyKey` |
| **Webhooks** | The other system calls you when something happens (a BA writes), instead of you checking every minute | TalkJS `message.sent` |
| **Stable IDs and redirects** | A link name never changes once published, so links in old messages still work | the `ids.lock.json` check |

## Things you can now say, and back up

- "I designed the content so it's written once and every country only changes what's different. The publish step resolves city over country over shared, and the report shows each city's gaps, exactly matching the AI team's own counts."
- "Nothing goes live without approval, and the guardrails aren't a policy document: they're checks that refuse a phone number in an answer or a broken link before it can be published."
- "I set a no-AI baseline and an eval set before adding AI. Porting the Denmark guide's search rules took it from 19 to 29 of 30 right, with none wrong, and every safety message goes to a person. An AI agent has to beat that on the same tests."
- "The guide's links to team leader sheets never reach the browser: a small server function reads them."
- "Every BA message the agent logs is cleaned of personal details and deleted after a set time."
- "The agent can only repeat published content. If a city doesn't have the answer, it hands off. That's how you make an agent safe to put in front of a freelance workforce."
- "I exposed the guide as an MCP server, so Slack, Claude or the ops platform's agent can use the same five tools without a custom integration each."
- "The team leaders keep their own pickup sheets; the guide reads this week's rows live. No double entry."

## How to keep learning from it (small exercises)

1. **Fix a miss.** Run `python3 agent/run_evals.py`, take the one hand-off ("where do i collect my flyers"), add the missing words to the pickup answer under "Other words BAs use", run it again. That is the improve-measure loop.
2. **Add a test message** from a real BA question (anonymised) to `agent/evals/denmark-messages.csv`. The eval set should grow from real questions, not invented ones.
3. **Break a rule on purpose.** Put a phone number in an answer and run `python3 editor/tools/publish.py --check`. See the refusal. That's a guardrail.
4. **Add a pretend country** in the editor (section 4) with only two amounts filled in, publish, and read the report. That's the new-country onboarding flow.
5. **Connect the MCP server to Claude Desktop** and ask "what's missing for New York?".

## Capabilities that could come next

| Capability | What it would take |
|---|---|
| Building blocks per country (doc 11) | A "blocks" section in the editor, and the website reading which blocks each country shows |
| Answers in a country's own language | Translated fields in the editor, and a language per city |
| "Questions we couldn't answer" report | Log the agent's hand-offs, group them weekly, and suggest new answers as pull requests |
| BA feedback ("did this help?") | A thumbs up or down under each answer, counted per answer per city |
| Notify messages from the same content | The 14 outgoing message types (doc 09) stored as content, so ops edit them like answers |
| The guide inside the BA app | The app opens `/<country>/<city>/<answer>` links, or reads the published JSON directly |
