# The agents and the connectors they need

Built on Scott's proposal (a BA chat agent and a knowledge base agent) and on the Denmark chat-bot plan. The plan came from reviewing 122 Denmark app chats and the ops platform's alerts on 11 December.

## 1. The two agents

| | BA chat agent | Knowledge base agent |
|---|---|---|
| Lives in | The Oppizi app chat | Its own Slack channel |
| Reads | The published answers, for the BA's country and city; their own bookings and packs | The support channel's threads; the "Questions to answer" log |
| Can change | Nothing in the guide. It creates cards for ops to approve. | Nothing directly. It suggests a change to the sheet and waits for a yes. |
| Hands off to | The region's Slack support channel, or the urgent route | The country owner |

## 2. How far the BA chat agent goes on its own
Each kind of message has a tier:
- **Send:** it replies by itself, with the guide's answer and link.
- **Collect:** it asks for the missing details one at a time, then logs an action card for ops to approve.
- **Escalate:** it sends a holding reply only ("I've passed this to the Oppizi team"), and a person handles it.

### Messages BAs send in (22 types)

| # | Type | Sounds like | Agent does | Tier |
|---|---|---|---|---|
| I1 | Change request | move, cancel, reschedule, can't make it, unwell, exam | Turns a cancel into a move; asks for the mission, new day, time and location | Collect |
| I2 | Running late today | late, delayed, train | Inside the check-in window: asks for the new start time; out of hours: team leader | Collect |
| I3 | Can't check in | no flyer codes, can't check in | Sends the guide's fix; in hours, flags it urgent; weekends and out of hours, the manual check-in checklist | Collect |
| I4 | Check-out fix | forgot to check out, phone died, wrong flyer count | Asks for the finish time and flyers left | Collect |
| I5 | Quiet spot heads-up | moving, no people | No reply, or "great, keep moving!" | Send |
| I6 | Bad weather | rain, cold | The guide's answer; asks how far into the mission they are | Collect |
| I7 | Pay date | when paid, payday | Works out the Friday from their mission week | Send |
| I8 | Money missing or short | didn't get it, less than expected | Asks for the invoice and week | Collect |
| I9 | Bonus missing | bonus, first-time eaters, referral not credited | Explains when bonuses land; asks for the invoice and week | Collect |
| I10 | Referral how-to | refer, invite | The guide's answer and the referral steps | Send |
| I11 | Can't see missions | no missions | Availability filter, posting day; offers to request one | Send |
| I12 | A specific slot, or with a friend | can I get, with my friend | Collects date, time, location and the friend's name | Collect |
| I13 | Pickups | when, where, team leader not answering | City pickup times, address and team leader | Send |
| I14 | Pack problem | won't scan, lost, pass to a friend | The guide's fix; asks for a photo of each pack | Collect |
| I15 | Leaving, pausing, away | quit, holiday, back in January | Asks how many packs and the jacket; when they're back | Collect |
| I16 | Tax and benefits | tax, SKAT, SU | The guide's answers | Send |
| I17 | Legal, permits, visa, right to work | permit, visa, ID numbers, police | Holding reply only | Escalate |
| I18 | Complaint or dispute | not fair, another BA in my spot | Holding reply only | Escalate |
| I19 | Results question | my first-time eaters, my code | Explains the bonus window | Send |
| I20 | Platform glitch | two missions at once | Thanks them; asks for a screenshot | Collect |
| I21 | Ping | hi, are you there? | "hey! yes I'm here, what's up?" | Send |
| I22 | Team leader writes in the app chat | a team leader's name | No reply | Escalate |

### Messages the platform sends out (14 types)

| # | Type | Trigger |
|---|---|---|
| O1 | Welcome | Profile approved |
| O2 | Missed mission, first contact (ask first, then move) | Unbook or reschedule alert, and the BA has said nothing |
| O3 | Missed mission, no reply | O2 unanswered after a set wait |
| O4 | Still interested? | A second miss with no reply |
| O5 | Nothing booked this week or next | Booking alerts |
| O6 | No packs, or not enough | Pack alerts, with the city's pickup times |
| O7 | Packs idle, at risk, offboarding | Pack alerts, asking "how many packs do you have?" |
| O8 | Bank details, documents, onboarding | Onboarding alerts |
| O9 | First mission check-in | First mission completed: "how did your first mission go?" |
| O10 | Results nudge | BAs to action. Draft only; a person sends it. |
| O11 | Pay on hold | Packs out, nothing booked, payment held. Wording to match the agreement. |
| O12 | New missions live | Missions posted for the coming week, with the city link |
| O13 | Campaign break | A pause such as Christmas |
| O14 | Performance, one mission | Results flagged. Draft only; a person sends it. |

