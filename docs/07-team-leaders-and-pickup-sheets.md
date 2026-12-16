# Team leaders and the pickup sheets

## 1. The team leader's role (Denmark)
From the guide's team leader page, built from Olivia's Team Leader Role slides and her October briefs.

| Duty | How often | What it means |
|---|---|---|
| Pickups | Every week | 3 pack pickup sessions a week, about an hour each. The team leader chooses the days and times, locks them in every Monday, posts a pickup notice on the day or the day before, checks bookings, and makes sure every pack is scanned before it leaves. |
| Onsite training | Every new BA | Train each new BA before handing over any packs, back-to-back with a pickup. Show them how, let them practise, give tips, then tell the Oppizi team who's strong. |
| The team and the group chat | Every week | Pin the week's pickup times every Monday, post a notice before each pickup, add new members and welcome them in. |
| Delivery | Once per campaign | Receive the packs into the storage location and organise them. |
| Offboarding | When a BA finishes | Collect the jacket and materials; every jacket and unused pack goes back into storage. |
| Local knowledge | Any time | Is a spot busy at that hour? Is there a better corner or time? Tell the Oppizi team as they see it. |
| Extras | Occasionally | Smaller tasks, such as receiving a delivery of jackets or shipping materials to a BA. |

**Oppizi looks after:**
- the storage location;
- coordinating the delivery;
- the group chat and the team's contact sheet;
- the platform, missions and rescheduling;
- locations, rosters and reporting.

**How a team leader manages and motivates their team is theirs.** The page only makes the process clear.

## 2. What the guide gives team leaders
- **A checklist for every new BA:**
  1. show them the guide;
  2. book their missions together;
  3. scan their packs;
  4. walk through a mission;
  5. hand out together;
  6. explain what's tracked;
  7. who to message;
  8. notifications on;
  9. pay, and earning more.
- **A welcome message for the group chat,** with the guide link. It's in [templates/messages/onboarding-welcome.md](../templates/messages/onboarding-welcome.md).
- **A pickup notice builder:**
  1. the team leader picks one of their upcoming pickups;
  2. they type where they'll wait;
  3. they copy the notice into the group chat.
- **A link to their city's pickup sheet,** and how to use it.
- **Copy buttons on every answer,** to paste into WhatsApp.
- **This week's goal for their city:** missions done against the plan, with the city's pace.

## 3. How the pickup sheets work today
Each city has its own Google Sheet, edited by its team leader. The guide reads it within a few minutes, with nothing to publish and no redeploy.

**Columns** (read by name, so their order can change but the names can't):

| Type | Day or date | Start | End | Note |
|---|---|---|---|---|

**Kinds of row**

| Type | What it does | Example |
|---|---|---|
| Every week | The usual times. They repeat every week, so nothing needs touching. | Every week · Tuesday · 3:00 PM · 4:00 PM |
| This date only | A different time on one date. It replaces the usual pickup that day, and the usual times come back the week after. | This date only · Fri 16 Oct · 9:00 AM · 10:00 AM |
| (two rows for one date) | Two pickups that day | |
| Cancelled | No pickup on a date. Leave Start empty to cancel the whole day, or give the start time to cancel just that pickup. | Cancelled · Thu 15 Oct |
| Notice | A message to the team, shown until the date given | Notice · Sun 25 Oct · · · New missions are out, book now! |
| A team leader's name | Who runs that pickup (or two names) | [Team leader's first name] · Tuesday 13/10 · 3:00 PM · 4:00 PM |

**Formats**
- Times: 9:00 AM, or 09:00.
- Dates: Fri 16 Oct, or 16/10/2026.
- Rows with a past date hide themselves.

**How the guide reads it**
- It first tries the sheet's published CSV address, then the link-shared address.
- It keeps the last good copy on the phone, so pickups still show offline.
- It shows each pickup as "Next" or "Now", and adds "New time", "Extra" or "Cancelled" tags.
- It flags rows it can't read, and team leader names it doesn't know.

## How the Denmark sheets are actually used (16 December)
- **Aalborg** uses the format as designed: weekly rows, Monday to Thursday 3:00 to 4:00 PM, Friday 6:00 to 7:00 PM.
  - Link: https://docs.google.com/spreadsheets/d/15QWUHNdvsVFJ524wS2F-Bj127xmQGk9LRhwyyAHssxk/edit
- **Copenhagen** has two team leaders and writes one dated row per pickup, with the team leader's name in Type.
  - Link: https://docs.google.com/spreadsheets/d/1voqYBObakPX0c25Tdsor9Iip5ZZmi0ziNB7Ax4k1bVE/edit
  - Its Note column also records what else happened at a pickup: offboardings, onsite trainings, extra pickups, cleaning. **The sheet doubles as the team leaders' activity log.** Any replacement has to keep that, because team leader activities are what they're paid for.
  - Its last row is Monday 7 December, and it has no weekly rows. **The guide shows no upcoming Copenhagen pickups until the next ones are added.**
- **Exports** (team leader names replaced) are in [reference/pickup-sheets/](../reference/pickup-sheets/).

## 4. Proposal for the new system
The draft sheet's single Pickup times tab has weekly rows only, and would put every team leader inside the master sheet with every answer. Instead:
1. **Keep one pickup sheet per city,** in the format above, edited by that city's team leaders and owned by the country owner. Denmark's four sheets are already live, and their team leaders are trained on them.
2. **In the master sheet, replace the Pickup times tab with a "Pickup sheets" list:** city, sheet link, owner, last change.
3. **The website and the agent read each city's sheet,** as the Denmark guide does today. The master can also pull the rows in read-only for the agent.
4. **Add the pickup place, unit and address to the Countries and cities tab,** so they're kept with the city. Under the login proposal they show only inside the app.
5. **Keep the Note column, or add a column for team leader activities** (offboarding, onsite training, extras), so the sheet, and later the platform, also records what each team leader did.
6. **For cities with lockers, not team leader pickups (NYC),** a "How you get your packs" setting per city switches the pickup answers and hides the schedule.

## 5. Later: pickups managed in the platform
- **First step:** an "Edit my pickups" screen in the guide's team leader page. The team leader picks a date, sets a time, cancels or adds a notice, and it writes the row into their sheet. That needs a small script on the sheet and a personal link for each team leader. No platform work.
- **Long term:** the ops platform's Pick Ups section, which already has a 14-day pickup brief and pack reconciliation, becomes the source. The guide then reads pickups from the platform, next to bookings and packs. That's the same data the "Your packs" card and the packs-at-risk messages need.
- **Team leaders have already asked for this.** In October a Denmark team leader asked for a team leader view in the platform, with team bookings, packs scanned and moving missions.
