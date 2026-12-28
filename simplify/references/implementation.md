# Protect, simplify and verify

## Protect user work and stashes

Prefer a read-only comparison against the recorded revision or an authorized
isolated checkout. Keep the live checkout, index, untracked files and
existing stashes intact. Never use a blanket stash, clean, reset, restore
or checkout that discards changes to prepare a baseline. Do not force a
branch switch. Record the initial state in the private run's `state.md` and compare again
before any restoration. A concurrent change belongs to someone else until
proven otherwise.

If temporary stashing is necessary and authorized, limit it to paths
containing only this task's changes. Record HEAD, the ordered stash object
IDs and the expected staged, unstaged and untracked contents first. Use a
unique run marker. Check the command's exit status **and** verify exactly
one new entry, the prior list intact, the expected base, marker, paths
and contents. Save its full object ID in that same record.

- On failure, no change or uncertainty, stop the sequence immediately.
  Never restore from a cleanup trap or fall through to a previous entry.
  Inspect for partial effects even when Git reported failure.
- Check the destination for conflicts. Use `git stash apply --index`
  with the verified task object's full ID to restore it. Never
  select a restore by position, name or implicit latest. Never use
  `stash pop` or `stash clear`. Verify content and staging before cleanup.
  Remove only a verified task entry, and only when exclusive access and
  its current selector-to-ID match are certain. Otherwise preserve it and
  disclose the remaining state.
