# Decisions that block rollout

One page each, so they can be settled in one call. Each says what's being decided, the evidence, the options, and exactly which file changes once it's decided. The full list of conflicts and decisions is in [../12-open-questions-and-conflicts.md](../12-open-questions-and-conflicts.md).

| # | Decision | Who decides | Blocks |
|---|---|---|---|
| [D1](D1-who-gets-change-requests.md) | Who BAs send change requests to (conflict C1) | Ops leads | The ready-to-send messages, who to message, the agent's Collect flow |
| [D2](D2-weather-pay.md) | Whether weather-cancelled missions are paid (conflict C2) | Ops leads, whoever owns pay | The bad-weather answer, the agent's I6 reply |
| [D3](D3-owner-of-shared-wording.md) | Who owns the shared wording | Ops leads, the AI team | Approval rules (CODEOWNERS), every country's content |
| [D4](D4-where-the-code-lives.md) | Where the repo lives | Tech, Olivia | Approval rules, Cloudflare deploys, the tech team's access |
| [D5](D5-domain.md) | field-guide.oppizi.com | Tech | Links in welcome emails and the app chat |
| [D6](D6-how-long-data-is-kept.md) | How long hand-off logs and feedback are kept | Whoever owns data protection | Turning on the agent log and the feedback store |
