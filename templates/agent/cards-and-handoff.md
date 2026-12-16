# Agent cards, handoff and the availability tracker

## Change request card (type I1, and O2 replies)

| Field | Filled from |
|---|---|
| BA, BA id, city, country | The conversation |
| Mission: date, time, location | The BA, or their bookings if only one fits |
| Reason | One word only: unwell, clash, late, weather, other. Never the detail. |
| New date, time and location | The BA |
| Has the pack? | Their pickups. If not, the next pickup in their city. |
| Status | Info needed, Ready to approve, Done, Declined |
| Link to the chat | The conversation |

**Before the agent offers a new slot, it checks:**
- a move rather than a cancel;
- inside the check-in window;
- no more than the country's most missions a day;
- same-day only with a pack;
- no dates during a campaign break.

**When approved,** the platform updates, and the agent replies "all set!".

## Other cards
| Card | From |
|---|---|
| Urgent change | I2 (running late) |
| Manual check-in | I3, at weekends and out of hours |
| Check-out fix | I4 |
| Weather decision | I6 |
| Pay check | I8 |
| Bonus check | I9 |
| Create mission | I11, I12 |
| Pickup conflict | I13 |
| Pack assignment | I14 |
| Offboard or pause | I15 |
| Escalation | I17, I18, I22 |
| Glitch | I20 |

Every card stores a category, never health details, bank details or ID numbers.

## Handoff to the region's Slack support channel

```
New BA question for [region]
BA: [name or id] · [city], [country] · chat: [link]
Type: [I-number and name] · Urgent: [yes/no]
They asked: "[the BA's words]"
Agent already sent: [answer title and link], or "nothing yet"
BA was told: "A person from the Oppizi team will reply [today by ... / on Monday morning]."
```
The team replies in the thread, and the reply reaches the BA in the app.

## Availability tracker
Any reply that gives a time ("after my exams", "back in January") becomes a row, and the agent gets back in touch on that date, so the BA doesn't drop out of sight.

| Field | Example |
|---|---|
| BA, city | [id], [city] |
| Status | Active, Away, Paused, Leaving, No reply |
| Back from | A date, or a month if that's all they gave |
| Their words | "after my exams" |
| What they hold | [n] packs, jacket |
| Next contact | Set from "back from" |

On the next contact date: "hey [name]! welcome back. missions are live for [week], want to book in?"
