# BA Field Guide

The brand ambassador (BA) field guide: every answer a BA needs, from booking a mission to getting paid. It started in Denmark in September 2026 (Olivia Polins-Jones). It's now being set up so every country can use it, with an AI agent in the Oppizi app chat answering from it.

- **Live (Denmark):** https://old-hall-2170.opjtrash.workers.dev
- **Showcase** (connected and per-country pages, sample data): https://square-mode-857c.opjtrash.workers.dev

## New: a working starter editor and agent connection (16 December)
- **[editor/](editor/README.md):** ops managers edit answers in simple forms; every change waits for approval; checks refuse anything that would break the guide; publishing updates the website and the agent together. Imported from the AI team's draft sheet, and its report matches the sheet's own counts (Copenhagen 30 of 30, New York 13 of 29 with the same 16 gaps). Team leader pickup sheets show live.
- **[agent/](agent/README.md):** a no-AI answer finder (29 of 30 right, 0 wrong; 12 of 12 safety messages to a person), and a read-only MCP server with 8 tools so Claude, Slack or the ops platform's agent can use the guide.
- **Docs:** [15 the starter editor](docs/15-starter-editor.md), [16 agent connections and tools](docs/16-agent-connections-and-tools.md), [17 learning guide](docs/17-learning-guide.md), [18 everything added, point by point](docs/18-improvements-built.md), and [decisions/](docs/decisions/README.md): one page per decision that blocks rollout.
- **The website** is now built from the editor, with the Denmark guide's parts as blocks each country switches on: check-in help by time of day, the pay-day calculator, ready-to-send messages, who to message, live pickups, "a zero is always reviewed". Old Denmark links redirect. It installs on a phone and works offline.
- **Design:** [11-design-notes.md](docs/11-design-notes.md) holds Olivia's design thoughts (shared core plus local layer, building blocks, a block gallery, themes, setup as onboarding). They're open ideas to explore together.

## Start here
| Doc | What's in it |
|---|---|
| [docs/00-brief.md](docs/00-brief.md) | How the guide was received, Scott's proposed design, and every design point raised |
| [docs/01-answers-to-the-ai-team.md](docs/01-answers-to-the-ai-team.md) | An answer to every point and question from the AI team and NYC |
| [docs/02-how-the-denmark-guide-works.md](docs/02-how-the-denmark-guide-works.md) | What BAs see, how search and routing work, how it stays correct |
| [docs/03-build-and-deploy.md](docs/03-build-and-deploy.md) | Building the site, deploying to Cloudflare, exporting the content |
| [docs/04-content-rules-and-logic.md](docs/04-content-rules-and-logic.md) | Writing rules, how an answer is built, the 30 answers mapped to the sheet, messages, urgent questions, search |
| [docs/05-per-country-considerations.md](docs/05-per-country-considerations.md) | The four layers, the settings each country fills in, who to message per country, known differences |
| [docs/06-sheet-review.md](docs/06-sheet-review.md) | The draft sheet checked against Denmark: what's right, what's missing, what to add |
| [docs/07-team-leaders-and-pickup-sheets.md](docs/07-team-leaders-and-pickup-sheets.md) | The team leader role, the pickup sheets, and the proposal for the new system |
| [docs/08-platform-connection-and-login.md](docs/08-platform-connection-and-login.md) | The four platform connections, tailored Notify messages, login and personal links |
| [docs/09-agents-and-connectors.md](docs/09-agents-and-connectors.md) | The BA chat agent and the knowledge base agent: message types, tiers, cards, handoff, connectors |
| [docs/10-rollout-plan.md](docs/10-rollout-plan.md) | Steps, owners and what to measure |
| [docs/11-design-notes.md](docs/11-design-notes.md) | Olivia's design thoughts for later: open ideas, not conditions |
| [docs/12-open-questions-and-conflicts.md](docs/12-open-questions-and-conflicts.md) | Conflicts in the content and decisions still needed |
| [docs/13-editing-options.md](docs/13-editing-options.md) | Where ops edit it: the sheet, an ops-platform editor, a headless CMS and more, compared |
| [docs/14-ops-platform-editor.md](docs/14-ops-platform-editor.md) | The ops-platform editor: screens, how it decides what a BA reads, data model, roles, stages |
| [docs/15-starter-editor.md](docs/15-starter-editor.md) | The starter editor: why this design, how it works, what was tested, sign-in choices, switching it on |
| [docs/16-agent-connections-and-tools.md](docs/16-agent-connections-and-tools.md) | What's possible now: the MCP server, Slack, TalkJS, Sheets, AI Search, and the order to add them |
| [docs/17-learning-guide.md](docs/17-learning-guide.md) | The ideas behind it in plain words, talking points, exercises and what could come next |
| [docs/18-improvements-built.md](docs/18-improvements-built.md) | Every improvement added on 16 December, where it lives, how it was tested, and what still needs a person |
| [docs/decisions/](docs/decisions/README.md) | One page per decision that blocks rollout, with the evidence and the file that changes |

## Templates
- `templates/new-country-checklist.md`: setting up a country, step by step
- `templates/country-settings.csv`: every setting, with Denmark's values as the example
- `templates/answer-template.csv`: the portable fields for one answer, whatever editor is used
- `templates/sheet-additions/`: extra questions and amounts proposed for the draft sheet, with Denmark's wording from the guide
- `templates/team-leader-pickup-sheet.csv` and `templates/team-leader-pickup-sheet-how-to.md`: a city's pickup sheet
- `templates/messages/`: the 16 ready-to-send messages, onboarding welcomes, and outgoing (Notify) chat messages
- `templates/agent/cards-and-handoff.md`: the change-request card, the other cards, the Slack handoff and the availability tracker
- `templates/deploy-change-note.md`: a change note for each publish

## Code and data
- `editor/`: the starter editor (Decap CMS config, content files, publish and preview scripts, tests). See [editor/README.md](editor/README.md).
- `agent/`: the answer finder, its test messages and the MCP server. See [agent/README.md](agent/README.md).
- `functions/`: Cloudflare Pages Functions: the pickup proxy (keeps sheet links private) and the feedback store.
- `metrics/`: the before-and-after measures, worked out from a chat export, and the weekly feedback report.
- `.github/workflows/`: `checks.yml` on every proposed change; `pickup-sheets.yml` every morning. `.github/CODEOWNERS`: who approves what.
- `src/`: the Denmark guide's source (build with `PREVIEW=0 python3 build.py` inside `src/`). See docs/03.
- `data/knowledge-denmark.json`: Denmark's content as one file for an agent or a sheet: 30 answers, 16 messages, routing and 67 search patterns. Remake it with `python3 tools/export_knowledge.py`.
- `reference/`: Scott's draft sheet (one CSV per tab), his preview site and his diagram, as shared on 15 December; and the live Copenhagen and Aalborg pickup sheets (`reference/pickup-sheets/`).

## Privacy
This repo holds no personal contact details. Team leader names and phone numbers, WhatsApp group invite links and storage addresses are placeholders in `src/build.py`. The real values are only in Olivia's local copy. The four Denmark pickup sheet links (Copenhagen, Aarhus, Odense, Aalborg) are in the city files on purpose, so the guide can read them. Anyone with access to this repo can open them, so each sheet should be view-only for anyone with the link and editable only by its team leaders. On the website they're read through a server function and never reach the browser.
