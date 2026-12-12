# Project record

Use one record per substantial task across all skills. Reuse the caller's
location. Keep Simplify runs under `docs/simplification/<run>/` when project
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
