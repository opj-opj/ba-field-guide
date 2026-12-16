# Team leader pickup sheet: how it works

This is the "How to use" tab of each city's pickup sheet. It's already in use in Denmark. Start a new city from `team-leader-pickup-sheet.csv`.

**How this sheet works:** this is your city's pickup schedule. The BA Field Guide shows it to your team and updates within a few minutes of a change.

| If you want to | Do this |
|---|---|
| Keep your normal times | The rows marked **Every week** repeat every week, so you don't need to touch them. Only change one if your normal time changes for good. |
| Use a different time on one date | Add a row: **This date only**, the date (for example Fri 16 Oct) and that day's times. On that date it replaces your normal pickup. The next week your normal times come back by themselves, so there's nothing to undo. |
| Run two pickups on that date | Add a row for each one. |
| Have no pickup on a date | **Cancelled** and the date. Leave Start empty to cancel the whole day, or put the start time to cancel just that pickup. |
| Send a message to your team | Put **Notice** in Type, the last day it should show in Day or date, and the message in Note. Example: Notice, Sun 25 Oct, "New missions are out, book now!" It disappears by itself after that date. |
| Say who runs a pickup | Put the team leader's first name in Type (or two names). |

**Formats**
- Times: for example 9:00 AM and 10:00 AM. 09:00 works too.
- Dates: for example Fri 16 Oct, or 16/10/2026.
- Rows with a past date hide themselves. Delete them whenever you like.

**Please don't** rename the columns or add rows above the headings. The guide reads the columns by their names.

**Set-up for a new city (country owner)**
1. Copy the template into a new Google Sheet named "[City] pickups (BA Field Guide)", with a tab called Pickups.
2. Give the city's team leaders edit access.
3. Publish it to the web as CSV, or share it so anyone with the link can view.
4. Add the sheet to the city's row in the master sheet.