## 3. The key flow: changing a mission
The agent keeps asking until every field is filled, one question at a time. Then the card goes to "Ready to approve".

| Field | Where it comes from |
|---|---|
| BA, BA id, city | The conversation |
| Mission: date, time, location | The BA, or their bookings if only one fits |
| Reason | One word only: unwell, clash, late, weather, other (never the detail) |
| New date, time and location | The BA |
| Has the pack? | Their pickups; if not, the next pickup in their city |
| Status | Info needed, Ready to approve, Done, Declined |
| Link to the chat | The conversation |

**Before it offers a new slot, the agent checks:**
- a move rather than a cancel;
- the check-in window;
- the most missions a day;
- same-day booking only when they have a pack;
- no dates during a campaign break.

**After approval:** a person approves, the platform updates, and the agent replies "all set!".

**Batching:** cards are grouped by type, so ops can approve all change requests together.

## 4. Handoff to a person
- The agent posts in the region's Slack support channel with:
  - the question, in the BA's words;
  - the BA, city and country;
  - a link to the chat;
  - what the agent already sent;
  - the type and how urgent it is.
- The team replies, and the reply reaches the BA in the app.
- The BA is told a person will reply, with roughly when, based on the country's chat hours.

**Always a person:**
- legal, permits, visas, right to work and ID numbers;
- complaints and disputes;
- pay disputes, deductions and holds;
- offboarding and pausing decisions;
- performance decisions;
- safety;
- anything with no answer in the guide.

## 5. How it writes (the Denmark voice)
- Short and friendly ("hey [name]!"), one question at a time.
- It uses the guide's own answer and link rather than rewording it.
- It asks for the invoice before checking a pay question.
- It turns a cancel into a move: "rather than cancelling, when can you do it instead?"
- It posts as "the Oppizi team" (to confirm).

## 6. The knowledge base agent's safeguards
- It suggests a change to the sheet only for a general rule, never for a one-off exception, and always shows the reply it came from.
- Nothing personal reaches the sheet: no names, numbers, amounts for one person, health or bank details.
- It groups unanswered questions by how often they're asked, so owners fix the biggest gaps first.
- Every suggestion waits for a person's yes.

## 7. Rollout of the agent (from the Denmark plan)
1. **Agree the list and the rules:** the tiers, the missed-mission wait, the agent's name and hours.
2. **Shadow mode, 2 to 3 weeks:**
   - it drafts replies and logs actions, and nothing is sent;
   - track how often each draft is sent unchanged.
3. **Supervised sending:** a Send type goes live once its drafts are sent unchanged often enough. Collect and Escalate types stay as drafts plus cards.
4. **Platform build:**
   - Notify posts chat messages;
   - new messages reach the agent as they arrive;
   - a Chat actions section on the dashboard holds the cards, each with Approve and Reply.

## 8. Connectors

| Connector | Used for | Notes |
|---|---|---|
| Soleon (MCP into the Oppizi platform) | Reading bookings, packs, pay and results; creating change-request cards | The tech team already uses it |
| TalkJS chat API | Posting Notify as chat messages; reading and replying in the app chat | Secret key on the server only |
| Slack | The support channel per region (handoff); the knowledge base agent's channel | Scott confirmed a Slack handoff |
| Google Sheets or Drive (or the chosen editor's API) | Reading published answers; writing to "Questions to answer" | See [13-editing-options.md](13-editing-options.md) |
| Cloudflare | Hosting the site; a Worker as the small server that holds keys; deploy hooks for Publish | Denmark is on Cloudflare today |
| Claude (through the API, or any model through Soleon) | The agents | Soleon is model-agnostic |
| Email tool | Welcome emails with each BA's personal link filled in | Most email tools can fill a different link for each person |
| WhatsApp | No agent. Team leaders and BAs copy answers and links from the guide. | Scott: an agent can't sit in WhatsApp |
| Claude in Chrome (shadow mode only) | Reading the Denmark inbox and dashboard, typing drafts unsent | Needs Olivia's computer on; reading a chat clears its unread dot |
