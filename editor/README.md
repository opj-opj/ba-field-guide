# The editor (starter version)

Ops managers change the guide here, in plain forms. Nothing goes live until someone approves it, and the checks
refuse anything that would break the guide. No spreadsheet, no code.

![The answers list](../docs/img/editor-shared-list.png)

## What's in this folder

| Path | What it is |
|---|---|
| `admin/` | The editor itself ([Decap CMS](https://decapcms.org)): `config.yml` sets the sections and fields, `index.html` loads it and adds a BA-style preview |
| `content/` | Everything the editor edits, one small file per answer, country, city or change |
| `published/` | What is live, one file per country. The website and the chat agent read only this |
| `tools/import_sheet.py` | One-off: reads the AI team's draft sheet (`reference/draft-sheet`) into `content/` |
| `tools/publish.py` | Checks everything and resolves each answer for each city (city change > country version > shared wording, amounts filled in) |
| `tools/preview.py` | Builds the website from `published/` into `site/`, using the AI team's preview design, with live pickup times |
| `site-src/pickups.js` | Reads a team leader pickup sheet and lists the coming pickups (same rules as the Denmark guide) |
| `tools/test_*.py`, `test_pickups.js` | Tests (see below) |

## The sections ops managers see

1. **Shared wording (every country):** the answer everyone starts from, with `{curly}` names where a country's amount goes.
2. **Country versions:** only where a country is genuinely different.
3. **City changes:** only for one city (a pickup place, a local rule).
4. **Countries and their amounts:** fill these in for a new country; the report shows what's still missing.
5. **Cities and pickups:** how pickups work, and the team leader sheet link if there is one.
6. **Website text and topics.**

## The approval step

Every save is a **draft**. The board has three columns: Draft, In review, Ready. Publishing a Ready change merges it,
the checks run, and the site rebuilds. Under the hood each draft is a pull request, so there is a full history of who
changed what and when, and any change can be undone.

![The approval board](../docs/img/editor-workflow.png)

## Try it on your laptop (no login, nothing goes online)

```
python3 editor/tools/publish.py && python3 editor/tools/preview.py
MODE=git npx decap-server                 # in the repo folder; keeps drafts as local branches
python3 -m http.server 8080 -d editor/site
```

Open http://localhost:8080/admin/ and click Login. Edits are saved as local git branches. (`MODE=git` is what makes
the Draft / In review / Ready board work locally.)

## Put it online (Cloudflare Pages)

1. Cloudflare dashboard > Workers & Pages > Create > Pages > connect this GitHub repo.
2. Build command: `python3 editor/tools/publish.py && python3 editor/tools/preview.py`. Output folder: `editor/site`.
3. Sign-in for editors, pick one (see `docs/15-starter-editor.md`):
   - **GitHub sign-in:** deploy the free [sveltia-cms-auth](https://github.com/sveltia/sveltia-cms-auth) Worker, then set
     `base_url` in `admin/config.yml`. Each ops manager needs a GitHub account added to the repo.
   - **No GitHub accounts:** [Decap Turbo](https://decapcms.org/turbo/) (hosted sign-in and roles; free plan available).
     Change `backend: name:` to `turbo-github`.
4. Protect `/admin` further with Cloudflare Access (company Google sign-in) if wanted.

## Tests

```
python3 editor/tools/publish.py --check   # the checks only
python3 editor/tools/test_publish.py      # the checks refuse a phone number, an unknown {name}, a removed link, a bad city
node editor/tools/test_pickups.js         # pickup sheet reader, against the real Copenhagen and Aalborg exports
python3 editor/tools/test_site.py         # the built site in a headless browser (needs playwright)
```

All of these except the browser test run on every pull request (`.github/workflows/checks.yml`).

## Today's report

`published/report.md`. Denmark: Copenhagen, Aarhus and Aalborg 30 of 30. Odense 29 of 30 (pickup times not set up
yet). New York 13 of 29, the same 16 gaps as the AI team's sheet.
