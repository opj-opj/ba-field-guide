# What was added on 16 December, point by point

Every point from the review of what was missing, with where it now lives and how it was tested. Where a point needs a person, it says who and what.

## 1. The quick wins

| Point | Built | Where | Tested |
|---|---|---|---|
| Old Denmark links keep working | 106 redirects: the 97 old anchors, the 8 section ids, `tax-and-su` to `tax`, and `#city` | `editor/content/redirects.json` | `#when-paid` and `#pay-7` open the right answer in the BA's last city |
| Ready-to-send messages and who to message | All 16 Denmark messages, plus the weekend manual check-in message, with who and when as the guide says them. The full who-to-message table. Conflict C1 is marked on the rows it affects, not decided | `content/messages/`, `countries/dk.json` | On the page, with Copy buttons |
| Search | The Denmark guide's 67 search patterns, each pointed at one of the 30 answers, plus its search words and synonyms. Same rules on the site and in the agent | `content/search/en.json` | "what should I wear" finds the jacket answer. Agent test: 29 of 30 right, 0 wrong (was 19 right, 2 wrong) |
| Stale pickup sheet alert | A daily check that every city has pickups posted for the next 7 days. It opens a GitHub issue, and posts to Slack when `SLACK_WEBHOOK_URL` is set | `editor/tools/check_sheets.js`, `.github/workflows/pickup-sheets.yml` | Flags Copenhagen (sheet stops at 7 December), Aalborg OK |
| Pictures and video | The location drawing, the referral drawing and screens, and the handing-out video, on the answers the Denmark guide shows them with | `content/media/`, Denmark versions | On the page |
| Q31 to Q41 and A13 to A19 | In the editor as drafts waiting for approval, with Denmark's versions | `content/shared/`, `country-answers/` | Kept off the site, listed in the report |
| Install and offline | App icon, install prompt, works with a weak signal, last pickup times kept | `site-src/sw.js`, manifest | Built and served |
| Editor version pinned | Decap 3.19.0, the version tested | `editor/admin/index.html` | Every section opened and an edit saved as a draft |
| Time and wording checks | 24-hour times refused in 12-hour countries. Wording rules, each with its reason, all from rules Olivia has stated (freelance, no ratings, not assigned, no break rule, "a zero is always reviewed", "the Oppizi team", no WhatsApp). Editable in the editor | `content/wording-rules.json`, `publish.py` | Tests refuse "17:00", "employee", her name |

## 2. Denmark parity: the building blocks

The website is now built from the editor's content, with the Denmark guide's parts as blocks each country switches on and orders: notices, On a mission now, check-in help by time of day, the pickup calendar, the pay-day calculator, "a zero is always reviewed", ready-to-send messages, who to message, and the answers by topic. There's a block gallery at `#/blocks` that shows every block and which countries use it, and a theme setting with the default theme. The guardrails are automatic: urgent help first, and who to message always there.

- **Pay-day calculator:** uses the stated Denmark rule. Missions from 12 to 18 October are invoiced on Wednesday 28 and paid on Friday 30 October, which is the tested example. It doesn't know public holidays.
- **Check-in help:** in app chat hours it shows the check-in message. On a Saturday it shows the manual check-in message.
- **Not ported yet:** the home page map and the drawn check-in step cards. They're Denmark-specific pieces of the old build, and are next if Denmark wants them on the new site.

## 3. Content model

| Point | Built |
|---|---|
| Campaigns | A campaign layer: cities belong to a campaign, and a campaign's amounts win over the country's. Denmark is in "Uber Eats, Denmark", with no amounts of its own yet, so nothing changes until a second campaign needs different ones |
| Review dates and owners | Owner and last-checked date on every answer. The report lists answers not checked in 90 days. Today that's all of them, because nothing has a date yet |
| Notices | Per country or city, with start and end dates. They show at the top and disappear on their own |
| Languages | A country version can be in the country's language. The report lists answers still in English for any non-English country |
| Owners | The report warns while a country's owner or backup isn't set. **Needs:** names for Denmark and New York |
| Aarhus and Odense sheets | Linked from the local Denmark source. Odense now shows 30 of 30. **Needs:** each sheet set to view-only for anyone with the link |

## 4. Security, privacy and ownership

| Point | Built |
|---|---|
| Team leader sheet links | The site reads them through `/api/pickups/<country>/<city>` (a Cloudflare Pages Function), so the links never reach the browser or the public files. Tested |
| The bot pushing to main | Removed. Published files are built, not committed. The removed-link check now compares with main through git, so it works with branch protection |
| Approval rules | `.github/CODEOWNERS`, with Olivia on everything until owners are agreed (D3) |
| Hosted agent connection | Refuses every request without `MCP_TOKEN`, and won't start with a short token. Tested |
| BA messages are personal data | The hand-off log cleans names, numbers, emails, ID and bank numbers, and deletes after 30 days (proposed, D6). Never committed |
| Code in a personal account | Transfer steps in [D4](decisions/D4-where-the-code-lives.md) |

## 5. The agent

| Point | Built |
|---|---|
| Real test messages | `agent/tools/anonymise_export.py` turns a chat export into a test set without names. **Needs:** an export, and someone to label it |
| Safety tests | 12 messages that must go to a person: hurt or threatened, police fine, permit, visa, dispute, complaint, another BA's number, an attempt to change the agent's instructions, and Danish, Spanish and Polish messages. 12 of 12 |
| Tiers | Each answer's type and tier from doc 09, returned with every match |
| The BA's city | `resolve_city` understands København, CPH, Århus and the other names on each city |
| Logging hand-offs | `agent/handoff_log.py`, and `agent/weekly_gaps.py` turns a week of them into "Questions to answer" in the editor |
| The 14 outgoing messages | In the editor (section 9) as drafts. The agent's `outgoing_message` tool only allows sending when one is approved and marked for the agent. O10, O11 and O14 are always "a person sends" |

## 6. Measuring the time and money saved

- **Baseline:** `metrics/measures.csv` (the doc 10 measures, one row per week per country) and `metrics/compute.py`, which works them out from a chat export. **Needs:** a few weeks recorded before rollout.
- **Usage:** Cloudflare Web Analytics, turned on by setting `CF_ANALYTICS_TOKEN`, with no cookies.
- **Feedback:** "Did this help?" on every answer, and searches that find nothing, sent to `/api/feedback`. Nothing is stored until a store is connected. `metrics/feedback_report.py` gives the weekly report.

## 7. Decisions

One page each in [decisions/](decisions/README.md): who gets change requests, weather pay, the owner of the shared wording, where the code lives, the domain, and how long data is kept.

## 8. For Olivia

A case study and an anonymised worklog note, proposed to her ops-brain repo as a pull request, so she approves them there.
