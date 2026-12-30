---
name: full-send
description: Use only when the user explicitly requests full send or $full-send for the task. Complete verified local work, push task commits, deploy according to project rules and verify production.
---

# Full Send

Require an affirmative instruction for this task. Discussion, examples,
negation, saved state and ambiguous or conflicting modes never authorize
release. If paired with a methodology like Streamline or Brainstorm, follow
that method once. Execute [local work](../full-stop/references/local.md)
through its final verification. Honor reviewer preferences such as
`$full-send with Sol`. Reuse existing task commits after checking scope,
proof and review. No duplicate planning, checkpoints or reviews.

Full Send adds permission to push these verified commits on the current
branch and run this repo's documented deployment steps for the requested
change. Keep all other limits in the local workflow. Do not ship a partial
run. Never force-push.

The launching agent owns the final review and release decision. Keep
required independent reviews. Advice and automated checks inform this
decision. Never delegate approval or treat a reviewer verdict as clearance.

1. Establish the intended upstream, production target and rollout order
   from project rules before pushing. Identify push-triggered deployment,
   required checks and extra commands. Check the actual deployment inputs.
2. Fetch the intended remote and inspect tracking status. Check
   `git log --oneline @{u}..HEAD` and the outgoing diff. Verify each commit
   belongs to the authorized task, including any prior local checkpoints.
   Hold for unclear targets or unrelated commits. If upstream advanced,
   integrate per repo rules only when safe for owned commits and a clean
   checkout. Recheck the range, proof, affected reviews and recorded SHAs.
3. Before pushing, personally inspect the complete outgoing diff, interactions
   across commits, review findings and resolutions, required checks and
   rollback plan. Confirm the exact revision, destination and release inputs.
   Match the full range to the verified checkpoints and review, including
   disclosed proof deltas. Before any upload verify the entire payload,
   including untracked and ignored inputs. Hold if any part is unrelated,
   unauthorized, unverified or lacks its required review. Never move,
   delete or rewrite others' work.
   Require matching pre-release proof for changed effects that read-only
   live checks cannot exercise. Record detection and recovery options
   and residual risk. Hold if a binding check needs an unauthorized write.
   Record a brief release or hold decision with the evidence and risks.
   Hold for missing required proof, unresolved material findings or scope
   uncertainty. Follow the documented rollout order and complete all
   pre-push prerequisites. Push only the verified revision once. Confirm
   the destination ref matches. Drift requires a new decision.
   If a separate deploy is required, confirm the reviewed revision and
   payload still match immediately before deploying. Use an artifact ID
   or digest where available. If either changes, hold delivery, repeat the
   affected verification and reviews, and make a fresh decision. Avoid a
   second deploy when the push triggers it.
4. Wait for deployment completion. Verify status for the exact revision,
   then exercise the changed path read-only in production where possible.
   No production writes or jobs without separate authorization. If the repo
   has no deploy step, confirm the push and state what is and isn't live.
5. Resolve recoverable issues. If this release caused a production failure,
   use the documented safe rollback for only this task when authorized and
   verify recovery. If unsafe, stop further rollout and promptly surface
   the problem. Never discard another person's work or rewrite history.
6. Report the launching agent's decision and reasoning, commit hashes,
   destination, deployment and verification evidence, reviewer outcomes,
   any rollback or incomplete step and risks.
   State what the checks could not observe. A successful push alone
   cannot establish production health.
