# The ops-platform editor: what it is and how it could be built

A "Field guide" section inside the ops platform (ops.oppizi.com), next to Dashboard, Campaigns, Performance, Pick Ups and Offboarding. Ops edit the guide where they already work, with the access they already have. The website, the chat agent and Notify messages all read what's published there.

This is a proposal to shape with tech, not a spec. Sizes are relative, for tech to estimate.

## Why build it into the platform
1. **No second login.** Country and city managers already have accounts and country access on the platform.
2. **Amounts come from the platform, not retyped.** Pay per mission, the bonus per first-time eater, the check-in window, mission length, booking window and the campaign offer already live in the platform's settings and campaigns. The guide reads them, so the guide can never disagree with what the app actually does.
3. **Pickups sit next to Pick Ups.** The platform already has a 14-day pickup brief and pack reconciliation. Team leaders could keep their schedule there instead of in a sheet.
4. **One place for everything BAs are told:** answers, ready-to-send messages, Notify chat messages, the welcome and campaign cards, so the agent and the site stay in step.
5. **The BA's own data is right there** for the personal sections (bookings, packs, pay, results) once the guide opens inside the app.

## The screens
| Screen | What ops do there |
|---|---|
| **Overview** | Every country and city with its progress ("Copenhagen: 30 of 30 answers ready"), last publish, drafts waiting for approval, and open questions from the agent |
| **Answers** | The list of answers, filtered by topic, country, city or status. Each row shows whether that place uses the shared wording, its own version or a city change. |
| **Answer editor** | A form, not a cell: question, short answer, steps (one per line), good to know, picture upload, urgent toggle, built-in block, ready-to-send message, who to contact, and how BAs ask it. Beside it, the shared wording and a live preview of exactly what BAs in a chosen city will read. Amounts show as tags filled from Settings. |
| **Settings** | The country's amounts and times. Each one shows where it comes from ("from the campaign", "from mission settings", or "typed here"). |
| **Cities** | How BAs get their packs (team leader pickups or lockers), the storage place and address, team leaders (from the platform's team leader records), group chat link, local notes |
| **Pickups** | Each city's schedule, using the same kinds of row as today's sheets: every week, this date only, cancelled, notice, and who runs it. Team leaders can edit only their own city. |
| **Campaign cards** | Taken from Campaigns: the offer, minimum order, expiry, the pitch line in the local language, the bonus rate |
| **Messages** | Ready-to-send messages, the welcome, and the chat version of every Notify alert. This is the In App messages page with a second field for the chat message. |
| **Questions to answer** | What BAs asked that the guide couldn't answer, logged by the agent with no names or numbers, counted and sorted by how often it's asked. One click opens a draft answer. |
| **Review and publish** | Every change since the last publish, side by side. Approve, publish, or roll back to any earlier version. Suggestions from the knowledge base agent arrive here as drafts. |

## How it decides what a BA reads
For a BA in a given city, country and campaign:
1. **Campaign version,** if there is one (the offer, the pitch line).
2. **Otherwise the city version,** if that city changed the answer.
3. **Otherwise the country version,** if the country wrote its own.
4. **Otherwise the shared wording,** with the country's amounts filled in.
5. **If none applies, there's no answer.** The site says so and offers the right person, and the agent hands off. It never borrows another country's answer.

## Data model (outline for tech)
| Table | Holds |
|---|---|
| `guide_answer` | One row per answer: fixed id (the link name, never changed), topic, order, type (shared, fill in, own, city, campaign, optional), urgent |
| `guide_answer_text` | The wording for each scope (global, country, city or campaign): short answer, steps, good to know, picture, block, message, who to contact, search words, status, author, reviewer, dates |
| `guide_setting` | Key (such as `pay_per_mission`), country, value, source (platform field or typed) |
| `guide_city` | Link to the platform's city, how BAs get their packs, place, address, group link |
| `guide_pickup` | City, kind (weekly, date, cancelled, notice), day or date, start, end, note, team leader |
| `guide_message` | Key, scope, text, who it goes to, and for Notify, the alert type it belongs to |
| `guide_question` | Date, city, what was asked, times asked, status, the answer that closed it |
| `guide_release` | Version, who published, when, and a snapshot of everything published, for rollback |

## What it serves
- **One published file per country,** with every city resolved. The website reads it (or the platform serves the site directly), and so does the chat agent.
- **Search tools for the agent through Soleon,** for example "find the answer to this question for this city", "get this answer" and "list urgent answers for this country".
- **The Notify chat messages,** filled from the BA's data, with a link to the right answer.

## Who can do what (using the platform's existing roles)
| Role | Can |
|---|---|
| Global owner | Edit shared wording, topics and website text; approve changes that affect every country |
| Country owner | Edit their country's settings, answers, cities, campaign cards and messages; publish their country |
| Team leader | Edit their own city's pickups only |
| Reviewer | Approve drafts |
| Agent | Read published content; add rows to Questions to answer; suggest drafts. It can never publish. |

## How it could be built, in stages
| Stage | What it adds | Rough size |
|---|---|---|
| A | Import the sheet (same fields and ids); a read-only Field guide page; the published file the site and agent read | Small |
| B | The answer editor with live preview; review, publish, history and rollback | Medium |
| C | Settings filled from platform data; campaign cards from Campaigns | Medium |
| D | Pickups in the platform with team leader access; retire the city sheets. This also gives team leaders the view of their team's bookings and packs they've asked for. | Medium |
| E | Messages: chat versions of Notify, the welcome, ready-to-send messages; Questions to answer from the agent; agent suggestions as drafts | Medium |
| F | Building blocks and themes, if wanted (see 11-design-notes.md) | Small to medium |

**Until stage B is live,** the sheet stays the editor. Because both use the same fields and ids, moving across is one import, and every link already sent keeps working.

## What to watch
- **The editor has to be as simple as the sheet,** or people will work around it: one form per answer, preview always visible, nothing technical on screen.
- **Keep the first version small:** stage A and B. Everything else can wait for the pilot's feedback.
- **Tech capacity:** if the platform team can't take it on, a headless CMS (see 13-editing-options.md) gives most of stages B and E without building forms, and stage C can still pull amounts from the platform through its API.
