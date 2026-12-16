# Answers to every point raised by the AI team and NYC

Each point gives:
- who raised it;
- a short answer;
- what Denmark does today and why;
- how it can vary by country;
- any decision still needed.

The detail sits in the numbered docs linked from each point.

---

## Channels and the people side

### 1. Is moving BA questions into the app realistic? (Scott, for New York)
**Answer:** yes, for questions. It works because nobody has to stop using WhatsApp. The app chat becomes the first place to ask, and WhatsApp stays for what needs people quickly.

**In Denmark today:**
- New BAs get the guide in their onboarding message in the Oppizi app chat. The app chat has their city's WhatsApp group in it.
- Questions for Oppizi go to the app chat: pay, manual check-ins, account problems and change requests.
- The city WhatsApp group is for pickups, heads-ups (quiet spot, bad weather) and quick questions during a mission. Team leaders talk to their team there.
- The guide's "who to message" ladder: search the guide first, then the city group chat, then the team leader, then the Oppizi app chat.
- The aim (Olivia, 15 December): the Oppizi app chat as the first port of call, and WhatsApp, for now, only for team leader communication.

**Across countries:** which channel each topic goes to should be a country setting, not shared wording. NYC can keep live mission problems on WhatsApp, and Denmark can keep the group chat for heads-ups.

**Decision:** each country fills in a channel for each kind of question. See [05-per-country-considerations.md](05-per-country-considerations.md), section 3.

### 2. How has the switch gone with Denmark's BAs? (Royce)
**What the records show** (from the review of 122 Denmark app chats, January to December 2026):
- BAs paste the guide's ready-to-send messages word for word, for example the change request with the day, time and location in brackets. That makes requests easy to act on and easy for an agent to read.
- Olivia answers by pasting the guide's answer or linking its section, rather than rewording it.
- Team leaders copy answers from the guide into WhatsApp, and BAs share answer links with each other in the group chats.
- **What still reaches a person most:**

  | Request | Chats (approx.) |
  |---|---|
  | Moving a mission | 35 of 122 |
  | Pickups and packs | 18 |
  | Pay dates | 16 |
  | Leaving or pausing | 16 |
  | Bonuses or invoices | 15 |
  | Tax, SU or legal | 15 |
  | Quiet-spot heads-ups | 13 |
  | Check-in or check-out problems | 13 |
  | Can't see missions | 11 |

  Many BAs write about moving a mission because the app won't let them cancel once a pack is collected.
- **Where people waited:** some BAs had to chase a first reply, and one legal question took from 10 November to 3 December to answer in full. That's the gap the agent closes.

**Olivia's own account:** [add your experience: how BAs took to it, what changed for you and the team leaders].

### 3. Live mission problems stay on WhatsApp, because they need a person fast (Royce)
**Answer:** agreed. The guide is built to fix first and hand off second, so the person gets fewer, better requests.

**In Denmark today:**
- "On a mission now" comes first on the home page.
- **Check-in problems** get a 3-step quick fix: scan the pack in the Pickup tab, close and reopen the app, check in again. If that doesn't work, it depends on the time.
  - Monday to Friday, 9:00 AM to 5:30 PM: post in the group chat or the Oppizi app chat.
  - Weekends and out of hours: do the mission anyway with a manual check-in, sent in the app chat using a 6-step checklist (photo of the pack code and QR code, a selfie at the location, the start time, the mission as normal, the finish time, the flyers left).
  - The page shows a live "Right now" tag on whichever applies, using Danish time.
- **Running late:** BAs can check in up to 30 minutes after the start. They tell their team leader straight away and ask to move the start time, and if the team leader can't help, the app chat. More than 30 minutes late, the mission is cancelled.
- **Packs that won't scan:** they try with the team leader, then send a photo of each pack in the app chat, and the packs are assigned manually.

**For the agent:** when a message is urgent (check-in, late, wrong pack, empty spot), the agent sends the fix and the right person to contact in one reply, with no back-and-forth. It never stands between the BA and a person.

**Across countries:** the urgent channel is a country setting (WhatsApp in NYC; the group chat or app chat in Denmark), and so are the chat hours.

