# Reels-to-skills loop: every reel makes the pack better

Standing instruction from Abhi (2027-01-02): use all reels he gives to
improve the high-impact skills and make a better version of them. This
is the documented workflow. It runs per reel, not as a someday batch.

## The loop (per new reel/link)

1. **Note it.** Read the reel/post, separate verified facts from creator
   claims, find the public source behind any comment-to-get-it gate.
   Never invent repo names, commands, licences or numbers. Save notes;
   update cumulative memory. (Daily cumulative report email at 14:00 IST
   is separate — no per-reel email unless Abhi asks for that one now.)
2. **Extract the rule.** Reduce the reel to one or more testable rules:
   "when X, do Y, because Z; fails when W." A claim with no mechanism,
   no evidence and no failure condition extracts to nothing — record it
   as labelled claim, do not bake it into a skill.
3. **Map to skill.** Find the owning skill in `INDEX.md`. If none owns
   it, decide: extend the nearest skill, add a shared reference, or —
   only for a genuinely new domain — propose a new skill to Abhi.
   Install-count and agent-count claims map to the router's restraint
   rules, not to new installs.
4. **Refine skill + compact.** Add the rule in original wording (never
   copy creator text) to the owning skill, usually under
   "Reel-refined rules", and mirror it in `compact/<skill>.md` in
   compact notation. Resolve contradictions explicitly: restraint beats
   install-everything; autonomy is earned gate by gate; publishing,
   spending and sending stay human-gated.
5. **Eval case.** Add at least one routing/behaviour case to
   `evals/routing-evals.md` that would fail without the new rule,
   including a negative case when the reel pushes an anti-pattern
   (scraping, unnamed product, blind install).
6. **Changelog + map.** One `CHANGELOG.md` entry and one row in
   `REELS-REFINEMENT.md` (item → skill → change, or no-change + why).
   Counts stay consistent everywhere.
7. **Validate.** Frontmatter/name/not-for, compact parity, links,
   short-command uniqueness. Fix before pushing, never after.
8. **Push branch.** Push to the working branch (`v2-powerhouse` until
   PR #1 merges; a fresh `reels-refinement-<date>` branch after) and
   update the PR. Never merge to main without Abhi's word. Sync the
   installed Muse custom skills from the refined pack.
9. **Report.** Tell Abhi in chat: reel noted, rule extracted, skill
   refined (or no-change reason), eval added, pushed or held.

## Quality bars

- A reel changes a skill only if the rule survives grounding: mechanism
  stated, evidence labelled, failure condition named.
- One reel, one owning skill by default; cross-references over
  duplication (KISS/DRY). Shared rules go in `shared/`, not copied.
- New tools/repos from reels are candidates, not installs: audit first
  (`high-impact-security`), one at a time, dry-run, least privilege.
- If a reel contradicts an existing rule, the stronger evidence wins
  and the contradiction is recorded in `REELS-REFINEMENT.md`, not
  silently overwritten.

## Anti-patterns this loop refuses

- Baking creator income/star/agent-count claims into skills as facts.
- Installing everything a reel lists; volume is a red flag.
- Copying creator wording, templates or paid material into the pack.
- Batching reels for weeks without refining; the loop is per reel,
  the email report is daily.
