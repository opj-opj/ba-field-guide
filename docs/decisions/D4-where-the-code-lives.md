# D4. Where the repo lives

**Today:** `opj-opj/ba-field-guide`, a private repo on Olivia's GitHub account. It holds company material (the Denmark guide, the draft sheet, team leader sheet links), so an Oppizi organisation repo is likely the right home (doc 12, decision 11).

## Options
1. **Transfer it to Oppizi's GitHub organisation** (keeps all history, issues and pull requests; GitHub redirects the old address).
2. **Keep it on Olivia's account for the pilot**, and add the tech team as collaborators.

## To transfer (about five minutes, by the owner)
1. Someone with rights to create repos in the Oppizi organisation confirms it can receive it.
2. In the repo: Settings > General > Danger zone > Transfer ownership, and pick the Oppizi organisation.
3. Update `repo:` in `editor/tools/make_config.py` and run it, so the editor saves to the new place.
4. Reconnect Cloudflare Pages to the new repo, and re-add any secrets (`SLACK_WEBHOOK_URL`).
5. Update the owners in `.github/CODEOWNERS` and turn on branch protection.