**Note on the draft sheet:** Q10 "I can't check in" currently ends with "message us in the app chat, we answer Monday to Friday". That drops Denmark's weekend manual check-in path, so a BA on a Saturday would be left waiting. See [06-sheet-review.md](06-sheet-review.md).

### 4. A clear handoff when the agent doesn't know (Royce; Scott: a Slack handoff)
**Answer:** yes. Scott's Slack channel for each region fits. What a good handoff carries:

| Field | Why |
|---|---|
| The question, in the BA's words | So nobody asks again |
| BA, city, country, and a link to the chat | So the team can reply in one place |
| What the agent already sent, with answer links | So the team doesn't repeat it |
| The kind of request (from the list in doc 09) | So requests can be batched and approved together |
| How urgent it is | Live problems go to the top |
| What the BA was told | "A person will reply", with roughly when, based on that country's chat hours |

**Topics that always go to a person:**
- legal questions, permits, visas, right to work and identity numbers;
- complaints and disputes;
- pay disputes and deductions;
- offboarding decisions;
- performance decisions;
- safety;
- anything the guide has no answer for.

The agent sends a holding reply only, such as "I've passed this to the Oppizi team".

**Decision:** each country confirms its list and its reply times. See [09-agents-and-connectors.md](09-agents-and-connectors.md).

### 5. Adding NYC (Royce: packs, lockers and pay work differently)
**Answer:** yes. The sheet's layers already allow it.
- Shared answers that are the same everywhere stay shared: the app's check-in steps, handing out, what counts.
- NYC fills in its own amounts: pay per mission, bonus, chat hours, lost-pack charge.
- NYC writes its own answers for the topics that differ: changing a mission, bad weather, when you're paid, bank details, tax, the offer.
- **Lockers vs team leader pickups is the biggest structural difference.** It needs a "how you get your packs" setting per city, not just different wording, because it changes the pickup answers and the pickup schedule.

**Waiting for the sheet structure first, as Scott asked, is right**, so NYC is only written once.

### 6. A Google Docs connector or MCP in Claude (Scott)
- Olivia has the Google Drive connector in Claude, which can read and create files in Drive.
- Royce has the Google Docs connector.
- **To confirm with Scott:** whether his skills need cell-by-cell Google Sheets editing (a Sheets connector, or Apps Script run from the sheet), or whether Drive is enough.

### 7. Both paths: app chat with the agent, WhatsApp by copy and paste (Scott)
**Answer:** agreed. The guide already makes copy and paste quick:
- every answer has a "Copy link" and a "Copy answer" button;
- 16 ready-to-send messages have [brackets] to fill in;
- a team leader page has copyable pickup notices and a welcome message.

