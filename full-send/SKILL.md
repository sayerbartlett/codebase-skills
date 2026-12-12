---
name: full-send
description: Use only when the user explicitly requests full send or $full-send for the task. Complete verified local work, push task commits, deploy according to project rules and verify production.
---

# Full Send

Require an affirmative instruction for this task. Discussion, examples,
negation, saved state and ambiguous or conflicting modes never authorize
release. If paired with a methodology like Simplify or Brainstorm, follow
that method once. Execute [local work](../full-stop/references/local.md)
through its final verification. Honor reviewer preferences such as
`$full-send with Sol`. Reuse existing task commits after checking scope,
proof and review. No duplicate planning, checkpoints or reviews.

Full Send adds permission to push these verified commits on the current
branch and run this repo's documented deployment steps for the requested
change. Keep all other limits in the local workflow. Do not ship a partial
run. Never force-push.

1. Establish the intended upstream, production target and rollout order
   from project rules before pushing. Identify push-triggered deployment,
   required checks and extra commands. Check the actual deployment inputs.
2. Fetch the intended remote and inspect tracking status. Check
   `git log --oneline @{u}..HEAD` and the outgoing diff. Verify each commit
   belongs to the authorized task, including any prior local checkpoints.
   Hold for unclear targets or unrelated commits. If upstream advanced,
   integrate per repo rules only when safe for owned commits and a clean
   checkout. Recheck the range, proof, affected reviews and recorded SHAs.
3. Follow the documented rollout order. Complete any pre-push prerequisites,
   then push once to the intended destination when ready. Avoid a
   second deploy when the push triggers it. Before any command that uploads
   local files verify the payload contains only the verified work, including
   untracked or ignored inputs. Hold if unrelated changes could ship.
4. Wait for deployment completion. Verify status for the exact revision,
   then exercise the changed path read-only in production where possible.
   No production writes or jobs without separate authorization. If the repo
   has no deploy step, confirm the push and state what is and isn't live.
5. Resolve recoverable issues. If this release caused a production failure,
   use the documented safe rollback for only this task when authorized and
   verify recovery. If unsafe, stop further rollout and promptly surface
   the problem. Never discard another person's work or rewrite history.
6. Report commit hashes, destination, deployment and verification evidence,
   decisions, reviewer outcomes, any rollback or incomplete step and risks.
   Never imply a successful push proves production is healthy.
