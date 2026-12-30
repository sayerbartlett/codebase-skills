# Shared local execution

Use once under an explicit execution mode. The launching model owns
investigation, implementation and decisions. The caller supplies the task
method and scope. Keep its stronger testing requirements. For Streamline,
apply the following checks within its waves and final pass, without starting
a second planning or review cycle.

## Scope and authority

Read AGENTS.md, CLAUDE.md and repo conventions. Inspect branch, original HEAD,
status, staged and unstaged changes, untracked files, and applicable hooks.
Keep the current branch. No new branch, worktree or PR. Record the starting
state and use the shared [project record](../../council/references/memory.md)
for substantial tasks. Resume only after reconciling it with the checkout.

Both execution modes authorize scoped edits, local builds, test servers,
screenshots, browser automation in a new tab, Playwright, independent reviews
and verified local commits. Follow repo rules on how to run them. Use local
or isolated test data. Check side effects of scripts and hooks. Neither mode
by itself grants changes to environment settings, DNS, security settings,
production data, outside repos, external messages or unrelated actions.
Only Full Send adds its explicit shipping authority. Require specific
permission for destructive actions on real data or shared state, actual
migrations, security exceptions, expanded rollout or changes to behavior
or guarantees beyond the request. A plan or prototype grants none.
Reversible code removal and isolated rehearsals can stay in scope.

## Plan and prove

1. Establish the user-visible goal, scope, risks, approach and how to prove it.
   Reuse prior planning. For consequential new design decisions, invoke
   [Council](../../council/SKILL.md) once. Skip routine advice.
2. Make the smallest coherent changes. Run the relevant repo tests, lint,
   typecheck and build. Reproduce a bug before and after. For UI changes
   inspect desktop and phone screenshots (about 1440 and 390 pixels) and
   exercise the interaction. For other work use direct observable evidence.
3. Add focused regression tests for changed logic where useful. Copy or
   layout may only need direct proof. Streamline requires baseline behavior
   protection and comparative tests, with no test-count cap. Never weaken
   assertions or silently accept changed snapshots.
4. Use [Review](../../review/SKILL.md) before consequential checkpoints
   (shared logic, data, permissions, synchronization, migrations or public
   interfaces). Batch low-risk work. Require an independent cumulative
   review before completing any Streamline implementation or other substantial
   change. Routine isolated changes with direct proof can skip outside review.
   Record why. Reuse review covering the exact final scope and behavior.
   Re-prove fixes and resolve material issues before proceeding.
5. Never make an empty commit or ship an intermediate wave. For Streamline,
   checkpoint each proven wave locally, with cumulative review before the
   final checkpoint.

## Match the checkpoint

Inspect status and the complete owned diff. Isolate mixed edits safely
or ask first. Never stash, reset, discard or sweep in unrelated work.

- Match each wave to its [reviewed snapshot](../../review/SKILL.md#establish-exactly-what-changed)
  and documented proof delta. For low-risk work allowed to skip or batch
  review use the driver's verified snapshot until the required review.
- Stage only the wave's explicit files with `git --literal-pathspecs add -- <paths>`.
  Verify the expected parent, paths, modes, deletions and staged blobs
  (`git --literal-pathspecs ls-files --stage -- <paths>`). Check for unstaged
  differences on those paths. A path commit reads the working files.
- Use `git --literal-pathspecs commit -m "..." -- <paths>` with the same paths.
  After hooks verify the actual parent, complete commit diff and remaining
  status. For cumulative review also match the combined scoped result
  from the original base through the final staged and committed trees,
  including earlier checkpoints.

On drift stop before the next action. Reconcile and repeat affected proof
and review. Never claim different bytes were reviewed.

## Blockers and handoff

Work through recoverable failures. Continue independent safe work. If proof
fails, a required reviewer cannot run, an unresolved material risk remains,
or the next action exceeds permission, hold affected commits and release.
Keep prior checkpoints intact. Ask only for the decision needed using the
host's question tool if available (AskUserQuestion in Claude Code or the
available request_user_input variant in Codex). Use chat if unavailable.
Give the recommendation first with enough
context to decide. Silence grants nothing.

Report hashes, proof, tests, reviewer impact or skips, material decisions and
residual gaps. Link the project record. Use a local change summary if the
host supports it. Follow the invoking mode's delivery boundary.
