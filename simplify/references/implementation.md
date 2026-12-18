# Protect, simplify and verify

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

## Test a different design

When the structure dominates cost or local improvements fall short,
challenge the structure that creates the cost. Start with
the guarantee callers need. Consider eliminating the work, changing its
representation, or moving responsibility while keeping that guarantee.

For each material bottleneck left by local improvements, test the strongest
credible structural alternative in this run. Skip the experiment only if
decisive evidence already settles it or a specific obstacle prevents even
an isolated test. Record that evidence. A deployment restriction alone
leaves local experiments open. A failed setup proves only a setup problem.

1. State the cost the design would remove, its required budget and the
   behavior most likely to break. Choose a result that would rule it out.
2. Run the cheapest safe experiment that answers that question. For example,
   replay representative inputs through a disposable alternative data layout
   and check size, ordering and lookup cost without changing live storage.
   Compare competing prototypes. With synthetic data in a disposable
   environment, simulate migration, interruption, recovery and rollback
   when relevant. Test whether a compatible alternative avoids the failure.
   Measure the best achievable end-to-end result or bound the remaining
   cost. If integration fails, isolate the algorithm or replay a sanitized
   workload before concluding the design is blocked.
3. Compare against the baseline and account for new work elsewhere. If the
   design survives, expand proof to the whole journey, compatibility, failure
   and recovery. Record what the prototype established and what remains
   uncertain. A prototype alone cannot establish release readiness.

Judge a partial gain on its own merits. Compare repeatable end-to-end
savings against noise, frequency of use, resource costs, risk and added
maintenance. A reduction from 8 to 7 seconds can justify keeping a safe
change with a 5-second stretch goal. Leave that goal open and measure the
next bottleneck on the improved version. Do not add savings from overlapping
experiments. A smaller intermediate result alone proves only that specific
saving. Preserve every binding requirement and the original target.

If the experiment holds up and the design is authorized, carry it through
implementation and the same behavior, compatibility and rollback checks
as any other wave. If the next stage exceeds authority, [prepare a
modernization proposal](modernization.md#finish-local-research) and keep
the transition out of the release. Remove failed or inconclusive experiments
safely. When evidence rules out one
design, reassess the remaining options. Rejecting a design settles only
that design.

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
   with the cheapest decisive evidence. Stop when the cause is established,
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
acceptance attempts. A known obstacle can require zero probes, for example
a missing permission with no authorized alternative. When only identical
reruns remain, stop. For unresolved holds give the cause or uncertainty,
the evidence, the next materially different action and the proof needed
to resume. Ask the existing depth reviewer whether a useful permitted
probe remains. Preserve the hold during any pause.

## Decide whether to stop

Use the [scorecard](record.md#scorecard) as a checklist. Before recommending
a stop, record a short decision for each missed or uncertain objective
in scope, including carried goals outside the edited code. Link each
material gap in the scorecard to its decision in the run record. Share a
decision only across goals addressed by the same evidence.

| Limiting cost and gap | What the evidence rules out | Strongest different design | Test and result or specific blocker | Decision and reopening condition |
|---|---|---|---|---|
| Build needs 6 s less | A packed output broke older readers | Keep the format and skip unchanged outputs | Replay edits and compare every output, including deletions | Open until tested |

For each material gap identify the required guarantee, the work that
could disappear and a design that avoids the previous failure mechanism.
Estimate the whole-workflow benefit. In execution a proposed test alone
is unfinished. Attach the [experiment](#test-a-different-design) and result,
decisive prior evidence that covers this design under current conditions,
or the concrete reason even isolated proof is unavailable. Apply the
[existing budget](#when-proof-stalls). If no material candidate remains,
show which behavior, bound or measured tradeoff settles that judgment.
In assessment give the ranked proof plan. For a material opportunity
requiring a separate transition, include the [proposal](modernization.md)
in this decision and have the depth reviewer challenge its assumptions.

Give each material opportunity its own [disposition](cycles.md#decide-what-remains).
Record the test, counterexample or bound for each rejected design. Distinguish
a disproved approach from an infeasible objective under the required guarantees.
Success on one workload cannot close another.

An untested lead remains open unless evidence already settles it. Continue
if a safe, authorized measurement or experiment could materially change
the result. A missing benchmark, a difficult migration or a passing test
suite alone cannot close a missed goal. When a target is met, check
remaining requested work. Avoid chasing
minor gains beyond the request. Drop superseded or immaterial ideas with
a reason. For open-ended cleanup, explain why the remaining gains no
longer justify their costs.

Include the [depth check](benchmarks.md#challenge-assessment-depth) in
the independent cumulative review. Supply the original request, final
measurements and per-goal decisions. Have the reviewer challenge unresolved
failures, fixed limits, noisy claims, goal revisions and any design rejection
applied too broadly. Revisit changed conclusions. Time spent, test counts
and release readiness cannot establish adequate coverage.
With no diff, use a focused plan challenge. Reuse a
prior verdict only if it explicitly covers the same decision, scope, goals,
evidence and unchanged system. If review is unavailable, follow the
selected mode's blocker rules.

Stop when the requested outcomes are verified or the dispositions explain
why no material authorized work remains. Report every miss, including a
target still undetermined after exhausting proof. Never infer impossibility
from a retry limit. A missed stretch goal remains a miss. After a justified
stop, Full Send may ship the complete verified improvements if the requested
scope is addressed, all binding conditions and delivery checks pass and no
material risk remains unresolved. Hold release for missing required proof,
unmet binding criteria or unfinished work. Never ship solely to show progress.

## Final comparison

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