**What the new site needs to keep for this:**
- a fixed link for every answer that never changes (the sheet's "Name in links" column already does this);
- a short version of each answer that reads well pasted into WhatsApp;
- the ready-to-send messages.

### 8. Sending the guide in the app chat during onboarding (Royce)
**In Denmark today:**
- The welcome message in the Oppizi app chat links the guide's welcome page and the first steps: join the city group chat, book first, message your team leader for the first pickup, scan every pack. It also reminds them to add their bank details.
- Team leaders have a welcome message for the group chat on their page in the guide.
- In other EU countries, onboarding uses onsite training in stage 2 rather than one-to-ones, so the link goes in the onboarding welcome email and the app chat.

**For rollout:** one welcome message per country, kept in the sheet. A template is in [templates/messages/onboarding-welcome.md](../templates/messages/onboarding-welcome.md).

---

## Scott's three questions

### 9. How can ops manage and update it without coding?
**Answer:** the sheet is the right editor, and the draft already gets most of it right:
- type only in white boxes;
- leave a box empty to use the shared wording;
- amounts in curly brackets;
- a City changes tab;
- a Publish step.

**To add, from running Denmark:**
1. **Ready-to-send messages and who to contact,** as columns on each answer. That's what makes copy and paste and the handoff work.
2. **"How BAs actually ask it"** (search words), as a column. Denmark's search uses 67 patterns and extra words per answer. Without them, search hits dead ends: the draft site needs every typed word to match.
3. **Built-in blocks** for what isn't plain text, switched on per country:
   - check-in help that changes with the time of day;
   - the pickup calendar;
   - the pay-day calculator;
   - pictures and video;
   - "a zero is always reviewed".
4. **Edit rights.** Country owners edit their own tab, and shared wording has a global owner, because a change there changes every country.
5. **Team leader pickups** stay in each city's own sheet, so team leaders never get edit access to the master sheet. See point 20.

Details: [06-sheet-review.md](06-sheet-review.md).

### 10. How can an AI agent read it on demand, up to date and for one country?
**Answer:**
- The agent reads only the Published tab, never drafts, filtered by the BA's country and city from their app profile.
- Every answer has its fixed link, so the agent always replies with the answer and the link to it.
- **The key safeguard:** if a country or city has no answer, the agent hands off. It never borrows another country's pay, tax, bonus or contact rule.
- Each publish is stamped with a date and who published it (the Published tab already has "published at" and "published by"). It's always clear what the agent knew and when, and a mistake can be rolled back.
- A ready export of Denmark's content already exists: [data/knowledge-denmark.json](../data/knowledge-denmark.json), made by `tools/export_knowledge.py`. It holds:
  - 30 answers, each with its id, short answer, full text and search words;
  - the 16 ready-to-send messages;
  - who to message for each topic;
  - the 67 search patterns.

### 11. Does it need a password, perhaps in the mobile app?
**Answer:** split the content rather than putting a password on all of it.
- **Public, like a help centre:** general answers on booking, check-in steps, handing out, pay rules, bonuses and results.
- **Only when opened from inside the app, where the BA is already logged in:**
  - team leader phone numbers;
  - WhatsApp group invite links;
  - storage and pickup addresses;
  - later, the BA's own data (bookings, packs, pay, results).
- Shared links still open for anyone. The protected parts just say "Open in the Oppizi app to see this".
- **Avoid a shared password per country.** It leaks, it has to be changed when someone leaves, and it breaks the copy-and-paste links.
- **Worth being open about:** Denmark's guide is an unlisted public link today, and it shows team leader numbers, group links and storage addresses.

Details: [08-platform-connection-and-login.md](08-platform-connection-and-login.md).

---

## Scott's four-part proposal

### 12. A hosted website with a page for each country and city
**Agreed.** Things to carry over from Denmark, which the preview doesn't have yet:

| Feature | Why it matters |
|---|---|
| Search that never ends in a dead end | No match shows the closest answers, then the right person for that topic, with the BA's question already written |
| Old links keep working | Thousands of links have already been sent in chats; old ids redirect |
| Ready-to-send messages with [brackets] | Requests arrive complete |
| The time-of-day check-in help and the manual check-in checklist | Weekend missions aren't lost |
| Live pickup times from the team leader sheets, with the next pickup highlighted | No redeploy when times change |
| The team leader page | Duties, a new-BA checklist, copyable notices |
| Pictures and video | The check-in steps, referral steps and handing out |
| "A zero is always reviewed" on the results page | Made clear and visible, as agreed for BA materials on 19 November |
| Add to home screen | Opens like an app |

### 13. A Google Sheet that updates the website, with a Publish button
**Agreed,** with three requests:
- a preview of what changes before publishing;
- a version history with rollback;
- country-level edit rights.

The draft's "Start here" tab, its progress line per country ("30 of 30 answers ready") and its "New country" template are excellent. They make the setup itself a guided checklist.

### 14. A knowledge base agent in Slack that learns from the team's answers (to be confirmed)
**Good idea, with two cautions:**
1. **Exceptions are not rules.** Team replies in Slack are often one-offs ("we'll move it for you this time"). The agent should suggest a change to the sheet only when it's a general rule, mark it as a suggestion, and show the source reply. A person approves each one.
2. **Nothing personal reaches the sheet.** No names, phone numbers, amounts for one person, health or bank details.

It should also group the questions the agent couldn't answer, so owners see the most-asked gaps first. The draft's "Questions to answer" tab, with times asked, already does this.

### 15. The BA chat agent answers from the sheet and raises anything the team stipulates
**Agreed.** Each kind of request gets a tier that says how far the agent goes on its own, as in the Denmark chat-bot plan:
- **Send:** it replies by itself.
- **Collect:** it asks for the missing details, then logs an action card for a person to approve.
- **Escalate:** it sends a holding reply only.

Moving a mission is a Collect. The agent gathers the mission, the new day, time and location, and whether the BA has the pack, then the card goes to ops for approval. Requests are batched by type so ops can approve them in bulk.

Details and the full list of 22 incoming and 14 outgoing message types: [09-agents-and-connectors.md](09-agents-and-connectors.md).

### 16. field-guide.oppizi.com
**Yes please.** Use a stable path for each country and city (`/dk/copenhagen/<answer>`), as in the preview, and redirect the current Denmark link (old-hall-2170.opjtrash.workers.dev) to the new address, so every link already sent keeps working.

### 17. Skills for filling in and managing the sheet, so Claude can build the starting sheet
**Yes.** Denmark is done: 30 of 30, checked against the guide. Optional extras, ready if wanted:
- **Proposed extra questions** that Denmark answers and the sheet doesn't have yet (the guide content is in the repo): [templates/sheet-additions/extra-questions-denmark.csv](../templates/sheet-additions/extra-questions-denmark.csv).
- **Proposed extra amounts:** [templates/sheet-additions/extra-amounts.csv](../templates/sheet-additions/extra-amounts.csv).
- **The real pickup times for each Denmark city:** the draft's Pickup times tab uses three sample rows, while the live times are in each city's own sheet (Copenhagen and Aalborg are linked in [reference/pickup-sheets/](../reference/pickup-sheets/)). Proposal: the site reads those sheets directly (point 20).

---

## Connecting it to the platform, login, team leaders and full customisability

### 18. How it connects to the ops platform
Four connections, each useful on its own:
1. **The app opens the guide.** A Help button and "Problem?" links on 4 screens: check-in, pickup, mission detail, payments.
2. **The guide shows the BA's own data,** by their personal link or from inside the app: bookings, packs, pay and results. Finland's guide already reads a per-BA endpoint on the ops platform.
3. **Notify posts a chat message, not a push.** Olivia's stated preference: a push can't be replied to, and in Denmark about half of BAs have no device registered for pushes. The message is tailored from the BA's data and links the right section of the guide.
4. **The agent acts through Soleon,** which the tech team already uses to let agents use the Oppizi platform. It reads bookings and creates change-request cards.

Details: [08-platform-connection-and-login.md](08-platform-connection-and-login.md) and [09-agents-and-connectors.md](09-agents-and-connectors.md).

### 19. How it works with login
See point 11. One public guide; the personal and sensitive parts appear inside the app, where the BA is already logged in. Outside the app, a one-tap sign-in link from the welcome email works until the app integration is ready.

### 20. How it works with team leaders and the spreadsheet
**In Denmark today:**
- Each city's team leader keeps a small Google Sheet of pickup times. It supports four kinds of row:
  - **Every week:** the usual times;
  - **This date only:** a one-off time;
  - **Cancelled;**
  - **Notice:** a message to the team, with the last day to show it.
- The guide reads each sheet live, within minutes, with no publishing and no redeploy.
- The team leader page has the duties, a checklist for every new BA, a welcome message, and a pickup notice to copy.

**The draft sheet's single Pickup times tab** has weekly times only and would give every team leader access to the master sheet. **Proposal:** keep a sheet per city, using the same four row types, and have the master read them.

Details: [07-team-leaders-and-pickup-sheets.md](07-team-leaders-and-pickup-sheets.md).

### 21. Full customisability, and Olivia's design notes
Scott said the design gives full customisability, and Olivia agrees. Her design thoughts are written up as open ideas for later, not conditions, in [11-design-notes.md](11-design-notes.md). By design she means how it's structured and used, not only how it looks.

### 22. The decisions still open
See [12-open-questions-and-conflicts.md](12-open-questions-and-conflicts.md).
