# Brief: how the guide was received, the proposed design, and the design points raised

Written 16 December 2026 from the agent-ops Slack thread of 15 December (Scott Braddon, AI product developer; Royce Caldwell, New York; Olivia Polins-Jones, EU operations), Scott's draft sheet and his preview website.

## 1. The initial reaction

**Scott**
- He introduced the guide to Royce as a knowledge base for answering BA questions in the app, and noted that in Europe BA questions are asked to go through the app rather than WhatsApp.
- He asked Royce whether that would be realistic in New York. If so, he could build an agent that answers questions on the platform as it exists today. It would not be a full move away from WhatsApp, only for BA questions.
- He then paused NYC content ("hold off on adding anything about NYC to your website") until three things are worked out:
  1. how ops can manage and update it without coding;
  2. how an AI agent can read it on demand, up to date and for a specific country;
  3. whether it needs a password, possibly by living in the mobile app.
- About two hours later he shared a full proposal (section 2), a working preview site, a diagram, and a draft Google Sheet. He offered to write detailed Claude skills for filling in and managing the sheet, so Claude can build the starting sheet, and said he can probably get approval for field-guide.oppizi.com once everyone agrees.
- He agreed to a Slack handoff for questions the agent can't answer.

**Royce (New York)**
- He is enthusiastic and thinks it's realistic for NYC because it's questions only. NYC's repeat questions are booking, cancelling, office hours, pack pickup, lockers and bonus rules.
- He wants two things in place:
  - live mission problems (check-ins, wrong packs, running late) stay on WhatsApp for now, because they need a person fast;
  - a clear handoff to the office when the agent doesn't know the answer.
- He asked to add NYC to the guide, because packs, lockers and pay work differently there, and to hear how the switch has gone with Denmark's BAs.
- He likes that the guide goes out in the app chat during onboarding, so BAs use it from day one, and wants to try the same with new NYC BAs.
- His view: if the agent lives in the app, BAs have a good reason to ask there first, and team leaders can still copy answers from the guide into WhatsApp.
- He has the Google Docs connector connected in Claude, and is gathering NYC answers ready for when the structure is agreed.

**Olivia**
- She explained how Denmark uses it. The guide works in WhatsApp too. Team leaders copy answers from it, and BAs in the group chats copy links to send each other answers, so people become self-reliant.
- New BAs get an onboarding message in the Oppizi app chat with the guide linked, and the app chat has the city's WhatsApp group in it. The aim is for the Oppizi app chat to be the first port of call, with WhatsApp, for now at least, only for team leader communication.
- She offered a full licence for an NYC version and agreed a clearer rollout comes first.

**Where it stands:** everyone agrees on the direction. Scott is designing the build, Royce is preparing NYC content, and the group meets on Tuesdays and Thursdays.

## 2. The proposed design (Scott)

Four parts:
1. **A hosted field guide website**, with a page for each country and city. His preview copies the Denmark guide's eight topics, has a city picker, an "On a mission now" panel with the three urgent questions, search, and a "Copy link" button on every answer. Links look like `/dk/copenhagen/cant-check-in`.
2. **A Google Sheet that holds every answer.** Publishing updates the website, through a "Field guide > Publish" menu still to be added. The draft has these tabs:
   - Start here
   - one tab per country (Denmark, United States, and New country as the template)
   - City changes
   - Pickup times
   - Questions to answer
   - Countries and cities
   - Shared wording
   - Amount names
   - Website text
   - Published
3. **A field guide knowledge base agent in Slack.** It learns from what the team answers in the support channel, suggests a change to the sheet and waits for a yes. This link is still to be confirmed (the dashed line on his diagram).
4. **The BA chat agent.** It answers from the published sheet, with a link, and can read the sheet but not change it. Anything it can't answer goes to a Slack support channel for each region, the team replies, and the reply reaches the BA in the app.

**The rule on his diagram:** nothing reaches the website or the BA chat agent until someone on the team approves it.

**How the sheet works, in short**
- Every answer is shared wording written once, with amounts in curly brackets, such as `{pay_per_mission}`.
- Each country fills in its amounts. For answers marked "Each country writes its own", it writes its own version.
- Any single city can override an answer on the City changes tab.
- The Published tab is the only thing the website and the agent read.
- The agent adds unanswered questions to "Questions to answer", without names or phone numbers.
- Denmark shows 30 of 30 answers ready. The United States shows 13 of 29 ready for New York.

## 3. Design points raised so far

| Raised by | Point |
|---|---|
| Scott | Ops can edit without code |
| Scott | The agent reads it on demand, up to date and per country |
| Scott | A password or login may be needed, maybe in the mobile app |
| Scott | Nothing is published without approval |
| Scott | Slack handoff when the agent can't answer |
| Scott | No agent in WhatsApp, so WhatsApp stays copy and paste |
| Royce | Live mission problems stay with a person, on WhatsApp in NYC |
| Royce | A clear handoff to the office |
| Royce | NYC differs on packs, lockers and pay |
| Royce | Onboarding through the app chat from day one |
| Royce | An agent in the app gives BAs a reason to ask there first |
| Olivia | WhatsApp still works through copy and paste. Team leaders and BAs already share answer links. |
| Olivia | The app chat is the first port of call; WhatsApp is for team leader communication |
| Olivia (open thoughts, not conditions) | Design as structure and use, not just looks: one shared core with room for each country and city to make it theirs, teams seeing what other markets use, and setting up a country's guide doubling as that team's onboarding. See [11-design-notes.md](11-design-notes.md). |

The answers to each point are in [01-answers-to-the-ai-team.md](01-answers-to-the-ai-team.md).
