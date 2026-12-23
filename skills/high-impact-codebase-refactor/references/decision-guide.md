# Scope reconciliation and safe batching

## REF-A · Get a defensible denominator
Run python3 <skill-directory>/scripts/scope_inventory.py <project> --paths from an authorized environment. The helper lists repository-relative names and status without reading file bodies. Keep sensitive filenames local. It includes tracked paths and non-ignored untracked files, identifies tracked deletions and groups by top-level folder. It does not inspect nested submodules, classify generated code, detect modified tracked files or assess correctness. Inspect status, workspace config and submodules separately. Without Git or a compatible Python, inventory via the available file tree and state limits.

Classify unique paths by included, explicitly excluded and unresolved. Preserve untracked user work. Track review status separately from change status. A reviewed file can have several open findings. Refresh after moves, additions or deletions and explain the difference from baseline.

## REF-B · Worked audit
For 40 paths with 6 justified exclusions, the denominator is 34. If 22 are reviewed clean, 7 fixed and verified, 2 fixed pending verification and 3 unread, report 31/34 inspected and 29/34 resolved. Do not double count tests touched in several batches. If review found a defect whose intended rule is unclear, record affected callers, conflicting evidence and current behavior. Proceed with independent batches.

## REF-C · Order of changes
Start with a vertical slice around the highest-risk invariant. Capture its current behavior, edit the owner and all affected callers, then test. Separate purely mechanical diffs so reviewers can see the policy change. Before consolidating duplicate code, ask whether the two cases must evolve together. Keep independent rules separate even if the current implementation coincides. Close only after matching the final inventory to the evidence ledger.
