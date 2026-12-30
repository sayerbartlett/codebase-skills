# Project record

Use one record per substantial task across all skills. Reuse the caller's
location. Keep Streamline runs under `docs/simplification/<run>/` when project
documentation is appropriate, otherwise in a persistent gitignored
`tmp/simplification/<run>/`. For other tasks prefer the repo's existing
`docs/plans/` convention or a gitignored `tmp/` directory. Use a unique
date and scope for the run. Keep raw output, screenshots and private
evidence in ignored project scratch only. Redact sensitive data.

Assessment and planning use ignored scratch by default. Verify with
`git check-ignore`. If needed create a dedicated scratch directory with its
own `.gitignore` containing `*`, never overwrite an existing file. If the
user forbids all writes or requests standalone read-only review, return the
record in chat. When resuming assessment from tracked records, read them
in place and keep new notes in the corresponding ignored run directory.
Only commit reports when tracked documentation is in scope. Never modify
the installed skills as a side effect of another project.

## Resume from state.md

Update this short entry point at each meaningful boundary, before handing
off and before context pressure. Link details instead of repeating them.

- Goal, exclusions, driver, original base SHA, initial dirty paths and any
  local differences in the baseline. Record the active mode for history.
- Last verified SHA and task commits, in-progress files and pending reviews,
  phase, completed work, remaining risk, next concrete action and what to read.
- Reproduction and verification commands, environment, evidence locations,
  known failures, decisions and the reason to revisit a rejected idea.

On resume read state first. Check branch, HEAD, ancestry, known upstream
drift (local tracking refs can be stale), diff, untracked paths, tests and
pending review results. Separate others' changes.
Invalidate affected proof and measurements if the inputs drifted. Preserve
the original comparison point. Never reset, replay or ship work blindly.
Resolve scope or run ambiguity before mutating. Prior records convey no
new permissions. Follow the current request.

## Reuse a finding

Trace only what the decision needs. Start with native docs and existing
ownership records. Follow the rule through inputs, decision, other writers,
consumers, exceptions and observable effects. Separate intended behavior,
observations and assumptions. Mark gaps or conflicts. Static registration
alone cannot establish live behavior.

For a material finding worth reusing, link the source or check in the same
record with its scope, revision and actual inputs, what it proves, remaining
uncertainty and when to reopen it. No separate catalog. Keep native records
authoritative for intent. Never infer authority from evidence.

On fresh runs too, verify dependencies before relying on a claim. Check
dirty and untracked inputs, configuration, schema, registration, jobs and
caller changes as relevant. A rule can change meaning at the same path and
symbol. Re-search the current scope for competing writers, indirect effects,
absent dependencies or exclusive ownership every time they matter. Bound
negative results by the search performed. Treat missing or stale evidence
as history, recheck affected claims and preserve dated valid observations.
Revisit rejected ideas with new evidence or a design addressing the prior
failure. Reuse never waives required verification.

## Reviewer value

For each assignment keep a short dated row in the decision record. Capture
driver's prior view, question, actual reviewer and effort, rounds, elapsed
time and reported usage if available, findings new to the driver, confirmed
impact, rejected claims with reasons, decision and resulting change to tests
or code. Mark unknown costs as unknown. Count a prevented regression only
with evidence such as a failing replay. Summarize assignments, material new
findings, false positives and demonstrated regressions caught by reviewer.
Distinguish unverified claims from false ones. Say what a solo pass missed
and which consultations were worth repeating. For standalone read-only
reviews put this in the reply.
