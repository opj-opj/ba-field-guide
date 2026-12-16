# D1. Who BAs send change requests to (conflict C1)

**The question:** when a BA needs to move a mission, is unwell, or has a mission request, do they message their team leader first, or the Oppizi app chat?

**Why it blocks:** the ready-to-send messages, the "who to message" table and the agent all have to give the same answer.

## What the content says today
| Where | What it says |
|---|---|
| The Denmark guide's ready-to-send messages (`editor/content/messages/dk-cantmake.json`, `dk-sick.json`, `dk-mission.json`, `dk-checkout.json`, `dk-suggest.json`) | "Your team leader, then the Oppizi app chat" |
| The Denmark guide's who-to-message table (`countries/dk.json`, contacts) | Moving a mission, unwell, suggesting a spot: the Oppizi app chat |
| The Denmark rule stated on 20 November | City group chat for pickups and questions during a mission, then the team leader, and failing that the Oppizi app chat. Weekend manual check-ins always go in the app chat |
| The 15 December direction (doc 12) | The app chat as the first port of call |

## Options
1. **App chat first** for change requests (matches 15 December, and lets the agent's Collect flow handle them).
2. **Team leader first, then the app chat** (matches the messages as written).
3. **Different per country:** keep both, set in each country's file.

## Once decided
Change the "who" line on the five messages above and the matching rows in `countries/dk.json`, then remove their "Open: conflict C1" notes. The editor shows both in sections 4 and 7.
