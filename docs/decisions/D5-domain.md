# D5. The domain

**The question:** approval for field-guide.oppizi.com (Scott's suggestion), pointed at the Cloudflare Pages site.

**Why it matters:** the link goes in welcome emails, the app chat and the BA app. Changing it later breaks those links, so it's worth settling before rollout. The current Denmark link keeps working: old links redirect (106 of them, tested).

## Once decided
Add the domain in Cloudflare Pages (Custom domains), and set `GUIDE_URL` for the agent so its links use it.
