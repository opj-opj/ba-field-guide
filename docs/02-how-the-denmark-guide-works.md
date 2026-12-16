# How the Denmark guide works today

Live at https://old-hall-2170.opjtrash.workers.dev (Cloudflare). Built and run by Olivia since September 2026. It is one web page that works on a phone like an app.

## What a BA sees

| Page | What it's for |
|---|---|
| Home | Search, the "On a mission now" route, the eight topics grouped by before, on and after a mission, "a zero is always reviewed", and the next pickup in their city |
| Eight topics | Booking missions; Pickups and packs; Checking in and out; How to do a mission; Moving spots and help on the spot; Pay and bonuses; Promotions and referrals; Your results. 30 answers in all. Each topic opens with its steps, then every answer, open. |
| Planning my week | Booking, pickups and the change requests a BA needs before a mission |
| On a mission now | Check in, hand out, check out, with the urgent help one tap away |
| Mission card | One screen to screenshot before heading out |
| My city | That city's pickup times (live from the team leader's sheet), address and team leader, and a link to its group chat |
| Guided fixes | I can't check in; I can't log in to the app; My packs won't scan. One step at a time, with "try again" after each. |
| Still stuck? | Who to message for what, and 16 ready-to-send messages |
| Mission help (urgent) | Can't start, running late, packs won't scan, weekend check-in: the fastest route to a person |
| Welcome | A new BA's first week, step by step. It opens by itself on a phone's first visit, or with the link ending `#welcome`. |
| For team leaders | Their role, the weekly routine, a checklist for every new BA, copyable messages, links to each city's pickup sheet |
| A to Z | Every topic by keyword (showcase version) |

## How it finds the answer (search)
- Every answer has extra search words: the ways BAs actually ask, such as "rain raining snow wind cold storm" for bad weather.
- 67 search patterns catch whole questions, for example any pay word plus "when" goes to "When will I get paid?".
- Search allows typos (one letter off), word endings ("booking" finds "book"), and Danish letters.
- **It never ends in a dead end** (showcase version):
  - a near match shows "Closest answers";
  - no match shows the three most-asked answers;
  - either way, the right person for that topic is offered, with the question already written: the app chat for pay and manual check-ins, the group chat for pickups, quiet spots and weather, otherwise the team leader.

## How it stays correct
- **Every rule comes from Olivia.** Nothing is invented. When a rule changes, the answer changes, with the date noted in the source.
- **Links never break.** Every answer has a fixed id (such as `cant-check-in`). When answers were reorganised, old ids and old question titles were kept as redirects.
- **Wording rules:**
  - freelance language, never employment language;
  - "the Oppizi team", not a person's name;
  - 12-hour times;
  - no emojis;
  - no personal phone number for ops.
  - "A zero is always reviewed" is how mission review is explained: clear and visible, never a threat.
- **Pickup times update themselves** from the team leaders' sheets within minutes. Content changes need a rebuild and an upload.

## How it routes people (who to message)
The ladder on "Still stuck?" (Olivia, 20 November):
1. **Search the guide first.**
2. **The city's group chat:** pickups, check-in problems, questions during a mission, heads-ups (quiet spot, bad weather).
3. **The team leader:** anything just about you, such as changing a mission, running late or jackets.
4. **Failing that, the Oppizi app chat.** Manual check-ins (weekends and out of hours) and pay questions always go here.

The app chat hours are shown live as "Online now" or "Offline now, back ...": Monday to Friday, 9:00 AM to 5:30 PM, Danish time.

**Direction from 15 December:** the Oppizi app chat becomes the first port of call, and WhatsApp is for team leader communication. The ladder needs updating to match once that is agreed. See [12-open-questions-and-conflicts.md](12-open-questions-and-conflicts.md).

## How it's built
- `src/build.py` holds the page template, the cities, the ready-to-send messages, the routing and the search patterns.
- `src/v89_content.py` holds the current answers.
- `src/app.js` runs search, routing, the guided fixes, copy buttons, the pay-day calculator and the live pickup sheets.
- `src/style.css` holds the design.
- Running `python3 build.py` writes one self-contained `index.html` plus images, which is uploaded to Cloudflare.
- See [03-build-and-deploy.md](03-build-and-deploy.md).

## Proof of concept (showcase)
The showcase build (`POC=1`) adds three pages, all with sample data:
- **Your week:** bookings, packs, next pay day, results, a reviewed mission and move a mission, each card labelled with the platform source it would come from;
- **Campaign cards:** the real Denmark card and an empty one;
- **Every country:** the four layers, Denmark's settings next to an empty country, and every answer tagged by type.

Live at https://square-mode-857c.opjtrash.workers.dev.
