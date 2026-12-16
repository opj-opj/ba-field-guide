# Connecting to the Oppizi platform, and login

The focus is how the data is used. How each connection is built is for the tech team to decide.

## 1. What already exists to build on

| Piece | What it does today | Source |
|---|---|---|
| Ops platform (ops.oppizi.com) | Dashboard alerts with Notify buttons, Pre Ops, Recruitment (OB Tracker: Pre-Access, WFR, Active), Campaigns, Performance, Pick Ups (a 14-day pickup brief and pack reconciliation), Offboarding | Platform review, 15 December |
| Personal BA link | The OB Tracker's "Link" button copies a personal page for each BA (`/public/ba/<token>`) with "Move a mission" and "Know a spot we don't use?" | Platform review |
| Finland's guide | Reads a per-BA page from the ops platform (`/public/ba-onboarding/<token>`) and shows the BA their week, results and payments | Nico's Finland version |
| In-app messages | 13 push messages, one per dashboard alert, edited on the In App messages page; sent to eligible BAs only, one per item per day, at most 4 per BA a day, between 8:00 AM and 9:00 PM | Chat-bot review, 11 December |
| App chat | The Oppizi app chat runs on TalkJS; each BA's support conversation is named after their id | Chat-bot review |
| Soleon | Oppizi's AI agent layer: coding agents (Claude, Cursor or any MCP client) connect to the Oppizi platform through MCP. It works with any model and any cloud, with your own keys, and the tech team already uses it. | oppizi.com/animations/soleon-what-is.html |

**To confirm with tech:** Olivia noted on 19 November that there was no API to pull BA mission results into outside tools. Finland's per-BA page and Soleon suggest there are now routes. Tech should say which route is supported for the guide.

## 2. Four connections, each useful on its own
1. **The app opens the guide.**
   - A Help button in the BA app opens the guide inside the app, already logged in.
   - "Problem?" links on 4 screens (check-in, pickup, mission detail, payments) open the matching answer, for example `cant-check-in`.
   - No new screens are needed in the app.
2. **The guide shows the BA's own data.** The fields:
   - name, country, city, campaigns;
   - missions booked this week, and the next ones;
   - packs held against missions booked, and the next pickup;
   - pay this period, bonuses (paid and to come), the next pay day;
   - results: scans, sign-ups and first-time eaters per mission, flyers handed out as a share of the pack, the last 4 weeks.

   Finland already shows most of these. The showcase's "Your week" page shows the Denmark version, with sample data.
3. **Notify sends a tailored chat message, not a push** (Olivia's stated preference).
   - A push can't be answered, and in Denmark about half of BAs have no device registered for pushes, so they stay flagged and get messaged by hand.
   - A chat message reaches everyone, can be replied to, and the agent handles the reply.
   - Each alert type gets a chat version of its message, built from the BA's data, with a link to the right section of the guide.
   - The sending rules stay the same.
   - **Technically,** the ops server posts into the BA's conversation through the TalkJS chat API, signed as the Oppizi team, with the secret key held on the server, never in the browser. A developer needs to confirm this.
4. **The agent acts through the platform.** It reads bookings and packs, and creates change-request cards for ops to approve. Soleon is the natural route.

## 3. Tailored messages, examples (wording to confirm)

| Alert | Opens | Message (sample) |
|---|---|---|
| Nothing booked this week | Booking | "hey [name]! do you need help booking your missions for this week? I see you haven't booked anything yet" |
| No packs, or not enough | Your packs and the next pickup | "You have [n] packs for [n] missions. Next pickup: [day, time, place]." |
| Packs idle or at risk | Your packs | "hey [name]! how many packs do you have please? our records show [n]. do you need help booking missions for them?" |
| Pay on hold (packs out, nothing booked) | Your packs and pay | Explains the hold: book the packs or return them. **The wording must match the BA agreement exactly; to be confirmed by whoever owns it.** |
| Results review | Your results | Names the mission and what was flagged, and links the guide's handing-out answer. A person sends it. It says "flagged for review", never that a BA will be cut. |
| Missed mission | Move a mission | "hey [name]! I saw you missed your mission on [day] at [time] at [location]. all good? when can I move it to?" (ask first, then move) |

The full list of 14 outgoing message types is in [09-agents-and-connectors.md](09-agents-and-connectors.md).

## 4. Login: one public guide, personal parts inside the app

**What can be public** (like a help centre):
- how booking, check-in, handing out, pay rules, bonuses and results work.

**What should only show inside the app, or after sign-in:**
- team leader phone numbers;
- WhatsApp group invite links;
- storage and pickup addresses;
- the BA's own bookings, packs, pay and results.

Denmark's guide currently shows the first three on an unlisted public link.

**Ways to know who's reading, best first**
1. **Inside the Oppizi app.** The app opens the guide and passes the BA's identity, so there's nothing to remember and nothing to type. This is the end goal.
2. **One personal link, remembered on the phone.**
   - The BA taps their personal link once, for example in the welcome email or the app chat welcome, and the guide remembers them on that phone.
   - After that, any shared answer link opens with their own data.
   - The platform already creates a personal link for every BA. The welcome email only needs to fill in each person's link, which most email tools can do.
3. **A sign-in link by email.** If the link is lost, the BA taps "See yours", enters their email, and gets a link. This is a small build.
4. **Not recommended: a shared password per country.** It leaks, has to change when people leave, and breaks shared links.

**Safety rules for any personal link**
- Read-only.
- The guide removes the personal part from the address bar as soon as the page opens, and never puts it in a copied link, so a BA can't share their pay by pasting a link into a group chat.
- Switched off at offboarding.
- "Not you? Sign out", for shared phones.
- Keys to the platform stay on the server (the guide's Cloudflare Worker, or the ops server), never in the browser.

## 5. Privacy
- Agent logs, cards and the sheet store a category ("unwell", "pay check"), never health details, bank details or ID numbers.
- "Questions to answer" rows carry no names or phone numbers. The draft sheet already says this.
- Each country checks the data rules that apply to it with whoever owns data protection.
