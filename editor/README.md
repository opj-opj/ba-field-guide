# The editor and the website

Ops managers change the guide in plain forms. Nothing goes live until someone approves it, and the checks refuse anything that would break the guide or go against the rules. The website and the agent both read what's published, so they never disagree.

![The answers list](../docs/img/editor-shared-list.png)

## What's in this folder

| Path | What it is |
|---|---|
| `admin/` | The editor ([Decap CMS](https://decapcms.org) 3.19.0). `config.yml` is written by `tools/make_config.py`; `index.html` adds a preview that shows an answer the way a BA reads it |
| `content/` | Everything the editor edits: one small file per answer, country, city, message, notice, campaign and outgoing message, plus the settings files |
| `site-src/` | The website: `app.js` (pages, blocks, search, pay-day calculator, check-in help), `pickups.js` (team leader sheets), `blocks.css`, `sw.js` (works offline), `template.html` |
| `tools/import_sheet.py` | One-off: the AI team's draft sheet into `content/` |
| `tools/port_denmark.py` | One-off: everything the Denmark guide has that the sheet didn't (messages, who to message, pictures, the video, 67 search patterns, 107 old links, Q31 to Q41, the Notify messages), each from its source |
| `tools/publish.py` | Checks everything and resolves each answer for each city. Writes `published/` (public) and `build/private.json` (sheet links and Notify messages, never public) |
| `tools/build_site.py` | Builds the website into `site/`, and the sheet list for the pickup proxy |
| `tools/make_config.py` | Rewrites the editor's forms from the content (run after adding an amount, block or theme) |
| `tools/check_sheets.js` | The daily check that every city has pickups posted for the next 7 days |
| `tools/test_*` | Tests (below) |

Not committed (built every time): `published/`, `build/`, `site/`, and `functions/_sheets.js`.

## The sections ops managers see

1. **Shared wording (every country):** the answer everyone starts from, with `{curly}` names where a country's amount goes.
2. **Country versions:** only where a country is different, or writes in its own language.
3. **City changes:** only for one city.
4. **Ready-to-send messages:** what a BA copies, who to send it to and when, and which answers show it.
5. **Notices:** short-lived messages (holiday pickups, for example) that disappear on their end date.
6. **Campaigns:** the offer, bonus and code wording can differ by campaign. A campaign's amounts win over the country's.
7. **Countries:** amounts, blocks and their order, theme, app chat hours, pay rule, who to message.
8. **Cities and pickups:** other names for the city, its campaign, and its team leader sheet or fixed times.
9. **Outgoing messages (Notify):** never on the website. The agent only sends approved ones marked "the agent".
10. **Questions to answer:** what BAs asked that the guide couldn't answer, grouped weekly.
11. **Settings:** website text and topics, amount names, wording rules.

## How a BA's answer is chosen

City change, else the country version, else the shared wording with the amounts filled in (campaign amounts first). If none exists, the page says it isn't written yet for that city. Drafts are never shown.

## What the checks refuse

- A phone number or email in an answer, message or notice
- An unknown `{name}`
- A 24-hour time (for example 17:00) in a country that uses the 12-hour clock
- Wording against the freelance rules (`content/wording-rules.json`), such as "employee", "rating", "assigned", the break rule, the consequence of a zero, Olivia's name or "WhatsApp me". Each rule says why.
- A removed link name without a redirect, or a redirect to nothing
- A version, message, notice or change pointing at something that doesn't exist
- An unknown block, a block without the data it needs (the pay-day calculator without a pay rule)

The guardrails are applied automatically: urgent help always comes first, and "who to message" and the answers are always shown.

## The blocks each country can switch on

Notices, On a mission now (always), Check-in help by time of day, Pickup calendar, Pay-day calculator, A zero is always reviewed, Ready-to-send messages, Who to message (always), All answers by topic (always). The site has a gallery of them at `#/blocks`, with which countries use each one.

## Try it on your laptop

```
python3 editor/tools/publish.py && python3 editor/tools/build_site.py
MODE=git npx decap-server                    # in the repo folder: drafts become local branches
python3 -m http.server 8080 -d editor/site   # the site at http://localhost:8080, the editor at /admin/
```

## Put it online (Cloudflare Pages)

1. Workers & Pages > Create > Pages > connect this repo.
2. Build command `python3 editor/tools/publish.py && python3 editor/tools/build_site.py`. Output folder `editor/site`. The `functions/` folder (pickup proxy and feedback) is picked up from the repo root.
3. Optional settings: `CF_ANALYTICS_TOKEN` (Cloudflare Web Analytics, no cookies); a KV namespace bound as `FEEDBACK` with `FEEDBACK_TOKEN` (for "did this help?" and searches with no answer).
4. Sign-in for editors: see [docs/15](../docs/15-starter-editor.md).

## Tests

```
python3 editor/tools/test_publish.py      # 17: the checks refuse each kind of mistake; campaigns, notices, drafts, privacy, guardrails
node editor/tools/test_pickups.js         # 8: pickup sheet reader, on the real Copenhagen and Aalborg exports
node editor/tools/test_functions.mjs      # 9: pickup proxy and feedback store
python3 editor/tools/test_site.py         # 23: the built site in a browser (needs playwright)
node editor/tools/check_sheets.js --local reference/pickup-sheets --today 2026-12-16
```

All of them run on every pull request (`.github/workflows/checks.yml`).
