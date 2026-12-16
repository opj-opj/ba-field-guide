# Review of the draft sheet ("BA field guide (draft)")

Reviewed 16 December 2026 against the Denmark guide's source (`src/build.py`, `src/v89_content.py`). Every Denmark value was checked against the line it comes from. **Denmark is done:** 30 of 30 answers, all correct. The additions below are optional extras taken from the guide, for the team to choose from.

## 1. What's strong
- **"Start here"** works as a guided manual. It has a table of "I want to... / open this tab / then", a step-by-step for adding a country, and a progress line per country ("Copenhagen: 30 of 30 answers ready").
- **Shared wording with amounts in curly brackets,** and an "Each country writes its own" marker for the answers that can't be shared.
- **City changes** lets one city differ without copying the whole country.
- **"Name in links"** has a "never change it" rule. 29 of the 30 already match Denmark's ids, so old links carry over.
- **Published** is the only tab the website and the agent read, stamped with "published at" and "published by".
- **"Questions to answer"** is filled by the agent without names or phone numbers, with a times-asked count.
- **Urgent?** puts questions first on the home page.

## 2. Denmark amounts: all correct

| No. | Amount | Sheet | Denmark guide |
|---|---|---|---|
| A1 | Day new missions are posted | Tuesday | Tuesday |
| A2 | Who to tell about a pickup problem | team leader | team leader |
| A3 | Charge for a lost pack | 500 DKK | 500 DKK |
| A4 | Hours we answer the app chat | Monday to Friday, 9:00 AM to 5:30 PM | same |
| A5, A6 | Check-in window | 20 minutes before, 30 after | same |
| A7 | Mission length | 3 hours | same |
| A8 | Pay for one mission | 450 DKK | 450 DKK |
| A9 | Bonus | 7.5 DKK per first-time customer with your code | 7.5 DKK per first-time eater with your code |
| A10 | Bonus window | 2 weeks | 2 weeks |
| A11 | Referral | 1,400 kr | 1,400 kr |
| A12 | Missions a friend must complete | 8 | 8 |

## 3. Denmark answers: correct, with things left out
Every answer in the sheet says something the Denmark guide says. Nothing in it is wrong for Denmark. Where it's shorter, these are the parts that matter:

| No. | What the sheet drops | Why it matters |
|---|---|---|
| Q1 | "Ideally by Friday", "up to 2 weeks ahead", "up to 3 a day", "collect the packs for all of them at one pickup" | Booking ahead and one pickup are the two things Denmark pushes most |
| Q3 | Who to send it to (team leader, then the app chat), the ready-to-send change request, and the unwell case | BAs paste that message word for word; it's what makes requests complete |
| Q5 | Real times (the Pickup times tab has 3 sample rows), the address and unit, "call or text your team leader when you arrive", "the week's times are pinned in the group chat" | BAs read this before every pickup |
| Q7 | The ready-to-send message (booked missions, and when they could collect) | Team leaders get a usable request |
| Q8 | The jacket at the first pickup, and what to return when stopping | About 16 Denmark chats are about leaving or pausing |
| Q9 | "Within 100 meters of your pin", and the 4 steps as pictures | Check-in fails when BAs stand too far away |
| **Q10** | **The weekend and out-of-hours route: do the mission anyway with a manual check-in, using the checklist** | **The most important gap: a Saturday BA would be told to wait for Monday** |
| Q11 | "If your team leader can't help, the app chat" | No dead end |
| Q12 | Forgot to check out, or phone died | A common request |
| Q17 | "Leaving the red circle is fine; ignore the app's 'Everything Ok?' message once you've told the group" | Denmark's radius is extended. This may be Denmark-only, so it belongs on the Denmark tab. |
| Q18 | What isn't part of the service: letterboxes and windscreens, reusing leftovers, smoking, calls and music | Client requirements |
| Q23 | "One mission's bonus can come over more than one pay day" | Answers the "my invoice is short" question |
| Q24 | Paid gross against the CPR number | Denmark-specific |
| Q25 | SU | Denmark-specific, about 15 chats on tax, SU and legal. The link is also `tax` where Denmark's is `tax-and-su`. |
| Q26 | Paid with the following week's pay | Answers "where is my 400 DKK" |
| Q27 | No limit on referrals; the friend must sign up with the number from the invite | Avoids disputes |
| Q30 | **"A zero is always reviewed"** | The agreed way to make mission review visible (19 November) |