- If an operation touched or attempted to restore unrelated work, stop
  dependent edits. Preserve conflicts and unfamiliar files. Reconcile
  against the entry state, including untracked files and stash IDs.
  Never infer ownership from a matching filename or identical bytes alone.
  Record the [incident](reporting.md#operational-incidents) immediately
  and keep delivery on hold until preservation is verified. Ask before
  any recovery that might overwrite or delete user work.

## Protect the original first

Throughout implementation the comparison and rollback baseline is this
run's entry state, including on resume. The permanent project baseline
serves only to report historical progress.

Build a behavior inventory from the actual app, tests, docs and callers.
For each affected workflow name the inputs, preconditions, observable output,
side effects, invariant, evidence and remaining uncertainty. Cover relevant
success, boundary, failure and recovery paths. Examples include permissions,
rounding and dates, ordering, API and file formats, persistence and upgrades,
offline reconciliation, retries, concurrency and partial failures.

Run relevant checks before edits. Reuse baseline tests that can detect the
specific regression. Fill gaps with characterization tests against the
original implementation. Where feasible show a deliberate mismatch is
detected using a disposable fixture. Capture representative sanitized inputs
and expected outputs. Freeze time, random seeds and dependencies as needed.
Use isolated storage. Compare user-visible state, outputs, stored records,
events and errors. Preserve apparent bugs unless separately authorized.

For UI work replay critical interactions and compare baseline and final
screenshots at matching viewport, data and theme. Include supported devices,
keyboard behavior and accessibility where affected. Control nondeterminism
and inspect every unexplained difference. Test speed and resource use with
the same workloads and account for measurement noise. Document justified
internal differences such as fewer queries with identical returned data.

For a complex change, first isolate a decision or transformation small enough
to compare. Run old and proposed paths on the same representative inputs,
including cases where callers diverge. Check stored state, operation order,
errors and side effects as well as return values. A smaller extraction may
preserve an important distinction that a wholesale merger would erase.

For a replacement, test the smallest slice that could invalidate the design
before extending it. Compare old and new readers and writers across upgrade,
in-flight work and rollback. Inject failure on either side of confirmation.
Check which result becomes visible, when it becomes current, which error wins
and whether retries still recover. Moving validation past success, omitting
a capacity check or returning stale data changes the contract. Keep designs
that require a different contract as explicit alternatives for the owner.

## Exercise recovery

For changes to publication, acknowledgement, retries or recovery, exercise
the affected boundaries in an authorized disposable environment. Inject
transient and persistent failures before and after durable writes and
visible success where applicable. Drive real orchestration with external
effects disabled. Interrupt the dependency while preserving the state
transitions under test. Check what users see, what survives restart, lost
responses, repeated retries through exhaustion, superseding requests and
eventual repair. Prove no duplicate or lost effects. Cover mixed versions
and rollback for in-flight work. Reuse applicable tests. Name any untested
boundary and hold the affected step if required proof is unavailable.

## Work in reversible waves

Choose by value, dependency and risk. Batch related low-risk cleanup.
Separate consequential changes at useful rollback points. For each wave
record the gain, affected cases, proof commands and stop criteria. Capture
the exact starting state of affected paths, including uncommitted work,
so your edits can be removed independently. Match proof to the failure
mode. Removing an unused helper may need a caller search, build and focused
tests. Changing a shared writer also needs evidence for retries, concurrent
updates and stored results where applicable.

Never compress syntax, remove useful explanations, merge unrelated modules,
create generic frameworks, shift code into dependencies or generated files,
remove compatibility or safeguards without proof, update snapshots to hide
changes, weaken tests, fix unrelated bugs, redesign screens or rewrite the
app to meet a target. Count added tests separately. A net increase can be
appropriate when it removes a demonstrated maintenance burden.

After each wave replay the affected cases against the original baseline,
run relevant checks and inspect the diff. Verify the expected simplification
actually occurred. Use [Review](../../review/SKILL.md) before consequential
checkpoints. Combine questions for the same reviewer and snapshot. The
final wave review can cover the cumulative diff and challenge stopping in
one pass. Retain required project gates. Reuse valid evidence for unchanged
code and assumptions. Record each verified checkpoint and remeasure.

Recalculate remaining gaps and [budgets](measurement.md#judge-feasibility)
against the original goals. Check [performance](measurement.md#compare-performance),
resource costs and work shifted to later operations. Update the roadmap.
For the largest gap, name the next test and run it while it can still
change the decision. A verified checkpoint closes only the work it proves.

## When proof stalls

- Diagnose the first failure. Distinguish an existing failure, a broken
  test setup, an actual change in behavior and a gap in the comparison.
  Try a materially different approach when safe, such as isolating the
  shared step or adding a missing boundary case.
- Default to the initial attempt plus at most two targeted retries per
  unresolved obstacle in this run. Each retry needs a new hypothesis and a
  check that can settle it. Stop sooner when no safe alternative remains,
  evidence stops improving or a user limit is reached. Do not spend retries
  on a proven limit. Changing labels, splitting the same problem, resuming
  or passing it to another model never resets the budget. Reopen an
  exhausted obstacle only with materially new evidence or changed constraints.
- On unexplained differences, exhausted proof or no meaningful improvement,
  undo only the unverified edits from that attempt. Compare with the saved
  starting state and rerun affected checks. Protect user work and verified
  checkpoints. If restoration is ambiguous or fails, stop dependent work,
  report the exact state and hold delivery. Never reset the checkout, rewrite
  history, lower a test threshold or accept changed behavior to finish.
- Save the attempted approaches, decisive evidence, remaining uncertainty
  and what would enable another attempt. Continue unrelated verified work.
  Distinguish a rejected experiment from an unmet requested outcome. Keep
  incomplete work out of commits and never ship a partial run. Ask only for
  a real decision, missing authority or essential input. A focused follow-up
  should have a new approach or new evidence to pursue.

## Recover a blocked release

During execution, a failed or unproven binding check holds its delivery
step immediately. Preserve the failing revision, workload, logs and exact
rule. Protect verified work and follow the [restoration rules](#when-proof-stalls)
for unverified edits. Where allowed, keep a sanitized patch and base
revision in the ignored run record. Respect urgent rollback procedures
first. A stretch miss alone does not trigger this phase.

1. **Separate the two questions.** Record whether the gate passed and
   separately what caused the failure. Review existing evidence first.
   Keep the failed candidate, retained checkpoint and starting version
   distinct. An earlier failure, exhausted retries or an existing ticket
   can explain the hold but cannot establish cause.
2. **Investigate automatically.** For an unresolved cause, spend up to
   two distinct diagnostic probes per underlying blocker, within the
   existing scope, time, cost and safety limits. Each probe tests a
   different hypothesis with a predicted distinguishing signal. Start
   with the cheapest decisive evidence. If the check loses the signal you
   need on failure, [repair capture](#repair-missing-evidence) before
   spending another probe. Stop probing when the cause is established,
   no useful safe probe remains, evidence stops improving or a limit binds.
   Count probes already run. Carry the budget through checkpoints, handoffs
   and resumes. Do not split one cause into multiple symptoms for more tries.
3. **Isolate the difference.** Match code versions, data volume, starting
   state and competing work. For latency, compare elapsed and CPU time
   across phases. Use traces to separate queueing, recovery, I/O and
   execution. Where safe, change one factor in a disposable reproduction
   and check a control. A different workload is diagnostic evidence only.
   For an infrastructure lead use existing logs or isolated local tests.
   Never disrupt a shared service, alter live data or bypass access controls.
4. **Act on the cause.** Correct a demonstrated, authorized,
   behavior-preserving issue and recheck affected behavior. This can
   include a reproducible test setup fault. Preserve the original gate,
   inputs, thresholds and valid misses. Leave unrelated defects, policy
   changes and unauthorized infrastructure changes outside scope. Name
   the precise decision, resource or access required and continue
   independent work.
5. **Requalify or hold.** A probe grants no extra acceptance retries.
   Reopen proof only on material new evidence or a correction under the
   [original acceptance rules](measurement.md#reconcile-failed-checks).
   Validate any saved patch against the current base before restoring
   authorized work. Recheck the full intended candidate and its cumulative
   reviews, then make a new delivery decision. Never substitute a passing
   earlier checkpoint for the complete requested change.

[Record the recovery](reporting.md#release-recovery) separately from
acceptance attempts. Ask the existing depth reviewer whether a useful
permitted probe or repair remains. A known permission barrier can require
neither. Stop when only identical reruns remain. Preserve the hold during
any pause.

### Repair missing evidence

During authorized execution, identify the missing observation and which
decision it could change. Check existing evidence first. If a local check
discards or obscures that observation, fix the smallest relevant part now,
even after both probes. Skip this when evidence is sufficient, capture
would be unsafe or the missing event cannot be observed locally.

- Allow **one repair per underlying blocker**, shared across checks,
  checkpoints and resumes. Keep it within scope and remaining run limits.
  Prefer a disposable harness or an existing diagnostic switch. Review and
  test retained tooling changes like any other edit. No live experiments,
  sensitive payloads or changes to shared settings.
- Preserve the workload, clock, thresholds, error, exit status and cleanup.
  For example, retain sanitized phase durations on failure before teardown.
  Check success and a controlled failure locally. Verify capture survives
  the failure, cannot mask it and does not distort the measurement.
- Use a remaining probe for the improved capture. If both probes were
  spent without access to that signal, allow at most one isolated replay
  solely to collect it under matched conditions. Never loop until an
  intermittent event recurs. Record overhead and any gaps in comparability.
- Neither repair nor replay resets a budget or qualifies the candidate.
  Act on decisive evidence under the original rules. If the cause remains
  uncertain, save the diagnostic changes with the held work, restore
  unverified edits and state exactly what evidence would reopen it.

## Final comparison

Trace each finding through attempted fixes, including failed or reverted
ones, to its final disposition. Reproduce the trigger against a
[matched control](measurement.md#reconcile-failed-checks). Have independent
review cover material corrections themselves, including changed tests,
diagnostics or expected output. Check that the fix preserves the original
guarantee. Reconcile the reviewed range with the exact final diff including
merge resolutions. Reopen affected checks and review for uncovered changes
under the existing limits. Never restart the review budget to clear a finding.

Compare the complete scoped change from the original state, including tests,
new files, deleted behavior and interactions across commits. Cover the full
applicable suite, build, representative workflows, visual comparisons and
performance checks on the final result. Rerun affected and integration checks,
reusing valid results for unchanged paths. Revisit the simpler paths for
incorrect outcomes that were harder to spot originally. Replay new leads
against the original and current versions with the same inputs. Update the
[bug findings](record.md) and scorecard. Investigate every unexplained
difference, even if the new outcome looks better. Obtain an independent
cumulative review before the final checkpoint. Ask for missed regressions,
pre-existing defects and worthwhile remaining simplifications. For broad
architectural work include a structural assessment. Resolve findings,
repeat affected proof and reassess if material opportunities remain.
Retain the original baseline throughout. Never call a run complete on partial or missing material proof.
State what was verified and what remains unknown. No absolute guarantees.
