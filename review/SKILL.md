---
name: review
description: Independently check an implemented change or cumulative diff for bugs, regressions and unnecessary complexity. Supports named reviewers and bounded follow-up. Use council for plans.
---

# Review

The launching model owns the verdict. Standalone review is read-only unless
fixes are requested. During implementation, use the caller's edit authority.
This skill never commits, pushes or deploys.

## Establish exactly what changed

Read the request, repo rules and `git status --short`. Identify the original
base, task paths, untracked files and any unrelated edits. Review the scoped
`git diff HEAD -- <paths>` plus new files for uncommitted work. For a series
use `git diff <original-base> -- <paths>` plus new files, accounting separately
for pre-existing edits and unrelated commits. Inspect renames, deletions and
callers. If mixed ownership is unclear, do not edit or include others' work.
Record scope, diff size, checks run and any existing failures. Check the diff
yourself first. Reproduce concerns when safe. Never claim unrun checks.

Freeze the base and owned change. Record exact paths, content identities,
modes, additions, renames and deletions. Bind proof and verdicts to this
snapshot. Distinguish each wave from the combined change since entry.

## Get independent criticism

Use [reviewer selection and transport](../council/references/reviewers.md).
Honor requests like `$review with Fable`, `$review with Opus and Fable`,
`$review with Sol` or `$review with Neon`. Default to one correctness reviewer.
Add architecture review for materially changed boundaries or a broad final
assessment. Batch related work. Use one brief per reviewer and snapshot.

Supply the exact authorized change, goal, surrounding code, callers,
evidence and remaining uncertainty under the shared access limits. Ask
reviewers to trace callers independently and look for counterexamples,
broken callers, data loss, regressions and avoidable complexity.
Ask for stable finding IDs, file and line, impact,
reproduction or proof, smallest remedy and verdict. Skip cosmetic nits.
For a Streamline run supply the behavior inventory and original comparison
point. Check interactions across waves, including removed code and tests.

## Decide

Verify every material finding. Severity follows demonstrated consequences,
including rare cases with serious impact. Reject unsupported claims with
evidence. Record disagreement. Never waive a real regression for a vote.

- For review only, report prioritized findings and remaining gaps. Do not
  apply fixes, write files or change tests. Keep the record in the reply.
- With edit authority, resolve confirmed in-scope problems with the smallest
  change. Re-run proof and inspect the revised diff. Flag unrelated issues
  separately. Do not broaden the task to satisfy a reviewer.
- Allow up to three rounds per distinct checkpoint including its fixes.
  Refreezing the same change cannot reset this budget. A context request
  alone is no verdict or extra round. Respect overall resource limits.
  Reopen affected reviews for unresolved material findings, changed logic
  or material drift in scope, assumptions or proof.
  Send prior IDs, evidence, decisions and the delta. Reuse completed
  reviews of identical scope.
  Stop early when settled. If the final logic is unreviewed or a material
  issue remains unresolved, hold affected delivery. If the limit binds,
  report the gap and decision needed. Never bypass required review.
  A substantiated rejection by the driver closes a finding.

For later test edits, reuse review only for a case the reviewer explicitly
requested. The diff must add just that case on test-only paths, change no
behavior, shared fixture, harness or existing expectation, and pass on the
required versions.
Record the delta, results and why the verdict holds. Identify it as added
after review. Otherwise obtain bounded delta review or hold.

Report actual reviewers, rounds, scope, before/after size, findings fixed or
declined, checks, and unresolved risks. Distinguish the driver's conclusion
from each reviewer's verdict. Record [reviewer value](../council/references/memory.md).
If independent review is unavailable, provide your own findings labeled as such.
