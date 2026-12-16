# D3. Who owns the shared wording

**The question:** a change to the shared wording changes the answer in every country. Who approves it?

## Options
1. **One global owner** (for example the AI team or a global ops lead), with a backup.
2. **A small group** (two country owners in turn).

## Once decided
Put their GitHub usernames (or a team) on `/editor/content/shared/` in `.github/CODEOWNERS`, and turn on branch protection with "Require review from Code Owners". Then the tool enforces it. Each country owner goes on their own country's files in the same way. Branch protection on a private repo needs a paid GitHub plan.
