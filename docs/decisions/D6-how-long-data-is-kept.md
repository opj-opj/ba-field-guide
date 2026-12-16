# D6. How long hand-off logs and feedback are kept

**The question:** the agent's hand-off log and the site's feedback store keep cleaned text of what BAs asked. How long, and who can see it?

## What's built
- **Hand-off log** (`agent/handoff_log.py`): cleans names it can spot, phone numbers, emails, ID and bank numbers before saving. Deletes entries older than `retention_days` in `agent/settings.json`: **30 days, proposed**. `retention_agreed` is `false` until this is decided. The log is never committed to the repo.
- **Feedback store** (`functions/api/feedback.js`): "did this help?" per answer, and searches that found nothing, with numbers and emails removed. No cookies, no names, no BA ids. Deleted after `FEEDBACK_DAYS`: **90 days, proposed**.

## To decide
The two periods, who can read them (the weekly report needs a token), and whether BAs should be told in the guide (for example a line in the site text). Then set the values and `retention_agreed: true`.
