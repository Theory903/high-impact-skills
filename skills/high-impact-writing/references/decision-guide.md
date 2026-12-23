# Reader checks and factual precision

## WR-A · Select by reader
| Reader | Lead with | Keep close |
|---|---|---|
| Client | Verified outcome and user impact | Remaining action and known timing |
| Engineer | Reproduction or changed contract | Environment, error, evidence and recovery |
| Executive | Decision and stakes | Options, recommendation, uncertainty and ask |
| Support provider | Observed failure and help needed | Sanitized request context and reference ID |

## WR-B · Worked compression
Source facts: local verification succeeded, deployment and a server reload are pending, approval is needed. A short client update can read “The fix passed local checks. It will go live after deployment and the server reload. Please approve the release.” If the recipient cannot approve, name the pending dependency and remove the ask.

For a vendor returning 401, state which operations fail and which work. Ask the vendor to confirm access and configuration. Avoid asserting the feature is disabled until confirmed. Never include credentials. For a progress report preserve the exact test scope and environment.

## WR-C · Read without the conversation
For a decision document, answer from the draft alone who decides, what changes, what evidence supports it, what is unknown, when action is needed and what happens if delayed. Fix gaps or ambiguous pronouns. Cross-check every number, link, quote and name against the supplied evidence. Remove process commentary from the deliverable. For translated material check intent, negation, units and proper names in both languages. Use [document coauthoring and reader testing](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md) as a reference for long-form work.
