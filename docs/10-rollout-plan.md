# Rollout plan

Each step works on its own, so nothing waits for the biggest build.

## Where things stand (16 December)
- **The Denmark guide is live and used.** BAs get it at onboarding, ops answer with its links, team leaders paste its answers into WhatsApp, and BAs share links with each other.
- **The showcase** shows the connected and per-country version, with sample data.
- **Scott's draft sheet** has Denmark at 30 of 30 answers, the United States at 13 of 29, and a "New country" template.
- **Scott's preview site** reads the sheet's structure.

## Steps

| Step | What happens | Who | Needs from tech |
|---|---|---|---|
| 1. Agree the structure | Settle the sheet's columns, the extra questions and amounts, pickups per city, link names, what's public and what's in the app ([06-sheet-review.md](06-sheet-review.md), [12-open-questions-and-conflicts.md](12-open-questions-and-conflicts.md)) | Scott, Olivia, Royce | Decisions only |
| 2. Denmark on the new site | Denmark's content is done (30 of 30 in the sheet, checked against the guide). Remaining: connect the four city pickup sheets, add any of the optional extra questions, publish to field-guide.oppizi.com, and redirect the old Denmark link. | Scott (site), Olivia (sign-off) | Domain approval, the Publish menu, hosting |
| 3. New York | Royce fills in the United States tab and New York's city changes using the New country steps, plus "how you get your packs" for lockers | Royce | None, if the structure is agreed |
| 4. Agent in shadow mode | The agent drafts replies and logs cards in Denmark (and New York), and nothing is sent. Track drafts sent unchanged, by type. | Scott, Olivia | The agent reading the published content |
| 5. The other markets | Each country manager sets up their country from the template; setting it up is their onboarding to it | Country managers | None |
| 6. Supervised sending | Send types go live once they pass the bar; Collect and Escalate stay as drafts plus cards | Scott, country owners | Slack handoff per region |
| 7. Inside the app | Help button and "Problem?" links; the guide opens logged in | Tech | App entry point and deep links |
| 8. Connected | The BA's own data in the guide; Notify posts tailored chat messages; the agent creates platform cards | Tech | Per-BA data, the TalkJS chat API, Soleon actions |
| 9. The global editor | Choose the ops-platform editor or a headless CMS for the long term ([13-editing-options.md](13-editing-options.md)); design ideas such as themes and building blocks come in here if wanted ([11-design-notes.md](11-design-notes.md)) | Tech, ops leads | Depends on the choice |

## What to measure, before and after

| Measure | Why |
|---|---|
| App chats per active BA per week | Fewer repeat questions |
| Time to first reply | BAs stop chasing |
| Share of questions answered without a person (guide or agent) | The time saved for country managers and ops |
| Drafts sent unchanged, by message type | When a type is ready to send on its own |
| Weekend and out-of-hours check-in problems that still lose the mission | The urgent route works |
| "Questions to answer" rows per week, and how fast they're closed | Gaps get fixed |
| Days to launch a new country | The template works |

## Owners (proposed)

| Area | Owner |
|---|---|
| Shared wording (every country) | One global owner, to agree |
| Each country's tab, cities and campaign cards | That country's manager, with a backup |
| Each city's pickup sheet | That city's team leaders |
| Site, agent and integrations | Scott and the tech team |
| Legal and pay wording per country | Whoever owns that country's BA agreement |
