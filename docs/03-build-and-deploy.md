# Build, deploy and host

## What you need
- Python 3.
- The `src/` folder of this repo. It holds:
  - the code and content: `build.py`, `v89_content.py`, `poc.py`, `app.js`, `style.css`, `map_gen.py`;
  - the drawings and fonts: `numfont.b64`, `logo.b64`, `map.svg`, `lens.svg`, `qr.svg.txt`, `svgs.json`;
  - the media: `flyering-how.mp4`, `flyering-how.jpg`, `referral-part-1.jpg`, `referral-part-2.jpg`, and the `icons/` folder.
- No other packages. `tools/export_knowledge.py` also needs `beautifulsoup4`.

**Contacts in this repo are placeholders.** The real Denmark team leader numbers, WhatsApp group links, storage addresses and pickup sheet ids are only in Olivia's local copy of `build.py` (BA_FIELD_GUIDE/src). Copy the `CITIES` block, and the Aarhus and Odense sheet ids, in before building the live site. The Copenhagen and Aalborg pickup sheet ids are already in.

## Three builds

| Command (run inside `src/`) | Writes | Use |
|---|---|---|
| `PREVIEW=0 python3 build.py` | `site/` and `ba-field-guide.html` | The live Denmark guide |
| `python3 build.py` | `site-preview/` and `ba-field-guide-preview.html` | A preview with a "Preview" bar and a What's new page |
| `POC=1 PREVIEW=0 python3 build.py` | `site-poc/` | The showcase: the live guide plus the proof-of-concept pages (Your week, Campaign cards, Every country) and the A to Z index |

Each `site*/` folder holds:
- `index.html`, the whole guide in one file;
- the images and video;
- the home-screen icons and `manifest.json`.

Upload every file in the folder, not only `index.html`.

## Deploy (how Denmark is done today)
1. Rebuild, then zip the `site/` folder.
2. Cloudflare dashboard → Workers & Pages → the project → Create a new deployment → Production → drag in the zip → Deploy. The address stays the same.
3. Write a short change note: what changed, and which answers. A template is in [templates/deploy-change-note.md](../templates/deploy-change-note.md).

Deploys are done by Olivia. The live project is old-hall-2170; the showcase is square-mode-857c.

## What updates without a deploy
- **Pickup times and team leader notices**, from each city's pickup sheet, within a few minutes.
- **The app chat "Online now" status**, worked out on the page from the hours, in Danish time.
- **The pay-day calculator and "book through to" dates**, worked out on the page from today's date.

Everything else (answers, messages, cities, routing) needs a rebuild and an upload. That's the main reason to move content into the sheet.

## Export the content for an agent or a sheet
```
pip install beautifulsoup4
python3 tools/export_knowledge.py
```
This writes `data/knowledge-denmark.json` with:
- 30 answers, each with its id, number, topic, question, short answer, full text, search words, links to other answers, ready-to-send messages and live link;
- the 16 ready-to-send messages;
- who to message for each topic;
- the 67 search patterns;
- the old-link redirects.

## Moving to field-guide.oppizi.com
When the new site is live, point the old Denmark address at it, so every link already sent in chats keeps working. Each old answer id should land on the same answer: `#cant-check-in` goes to `/dk/<city>/cant-check-in`. The guide's alias list (in the export, under `aliases`) maps the older ids too.
