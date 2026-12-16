# The starter editor: the easiest best-practice way to start

> **Updated 16 December:** the editor now has 11 sections (messages, notices, campaigns, outgoing messages and questions to answer were added), and the website is built from it with each country's blocks. See [18-improvements-built.md](18-improvements-built.md) and [editor/README.md](../editor/README.md).

**In one line:** ops managers edit answers in simple forms, every change waits for approval, checks block anything that would break the guide, and publishing updates the website and the agent together. It runs from this repo today and costs nothing to start.

It sits between Scott's Google Sheet (option 1 in [13-editing-options.md](13-editing-options.md)) and an editor built into the ops platform (option 2, [14-ops-platform-editor.md](14-ops-platform-editor.md)). It keeps the sheet's content model and the same rules, so nothing written now is wasted if tech later builds the platform version.

![Editing one answer, with the BA preview on the right](img/editor-entry.png)

## Why this design

| Need (from doc 13) | How the starter editor meets it |
|---|---|
| A form per answer, not a crowded cell | One form per answer: question, short answer, steps, good to know, picture, urgent, ready-to-send, who to contact, other words BAs use |
| Shared wording with country amounts | Section 1 holds the shared wording with `{curly}` names; section 4 holds each country's amounts. Publishing fills them in |
| Only change what's different | Country versions and city changes are separate sections, so a country only writes what's genuinely different |
| Draft, preview, approve, publish | Draft > In review > Ready board. The preview shows the answer the way a BA reads it |
| Nothing goes live unchecked | The checks run on every change and refuse: a phone number or email in an answer, an unknown `{name}`, a link name removed without a redirect, a change pointing at a city or answer that doesn't exist |
| Version history and rollback | Every change is a pull request in git: who, what, when, and one-click undo |
| An API for the agent | `editor/published/<country>.json` is what the website and the agent both read, so they never disagree |
| Low cost, low setup | Free and open source. Hosting on Cloudflare Pages, where the Denmark guide already is |
| Team leader pickups | A city can point at its team leader sheet, and the guide shows this week's pickups live from it |

## How it works

```
 Ops manager                    The repo (GitHub)                        BAs and the agent
 ───────────                    ─────────────────                        ─────────────────
 edits a form   ──save──▶  draft (a pull request)
                           checks run automatically  ✔ / ✖
 approver moves it to Ready
 and presses Publish ──────▶  merged into main
                           Cloudflare rebuilds the site  ─────────▶  website, one page per country and city
                           published/<cc>.json updated   ─────────▶  chat agent (MCP server, Slack, ops platform)
```

How a BA's answer is chosen, for each city: the city's change, else the country's version, else the shared wording with the country's amounts, else "we don't have this answer for your city yet" (never another country's answer). This is the same order as Scott's sheet.

## What was tested

| Test | Result |
|---|---|
| Import of Scott's draft sheet | 30 shared answers, 2 countries, 3 cities, 7 Denmark versions, 1 New York change. Aalborg and Odense were added from the pickup sheets |
| Publish report against Scott's own counts | Copenhagen 30 of 30. New York 13 of 29, with exactly the 16 gaps his sheet lists (Q1, Q3, Q5, Q7, Q8, Q10, Q11, Q13, Q16, Q19, Q21, Q22, Q23, Q24, Q25, Q27) |
| The checks refuse bad changes | 5 of 5: a clean copy publishes; a phone number, an unknown `{name}`, a removed link and a change for a city that doesn't exist are all refused |
| Team leader sheet reader, on the real exports | 8 of 8. Aalborg shows today 3:00 PM and Friday 6:00 PM. Copenhagen shows "no pickups posted yet", because its sheet stops at 7 December |
| The built website in a browser | 6 of 6: Copenhagen 30 answers and none missing; Aalborg's live pickups; New York's 16 gaps shown as "not written yet" |
| The editor itself, end to end | Signed in locally, edited an answer, saved: it appeared on the Draft column of the board as its own branch, and that branch still passed the checks |

![Aalborg's pickup answer, with this week's times from the team leader sheet](img/aalborg-pickups.png)

## Sign-in: three choices

| Choice | Who can edit | Cost | Notes |
|---|---|---|---|
| Local only (`npx decap-server`) | Whoever runs it on their laptop | Free | For trying it out. No internet sign-in at all |
| GitHub sign-in through a small Cloudflare Worker ([sveltia-cms-auth](https://github.com/sveltia/sveltia-cms-auth)) | Anyone with a GitHub account added to the repo | Free | Each ops manager needs a GitHub account. Good for a pilot with two or three editors |
| [Decap Turbo](https://decapcms.org/turbo/) | Invited editors, no GitHub account needed, with roles | Free plan, paid plans for more | Hosted sign-in and user management. The Turbo backends ship in Decap from 3.17.0 |

Whichever is chosen, Cloudflare Access can sit in front of `/admin` so only company Google accounts reach the sign-in page at all.

Approval rights: GitHub's branch protection can require an approval from a named owner before anything merges, and a CODEOWNERS file can make the global owner approve shared wording while each country owner approves their own country's files. That is how "only the global owner changes shared wording" becomes a rule the tool enforces, rather than a rule people remember. (On a private repo, branch protection and code owners need a paid GitHub plan: check which plan Oppizi's GitHub organisation has.)

## Switching it on (about an hour for tech)

1. Move this repo to Oppizi's GitHub organisation (or keep it under Olivia's account for the pilot) and update `repo:` in `editor/admin/config.yml`.
2. Cloudflare Pages: connect the repo. Build command `python3 editor/tools/publish.py && python3 editor/tools/build_site.py`, output folder `editor/site`.
3. Pick a sign-in (above).
4. Turn on branch protection for `main`: require the "Guide checks" to pass and one approval.
5. Point a subdomain at it (Scott suggested field-guide.oppizi.com).

## What it doesn't do yet, and what would come next

- **Per-country permissions inside the editor.** With GitHub sign-in, anyone who can edit can open every section; the approval rules above stop them publishing outside their country. Decap Turbo's roles, or the ops-platform editor, would do this properly.
- **Building blocks and themes** ([11-design-notes.md](11-design-notes.md)). The content model already separates the shared core from each country's own layer. Blocks would be a new section ("which blocks this country shows, in what order") read by the website. That is the natural next step once the pilot settles.
- **Languages.** Decap supports translated fields. Add it when a country asks.
- **The agent's suggestions.** The knowledge base agent can open a pull request with a suggested new or improved answer (from questions BAs ask that the guide can't answer). It then lands on the same approval board as a person's change, so a person always approves it.

## Sources
- [Decap CMS](https://decapcms.org/docs) and its [editorial workflow](https://decapcms.org/docs/editorial-workflows/): saving creates a pull request, publishing merges it
- [Decap local proxy](https://decapcms.org/docs/decap-proxy/): the approval board works locally only in git mode
- [Decap Turbo](https://decapcms.org/turbo/) and [connecting a site](https://decapcms.org/docs/turbo-connecting-a-site/)
- [sveltia-cms-auth](https://github.com/sveltia/sveltia-cms-auth): GitHub sign-in through a Cloudflare Worker, works with Decap as well as Sveltia
