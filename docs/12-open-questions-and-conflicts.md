# Open questions and conflicts

Each needs one decision, so the guide, the sheet and the agent all say the same thing.

## Conflicts found in the Denmark content

| # | Topic | What conflicts | Decide |
|---|---|---|---|
| C1 | Who gets change requests | The guide's who-to-message table says the app chat for moving a mission, unwell and suggesting a spot. The answers and ready-to-send messages say the team leader, then the app chat. The 15 December direction makes the app chat the first port of call. | One route, then update the guide, the sheet and the agent together |
| C2 | Weather pay | The guide says a mission can be ended early and paid for the part done. A 9 December reply said cancelled missions aren't paid. | The rule for each case: moved, cancelled, ended early |
| C3 | Distribution minimum | BAs have been told "at least 70%" and "at least 75%" of the pack | One number, if one is used at all |
| C4 | Missed missions | In-app message 8 moves the mission without asking. The newer rule is to ask first. | Ask first (O2), then the wait before moving |
| C5 | In-app message 1 | The this-week message says "next week" | Fix the copy |
| C6 | Welcome message | At least three versions have been used since September | The one current version, per country |
| C7 | Can't check in (draft sheet Q10) | Ends with "message us in the app chat, we answer Monday to Friday", which drops the weekend manual check-in | Add the out-of-hours route (Q32, `{out_of_hours}`) |
| C8 | Link name for tax | The sheet uses `tax`, Denmark uses `tax-and-su` | Keep `tax-and-su`, or redirect it |
| C9 | Bonus wording | "first-time customers", "first orders" and "first-time eaters" are all in use | One term per country |

## Decisions for the AI team and ops
1. **Login:** which parts show only inside the app (team leader numbers, group links, addresses, personal data), and whether Denmark moves them now.
2. **Pickups:** one sheet per city (as Denmark today), or the master's Pickup times tab.
3. **The editor for the global version:** the sheet, an ops-platform editor, or a headless CMS ([13-editing-options.md](13-editing-options.md)).
4. **Who owns the shared wording,** since a change there changes every country.
5. **The agent:**
   - does it post as "the Oppizi team" or as a person?
   - its hours;
   - which Send types go live first;
   - the missed-mission wait;
   - the list of topics that always go to a person, per country.
6. **Notify:** a chat message only, or a chat message plus the push.
7. **Keys:** who changes the ops platform, and whether its server can hold a TalkJS secret key and a model key. Oppizi allows no Google Maps API keys, so check the policy.
8. **Data access:** which route is supported for per-BA data: Finland's per-BA page, Soleon, or another. On 19 November there was no API for mission results.
9. **The domain:** approval for field-guide.oppizi.com.
10. **Pay hold wording:** the exact line from the BA agreement for packs not returned, checked by whoever owns it before any message goes out automatically.
11. **Where the code lives:** an Oppizi GitHub organisation repo the tech team can reach, or Olivia's account. It's company material, so an Oppizi repo is likely the right home.

## For Olivia
- **How the switch went with Denmark's BAs:** Royce asked. A short account in your own words goes in [01-answers-to-the-ai-team.md](01-answers-to-the-ai-team.md), point 2.
