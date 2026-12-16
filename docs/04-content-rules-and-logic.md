# Content rules and logic

## Writing rules (these hold in every country)
1. **Only rules the country owner has stated.** Never invent a rule, a timing or a consequence. If a default would help, raise it as a question to the owner, not as wording on the page.
2. **Freelance, never employment.**
   - BAs choose and book their own missions.
   - No breaks rule, no ratings, no "shifts" language.
   - "Your schedule is yours."
3. **Clear, never threatening.** Mission review is explained as "a zero is always reviewed", never as a consequence BAs will face.
4. **"The Oppizi team",** not a person's name. No personal phone number for ops anywhere.
5. **Lead with the answer.** Every answer starts with one bold line (yes, no, or what to do), then the steps.
6. **12-hour times** (3:00 PM), no emojis, plain words.
7. **One fact, one place.** Other answers link to it rather than repeating it, so a change only happens once.

## How an answer is put together
- **Short answer:** the first line, which is also what search and the agent show first.
- **Steps or detail:** one step per line.
- **Good to know:** at most one short note.
- **Ready-to-send message:** where the next step is "message someone", with [brackets] to fill in.
- **Picture, if it helps:** for example, the four check-in steps.
- **A fixed id** that never changes after publishing, so links keep working.

In the Denmark source, answers link to each other with `{ref:key}`, drop in a ready-to-send message with `{msg:key}`, and drop in the urgent "change my mission" link with `{urgent}`.

## The 30 core answers, and how they map to the draft sheet

The type column is how each answer varies by country (Olivia to confirm):
- **Shared:** the same everywhere.
- **Fill in:** shared wording with the country's amounts.
- **Own:** each country writes its own.
- **City:** set per city.
- **Campaign:** set per campaign.
- **Optional:** not every country needs it.

| No. | Denmark id | Question | Type | Draft sheet |
|---|---|---|---|---|
| 1.1 | when-to-book | When can I book, and how many missions? | Fill in | Q1 |
| 1.2 | with-a-friend | Can I do missions with a friend? | Shared | Q2 |
| 1.3 | change-a-mission | I can't make a mission I've booked, or I'm unwell | Own | Q3 |
| 1.4 | cant-log-in | I can't log in to the app | Shared | Q4 |
| 2.1 | pickup-times | When and where are the pickups in my city? | City | Q5 |
| 2.2 | scan-packs | How do I scan my packs into the app? | Shared | Q6 |
| 2.3 | cant-make-pickup | None of the pickup times work for me | Fill in | Q7 |
| 2.4 | packs-and-jacket | How do I look after my packs and jacket? | Fill in | Q8 |
| 3.1 | how-to-check-in | How do I check in? | Shared | Q9 |
| 3.2 | cant-check-in | I can't check in | Fill in | Q10 (urgent) |
| 3.3 | check-in-times | When can I check in, and what if I'm running late? | Fill in | Q11 (urgent) |
| 3.4 | check-out | When and how do I check out? | Shared | Q12 |
| 4.1 | the-offer | What's the offer, and what do I say? | Campaign | Q13 |
| 4.2 | hand-out | How do I hand out flyers properly? | Shared | Q14 |
| 4.3 | nobody-taking | Nobody is taking flyers or using my code | Shared | Q15 |
| 4.4 | mission-length | How long is a mission? | Fill in | Q16 |
| 5.1 | move-spot | My spot is empty. Can I move? | Shared | Q17 (urgent) |
| 5.2 | what-counts | What does every mission need, to count? | Shared | Q18 |
| 5.3 | bad-weather | The weather has turned bad | Own | Q19 |
| 5.4 | police-security | The police or a security guard came over | Shared | Q20 |
| 6.1 | when-paid | When will I get paid? | Own | Q21 |
| 6.2 | how-much | How much do I get paid? | Fill in | Q22 |
| 6.3 | bonuses | How do bonuses work? | Fill in | Q23 |
| 6.4 | bank-details | What do I need to set up to get paid? | Own | Q24 |
| 6.5 | tax-and-su | How does tax work, and what about SU? | Own | Q25, but its link name is `tax`. Keep `tax-and-su` or redirect it, or old links break. |
| 7.1 | weekly-bonus | How does the 8-mission bonus work? | Optional | Q26 |
| 7.2 | referrals | How do referrals work? | Fill in | Q27 |
| 8.1 | your-results | What results count, and where do I see mine? | Shared | Q28 |
| 8.2 | good-mission | What does a good mission look like? | Shared | Q29 |
| 8.3 | how-checked | How are missions checked? | Shared | Q30 |

29 of the 30 link names already match Denmark's ids exactly, which means Denmark's existing links can carry straight over.

## The 16 ready-to-send messages (Denmark)

| Key | When a BA uses it | Sent to (Denmark) |
|---|---|---|
| cantmake | I need to move a mission | Team leader, then the app chat |
| sick | I'm unwell and can't do a mission | Team leader, then the app chat |
| friend | I want to do missions with a friend | App chat |
| mission | I want a mission that isn't in the app | Team leader, then the app chat |
| pickup | None of the pickup times work for me | Team leader |
| su | I've done 4 missions and want to try applying for SU | App chat |
| login | I still can't log in to the app | Team leader |
| scan | My packs still won't scan | App chat, after trying with the team leader |
| checkin | I still can't check in | Group chat or app chat, in chat hours |
| weather | The weather has turned bad | Group chat |
| police | Police or security came over | Team leader (a call, not a message) |
| checkout | I forgot to check out, or my phone died | Team leader, then the app chat |
| invoice | My invoice still doesn't add up | App chat |
| leaving | I'm leaving Oppizi | Team leader |
| suggest | I know a great spot that isn't in the app | Team leader, then the app chat |
| moving | I'm moving from a quiet spot (a heads-up) | Group chat, no need to wait for a reply |

The full wording of each is in [templates/messages/ready-to-send.md](../templates/messages/ready-to-send.md) and in `data/knowledge-denmark.json`.

## Urgent questions
- The draft sheet marks three as urgent and shows them first: I can't check in, When can I check in and what if I'm running late, and My spot is empty.
- Denmark's urgent page has four:
  - I'm at my mission and can't start it;
  - I'm running late or going to miss it;
  - My packs still won't scan;
  - I can't check in at the weekend or out of hours.
- **Suggestion:** add "My packs won't scan" and the weekend check-in path to the urgent list.

## Search logic (what the new site needs to match)
1. **Search words per answer:** the ways BAs ask, including misspellings and Danish words.
2. **Question patterns:** 67 of them. For example, a pay word together with "when" goes to "When will I get paid?".
3. **Forgiving matching:** one-letter typos, word endings, accents.
4. **No dead ends:**
   - if not every word matches, show the closest answers;
   - if nothing matches, show the most-asked answers;
   - always offer the right person for that topic, with the question already written.

The draft site currently needs every word to match, and otherwise shows "No answer for that yet".