**Suggested way to keep the sheet short and still complete:** keep the shared wording short, and let Denmark's own tab carry the Denmark-only lines. Add the missing questions as new rows: see section 5.

## 4. Columns worth adding
1. **Ready-to-send message,** with [brackets]. One per answer where the next step is messaging someone.
2. **Who to contact if still stuck:** a choice of group chat, team leader, app chat or office, set per country, which feeds the agent's handoff.
3. **How BAs ask it:** extra search words and common misspellings. Without these, search hits dead ends.
4. **Status and last reviewed:** draft, ready or approved, with who checked it and when.
5. **Built-in block:** an optional choice that shows a ready-made piece inside the answer, such as the check-in help by time of day, the manual check-in checklist, the pickup calendar, the pay-day calculator, the check-in pictures, or "a zero is always reviewed".

## 5. Questions Denmark answers that the sheet doesn't have yet
They're drafted in the sheet's own columns, in [templates/sheet-additions/extra-questions-denmark.csv](../templates/sheet-additions/extra-questions-denmark.csv). Every Denmark line is copied from the guide.

| No. | Question | Type |
|---|---|---|
| Q31 | I can't see any missions, or not the one I want | Fill in |
| Q32 | I can't check in, and it's the weekend or out of hours (urgent) | Own |
| Q33 | I forgot to check out, or my phone died | Shared |
| Q34 | I'm stopping missions. What do I give back? | Own (deduction wording per agreement) |
| Q35 | My invoice shows fewer bonuses than the app | Fill in |
| Q36 | What about SU? | Optional, Denmark only |
| Q37 | I know a great spot that isn't in the app | Shared |
| Q38 | Can I collect my packs over two pickups? | Shared |
| Q39 | When and where do I get my jacket? | Own |
| Q40 | What happens if a mission gets a zero? | Shared |
| Q41 | Who do I message, and for what? | Own |

The sheet has spare rows up to Q40, so one more row is needed, or Q39 can be folded into Q8.

## 6. Amounts worth adding
They're in [templates/sheet-additions/extra-amounts.csv](../templates/sheet-additions/extra-amounts.csv):

| Name | Denmark value |
|---|---|
| `{book_by}` | Friday |
| `{booking_window}` | 2 weeks |
| `{max_per_day}` | 3 missions |
| `{check_in_distance}` | 100 meters |
| `{quiet_spot_wait}` | 20 minutes (now written into Q17) |
| `{urgent_contact}` | your group chat or the app chat |
| `{out_of_hours}` | do your mission anyway, with a manual check-in in the app chat |

The last two make Q10 and Q11 shareable, while NYC can set them to WhatsApp.

## 7. Pickup times tab
The tab has weekly rows only (City, Day, Time, Address, Note), and every team leader would need edit access to the master sheet. Denmark's team leaders already keep one sheet per city, which also handles:
- one-off times on a date;
- cancellations;
- notices with an end date;
- which team leader runs each pickup.

**Proposal:** keep a sheet per city in the same format and have the master read them. See [07-team-leaders-and-pickup-sheets.md](07-team-leaders-and-pickup-sheets.md).

## 8. Website text
- W6 ("We don't have this answer for your city yet. Ask in the app chat") and W7 ("No answer for that yet. Try another word, or ask in the app chat") are dead ends.
- **Suggestion:** W7 shows the closest answers first, then the right person for that topic, with the question already written, as the Denmark showcase does.

## 9. Small consistency points
- **Choose one name for the bonus result,** and use it in Q22, Q23, Q28 and A9: "first-time customers", "first orders" or "first-time eaters" (Denmark's word).
- **Choose one currency style** per country: A11 uses "1,400 kr", the rest use "DKK".
- **Q27 says "Invite a friend with Earn more in the menu".** Check the button name in each country's app version.
