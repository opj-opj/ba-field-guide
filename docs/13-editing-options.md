# Where ops edit the guide: options beyond a Google Sheet

> **Built and tested:** a starter editor (a git-based CMS, option 3's approach at no cost) is in [editor/](../editor/README.md). See [15-starter-editor.md](15-starter-editor.md). It keeps the sheet's content model, so it can be swapped for the ops-platform editor later without rewriting anything.

The goal: country and ops managers change answers, amounts, cities and campaigns with no coding, and their change goes live without anyone deploying by hand.

## The part that matters whatever the tool: Publish updates everything
Ops managers should never "deploy". Pressing Publish (or Save, once approved) should update the website and the agent on its own. Tech sets this up once, in one of two ways:
- **The site reads the published content live,** as the Denmark guide already does with the pickup sheets. Changes show within minutes.
- **Publish triggers a rebuild:** the editing tool calls a deploy hook, and Cloudflare rebuilds and publishes the site in a minute or two.

The agent always reads the same published content, so the website and the agent never disagree.

## What ops need from the editor
| Need | Why |
|---|---|
| A form per answer, not a crowded cell | Long answers, steps and notes are easier to write and check |
| Rich text and pictures | Bold lead lines, steps, the check-in pictures |
| Shared wording with country amounts | Write once, fill in per country |
| Country and city permissions | A country owner edits their own country; shared wording has a global owner |
| Draft, preview, approve, publish | Nothing goes live unchecked (Scott's rule) |
| Version history and rollback | A mistake can be undone in one step |
| Languages | Some countries may want answers in their own language |
| Reusable blocks | Check-in help by time of day, pickup calendar, pay-day calculator, ready-to-send messages |
| An API | The agent and the website read the same content |
| Low cost and low setup | It has to be worth it for every market |

## The options

### 1. Google Sheet (Scott's draft)
- **Good:**
  - familiar and free;
  - already designed, with a guided "Start here", progress per country and a New country template;
  - quick to pilot.
- **Limits:**
  - long answers in cells are hard to read;
  - formulas and structure are easy to break;
  - per-country permissions need protected ranges;
  - preview and approval need scripts;
  - version history is for the whole file, not per answer.
- **Best for:** the Denmark pilot and the first countries.

### 2. An editor inside the ops platform
- **What it is:** a "Field guide" section on ops.oppizi.com.
- **Good:**
  - ops already log in there, with country access already set;
  - amounts such as pay per mission, bonus, check-in window and the campaign offer can come straight from platform settings and campaigns, instead of being typed twice;
  - pickups, bookings and alerts sit next to the answers;
  - the agent and Notify messages read the same place.
- **Limits:** tech has to build the forms, preview, approval and history.
- **Best for:** the long-term global version, if tech has the capacity.
- **How it could be built:** see [14-ops-platform-editor.md](14-ops-platform-editor.md).

### 3. A headless CMS
- **What it is:** a content tool with forms, roles and an API. Examples to compare: Storyblok, Contentful and Sanity (hosted); Directus and Strapi (open source, can run on Oppizi's own servers).
- **Good:**
  - a form per answer with rich text and images;
  - drafts, preview, scheduled publishing, roles and version history come built in;
  - languages built in;
  - reusable blocks;
  - an API for the site and the agent;
  - deploy hooks for Publish.
- **Limits:**
  - another login for ops;
  - a cost per seat or per plan on the hosted ones (check the current plans);
  - tech sets up the content model once.
- **Best for:** the global version if tech would rather not build forms. It also fits the shared-core-plus-local-blocks idea in [11-design-notes.md](11-design-notes.md).

### 4. Notion or Airtable as the editor
- **Good:**
  - familiar to many ops teams;
  - a database per country or a filtered view per country;
  - forms and comments;
  - an API.
- **Limits:**
  - approval and preview are manual (a status field);
  - API limits;
  - formatting from Notion takes work to convert cleanly.
- **Best for:** a quick step up from the sheet without new tooling.

### 5. An off-the-shelf help centre
- **What it is:** for example Intercom, Zendesk or Document360.
- **Good:**
  - fastest to stand up;
  - built-in editing, languages and search;
  - some include their own AI agent that answers from the articles.
- **Limits:**
  - the guide's custom pieces become plain articles (check-in help by time of day, pickup calendar, pay-day calculator, ready-to-send messages, per-city pickups);
  - their agent lives in their own chat widget, not in the Oppizi app chat;
  - cost and lock-in.
- **Best for:** only if speed matters more than fit.

## Comparison

| | Sheet | Ops platform | Headless CMS | Notion or Airtable | Help centre |
|---|---|---|---|---|---|
| No coding for ops | Yes | Yes | Yes | Yes | Yes |
| Setup by tech | Small | Large | Medium | Small | Small |
| Per-country permissions | Workable | Yes | Yes | Workable | Yes |
| Preview and approval | Needs script | Build it | Built in | Manual | Built in |
| History and rollback | Whole file | Build it | Built in | Partial | Built in |
| Amounts from platform data | No | Yes | Through tech | No | No |
| Custom blocks | Through the site | Yes | Yes | Through the site | Limited |
| Agent reads it | Yes | Yes | Yes | Yes | Its own agent |
| Cost | Free | Build time | Plan or hosting | Plan | Plan |

## Suggestion
1. **Pilot on the sheet.** It's built, free and quick.
2. **Choose the global editor with tech:** the ops-platform editor if there's capacity to build it, otherwise a headless CMS.
3. **Keep the content portable from day one.** Use the same fields in every option: answer id, topic, question, short answer, steps, good to know, picture, urgent, type, country, city, campaign, ready-to-send message, who to contact, search words, status. Moving tools later is then an export and an import, not a rewrite.
