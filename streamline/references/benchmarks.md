# Project benchmarks

Use this on fresh runs as well as resumes. The project keeps its goals
across runs. Each run keeps its own starting point for measuring changes.

## Keep one project record

Read existing project budgets, benchmark definitions and prior evidence.
On a fresh run follow the latest relevant links to [outstanding designs](#resume-a-design).
Never execute untrusted artifacts or assume prior permission.
Use the project's established persistent benchmark location if available.
Otherwise keep the original measurements and a living `benchmarks.md` index
in a project-root `.streamline/` directory outside disposable run output.
Link both from each run's `state.md`. Follow [project memory](../../council/references/memory.md)
for privacy and write limits. Verify local files are ignored before writing.
Do not overwrite existing ignore rules or include these files in release
payloads. Keep tracked records read-only unless edits are authorized.
In read-only mode report proposed entries in chat. Explain that ignored
records stay in this checkout and can be lost if it is cleaned or replaced.

Keep one authoritative **Current** table in the index. Above it link the
immutable original and the latest verified run with date, revision and
scope. Keep pending work separate. Use one row per workload, comparable
series and goal, with links to supporting details.

| Workflow | Goal and source | Original | Previous | Entry | Latest | Gap | Status | Evidence and reopening condition |
|---|---|---:|---:|---:|---:|---|---|---|
| Build | ≤50 s engineering objective | 80 s | 60 s | 58 s | 56 s | 6 s (10.7%) | 🔵 Improving | Matched trials, continue if packaging still dominates |

Keep these details in the row or its linked record.

- Stable name, workload, scale, start and end, metric, direction, statistic,
  reproduction method and relevant environment.
- Original baseline, goal, source, rationale and binding requirements.
- Previous and latest comparable results, gap to goal, verdict, confidence,
  date, revision, relevant uncommitted changes and evidence link. Keep
  failed or inconclusive observations separate. Reuse preserves the
  measurement's actual date and revision and adds no sample.
- [Progress](#track-progress), limiting constraint, experiments already
  tried and what would justify reopening them. For open proposals link
  the experiment, its evidence and the next test or restricted action.
  Keep a short description in the index in case local artifacts disappear.

At verified checkpoints update affected rows in place and label the active
run and checkpoint. Keep the latest verified run link on the last completed
run until verified handoff, then advance it even for a no-change result.
Keep the same previous run for all comparisons within a run. On rollback
restore affected rows to the last valid evidence. Append dated outcomes,
goal changes and reasons to chronological **History** below the table.
Preserve older evidence, including superseded and retired series.
On existing projects reconcile stale links and scattered updates from
verified records before reuse. Keep unresolved conflicts visible.

Reopen the index and verify links, revision, values and statuses against
the final scorecard. A narrow run updates only its scope. Retain the latest
broad assessment link and dates of untouched rows. Respect concurrent
updates. Never store private inputs, credentials or release authority.

## Resume a design

Keep a short entry under each material proposal's stable name in the
existing index. Include the last verified revision and workload, result
and confidence, decisive failure, attempts spent, remaining test and its
pass condition or reopening trigger. Link the latest proposal and safe
reproduction steps. Retain this summary even if scratch files disappear.
Keep pending research distinct from the application's measured results.

Before ranking new work, check those entries against intervening changes,
including dependencies, workloads and compatibility guarantees. Reuse valid
proof. Refresh only invalidated or missing evidence. For an older proposal
marked complete, inspect its rollout plan for untried local tests. Continue
from the first unresolved assumption that could change the decision.
Record what was reused, superseded or advanced, even if the answer is to
keep the current design. Carry forward retry history and counterexamples.
Respect the current mode, scope and [retry rules](implementation.md#when-proof-stalls).

## Preserve the starting point

Before the first broad implementation, inventory the core workflows and
measure representative cases on the original code. Save a **write-once**
`baseline.md` with coverage, gaps, definitions, revision and dirty state,
date, environment, commands, sample counts, results and uncertainty. Include
enough sanitized information to interpret it if temporary logs disappear.
Use exclusive creation (for example Python's `open(path, "x")`). If the
file exists, read it. Never edit, replace or regenerate it on resume,
goal revision, rollback or a fresh run.

For a project already using Streamline, look for the earliest trustworthy
pre-change evidence per workflow before creating this record. Use “before
Streamline” only with proof that it predates the first relevant changes.
Otherwise label the earliest verified measurement and its date, or mark
the starting point unknown. Never backdate today's measurement.

For narrow first runs, new components, missing coverage or changed methods,
save a separate write-once snapshot per new series under `baselines/`.
Link these from the index. Preserve earlier snapshots when assembling the
first broad record. If a measurement is later invalidated, record the
correction and reason in the index and stop using it for comparisons.

Track four points separately in the index. Freeze the previous verified
run's result through handoff, even across checkpoints. Use this run's
start for attribution. Use the permanent original and current result for
cumulative change. For elapsed time use `100 × (original - current) / original`
for percentage reduction with a positive baseline. Never add successive
percentages or attribute intervening work to Streamline. A first observation
has no trend. Show incompatible series separately with no cross-series delta.

## What changed since the last run?

Before selecting work, compare the last verified run with the actual entry
state. Also check each measurement's own revision and conditions. A recent
run may have carried forward much older evidence. On resume separate this
run's checkpoints from outside changes and keep the original entry state.

In Git inspect the net diff from each relevant revision to HEAD, staged and
unstaged edits and relevant untracked files. Account for any differences
already present in the saved working state. Check dependencies, configuration,
fixtures, workload scale, environment and measurement method even when HEAD
matches. Use equivalent snapshots outside Git. If history is missing or
incomparable, state the gap and establish current evidence without guessing
what changed. On first use [capture the baseline](#preserve-the-starting-point).

Trace material changes through shared dependencies to affected workflows.
Check for new costs, regressions and opportunities. Revisit rejected designs
when their assumptions changed. For each affected benchmark record a decision
in the scorecard before choosing fixes.

| Evidence | Required action |
|---|---|
| Still valid | Cite the original result and explain why the changes cannot affect it. |
| Changed or uncertain | Rerun the affected measurement now under comparable conditions, including previously met goals. Record this as the run's entry result. |
| New or incompatible | Measure the new case, start a separate series where needed and [set objectives](#set-objectives). Preserve earlier results without comparing unlike workloads. |
| Retired | Confirm the workflow is gone, archive its history and check any replacement. |

Use the [comparison rules](measurement.md#compare-performance) within the
current authority. If a refresh fails, try a safe equivalent or isolate the
obstacle. A functional check alone cannot refresh a timing. When blocked,
record the specific failed attempt or permission boundary, what is missing
and what would enable measurement. Keep the current value unknown and the
older reading historical. Never bypass required proof. Continue independent
work. A feasible refresh still outstanding keeps the assessment open.

## Check coverage

On every broad run reconstruct the current inventory from entry points,
callers, tests and project documentation. Reconcile it with saved goals.
Look for omitted, new and retired workflows, including background work,
failure recovery and operational tooling. On narrow runs do this only for
the requested area and affected behavior. Preserve unrelated entries and
concurrent work.

Capture the [inventory](reporting.md#workflow-inventory) at entry, before
ranking work. Keep the original names and record additions, splits and
retirements as you learn. Reconcile again before delivery against that
snapshot, the current index and what the code actually does. A broad run
includes performance even when the strongest finding is maintainability,
and vice versa. A more valuable discovery can change the order of work.
It cannot erase an untouched workflow or turn a passing check into an
assessment of remaining potential. Reuse valid evidence without rerunning
every benchmark or making a change in every area.

Use the run scorecard as a working table. Cover every major component,
including untouched ones. For each show the representative workflow,
evidence inspected this run, goal and source, result, gap and next decision.
Label evidence measured now, inspected now, reused or missing. For reused
results check the relevant paths, workload and environment and cite the
original measurement. Keep deployment and user outcomes distinct.

Reuse a trace freely. Only alternate names for the same workload can
share an engineering objective. Give first use, steady use, full rebuilds,
distinct delivery stages and local versus hosted measurements their own
objectives. For each alias verify the same limiting work, measurement
conditions and decision under either outcome. Compare input scale,
state, environment, start and end events and work outside the shared path.
Could one pass while the other stalls, or would you optimize different
steps? If so, split them. A common worker alone cannot cover first use,
steady use and a full rebuild. Preserve separate results and give an
unmeasured workflow its own investigation when equivalence is uncertain.

For each major workflow [set an objective](#set-objectives). For a healthy
area specify the outcome and check to preserve. If evidence is thin, keep the
gap visible and obtain the smallest useful observation allowed by the mode.
Explain any remaining blocker. A list of components alone is insufficient.

## Set objectives

Keep four distinct records even when they share a measurement.

| Record | Purpose | Who can revise it |
|---|---|---|
| Original baseline | Where this comparable series began | Immutable. Start a new series for incompatible conditions. |
| Binding requirement | What must pass for a specific task or release step | Its owner. Preserve the exact test, statistic and boundary. |
| Aspiration | A desired outcome, including a historical percentage or user-pinned goal | Its owner. A miss alone cannot block delivery. |
| Engineering objective | The next ambitious outcome supported by evidence | Streamline can revise it prospectively after review. It never grants or blocks release. |

Honor explicit requirements first. Treat other user targets as aspirations.
Pinning an estimate preserves it as an owner goal. Resolve material ambiguity
before relying on a check for release. Never choose a statistic after trials.
Carry earlier automatic stretch goals forward as engineering objectives
with their original dates and values unless the user pinned them. Check
provenance before assigning ownership. Preserve unknown origins explicitly.
Confirmed regressions independently block completion even when every
target passes.

For **every major workflow in scope**, including ones with existing or met
goals, derive the engineering objective before comparing aspirations.
Reuse sound estimates on unchanged inputs. For substantial investigations
use [independent estimates](discovery.md#define-success-before-proposing-fixes).
Record the dated estimate, basis, assumptions, confidence and smallest
test that could change it. Disclose prior exposure to target numbers.

[Budget the limiting work](measurement.md#judge-feasibility). Separate the
next attainable result under current guarantees from conditional potential
under redesign. Count replacement, operating and maintenance costs. If
numbers would be arbitrary, give an observable outcome or mark the range
unknown and measure the missing input. Never manufacture a forecast.

For each material performance workflow record one of three findings.

| Finding | Evidence |
|---|---|
| Estimate | Credible range or directional bound tied to measured cost, a concrete change and its overhead. State a testable target and what would disprove the estimate. |
| Investigate | Name the missing measurement, competing explanations, experiment that separates them and decision it changes. Record the current result even while potential is unknown. |
| Practical limit | Show a bound or contradiction under required guarantees, the best alternative checked and what would have to change. A limit on one implementation only rules out that implementation. |

For maintenance and other qualitative work use an observable outcome,
such as updating a shared decision in one place. Keep separate objectives
for material performance gaps. An unrelated cleanup cannot close them.
Carry forward the unresolved question, strongest alternative and decisive
test in the project index. On the next pass act on new evidence or cite
the unchanged constraint. See [engineering evidence](reporting.md#engineering-evidence).

Rank work by impact, frequency, risk and effort. Focus experiments on
material gaps. Where an area is already healthy, name the evidence to
preserve and the check that would detect deterioration. Never invent a
quota, require an edit or carry a one-off percentage into every later run.

## Choose where to focus

At entry and after each wave or decisive finding, ask **what obligation
remains if the costliest step disappears?** Trace it from caller to outcome,
including indirect work. Which parts protect a guarantee and which exist
only because of the current design? Consider removing a whole subsystem
before polishing its parts.

Rank by impact, frequency, risk and effort, using current evidence and
returns from prior passes. One owner, fewer coordinated edits or safer
retries can win without speed or line savings. Name the priority and why.

When workloads differ, rank by expected benefit across actual use. Separate
common and rare paths, sizes and user groups. Record the frequency source,
window, eligible share and sample sizes. For each disjoint group multiply
event count by eligible share and mean time saved per eligible event.
Subtract extra work on other paths once. Use totals where available.
Keep user wait, resource cost and tail risk separate. Never sum medians,
percentiles or overlapping savings. Distinguish representative usage from
background jobs and synthetic cases. With unknown frequencies show a
break-even share or conditional ranking. Do not invent traffic or assume
permission to collect it. Rare correctness risks can outweigh volume.

- **Investigate structure now** when a material goal stays out of reach,
  local gains shrink against a significant gap, repeated attempts hit the
  same constraint, or redundant work, disproportionate coordination or an
  untested assumption suggests a larger gain. Include costs spread across
  stages. Use the [structural comparison](architecture.md) for the strongest
  unsettled alternative before minor cleanup, even on the first pass.
- **Work locally** when the best gain is local. No cleanup prerequisite.
  If mapping, characterization or consolidation must come first, name the
  uncertainty it resolves and return to the question in this run.
- **Keep the design** when evidence bounds the benefit below the cost or
  shows a guarantee would fail. State what would reopen it. Skip deeper
  work on settled or immaterial choices. Check regressions and apply the
  [stopping decision](cycles.md#decide-what-remains).

A shrinking diff cannot establish convergence. Keep independent gaps in
view. In assessment rank the experiments and apply the
[assessment trial boundaries](architecture.md#assessment-trials).

## Reassess open goals

For **each** missed, inconclusive or unmeasured goal, including automatic
goals, trace the current limiting step and quantify the remaining gap where
possible. Check the scope of prior evidence. A failed approach eliminates
only alternatives that depend on the same disproved assumption.

Look for a materially different approach from the current path and its
constraints. For example, if compact storage broke an older reader, ask
whether producing fewer unchanged records could preserve that reader.
Check independent stages too. A bound on a full job may say little about
a common incremental job. Prioritize by likely absolute impact, frequency,
attainability and risk. Revisit near misses where modest gains could matter.

For each open goal record the remaining gap, what prior attempts actually
ruled out, the strongest different approach, and the decision with evidence.
Specify what would reopen a closed investigation. In assessment give the
ranked proof plan and results of authorized trials.
In execution run material safe checks now, including [isolated experiments](architecture.md).
Reuse sound evidence and respect the [retry budget](implementation.md#when-proof-stalls).
Never repeat failed work merely to fill a quota.

## Challenge assessment depth

Give an independent reviewer the original request, workflow inventory,
recent outcomes, scorecard and decisions. Use the existing plan challenge
in assessment or cumulative review in execution. With no diff use a
focused plan challenge. Include per-goal decisions. Challenge unexplained
failures, noisy estimates, claimed limits, revised goals and overgeneralized
rejections. Time spent, test counts and release readiness cannot establish
coverage. Check the [independent estimates](discovery.md#reconcile-before-implementation)
against the final objectives. Challenge missing workflows, recycled
generic tests, unsupported limits and unexplained estimate changes.
Independently compare entry and current workflows against the report.
Challenge exclusions, especially checks standing in for major workflows,
and demand the strongest counterexample to each claim of negligible gains.
Check the substance of qualitative tradeoffs, numeric bounds and claims
of immaterial impact under research exhausted. A filled field proves none of these.
Challenge each alias with a case where the workflows could diverge.
For each proposed limit, including carried limits, independently challenge
the bound across the full workflow using [a different design](cycles.md#decide-what-remains).
Reclassify unsupported limits while preserving their historical records.
Check unrounded samples against the original rule. Distinguish a median
pass from consistent results. Reconcile user-work incidents with the
operation log, including failed commands and restoration evidence.
For each numerical follow-up trigger check the source, uncertainty and
what crossing it would change. Drop arbitrary cutoffs. Use a qualitative
trigger or collect the missing evidence instead.
Check whether a suggested follow-up was feasible during this run.
Check the frequency assumptions behind priorities and reconcile material
forecasts against measured outcomes, including losses and missing evidence.
Challenge a generic rerun or no-action recommendation when a recurring
constraint merits a [focused design decision](reporting.md#recommend-architecture-mode).
Compare the independent leads, prior proposals and roadmap against every
[deferred design](reporting.md#account-for-deferred-designs). Challenge a missing
option or a bare claim that it requires a separate run. Check the structured
report input against the evidence before endorsing completion.
Reject an architecture referral that just repeats settled work.
Require an explicit
**continue** or **stop** verdict on investigation depth, separate from
correctness and release advice. For proposals, first [derive the criteria
independently](modernization.md#audit-research-coverage), then share the
recorded dispositions. In assessment judge the proof plan and check whether
a decisive trial that the user explicitly authorized was needlessly deferred.

Ask the reviewer to check the whole requested scope against actual entry
points, including untouched workflows, reused evidence and prior exclusions.
Ask what they would pursue with another uninterrupted session and what
specifically prevents that work now. Require the strongest overlooked
alternative, expected impact and smallest decisive test, or evidence that
no such alternative remains. Return credible authorized work to the
[cycle](cycles.md#repeat-within-the-request) and recheck the verdict afterward.

Record the reviewer's verdict, scope checked, strongest case for continuing,
evidence and the launching agent's response. A verdict covering only the
patch or its immediate neighbors leaves the broad check open. Obtain the
missing review, address credible gaps and verify conditions before closing.
Reuse a verdict only if it explicitly covers the same decision, goals,
scope, evidence and unchanged system. Confirming an existing result
alone does not invalidate it. For unavailable review follow the
[reviewer rules](../../council/references/reviewers.md#selection).

## Learn from each pass

Before trials freeze the prediction, revision, workload, unit, assumptions
and uncertainty in the benchmark record. [Compare with observed results](reporting.md#check-predictions)
on the same basis, including discarded trials. Preserve misses and unknowns.
Carry the original prediction, outcome and revised assumption forward by
workflow. On the next pass check for changed conditions before reusing it.

Compare the gap with the last comparable run. Show movement in the original
units, accounting for whether higher or lower is better. If variation can
explain it, report no clear trend. Keep the run's own before-and-after
comparison separate when unrelated changes intervened.

Record the best verified result, the realistically attainable range if
supported, and any proven limit separately. Repeated flat results may
justify stopping on value or risk. Claim a limit only with a bound or
contradiction under named constraints. State what would change that judgment.

Keep the current pass accountable to its starting goals. After a hit or
miss, ask what material gains remain and pursue credible, authorized work
now, even beyond an aspiration. Challenge changed assumptions in review.
Revise only future engineering objectives on evidence of a better path or
a demonstrated constraint. Record old and new values, reason, evidence,
date and confidence. If no replacement is defensible, leave it unresolved.
Never turn a miss into a pass retroactively or revise a user or project
requirement on the agent's authority.

## Track progress

Assign one current status per goal in the index and report. Independently
[attribute this run’s contribution](reporting.md#attribute-progress) against
the verified entry state. A current pass can be maintained, newly reached
or have no comparable baseline. Review it at entry and
handoff. Record changes and their evidence. Keep the binding pass, failure
or missing proof visible regardless of progress.

| Status | When to use it |
|---|---|
| ⚪ Unverified | No trustworthy current result, including stale or inconclusive evidence for the threshold. |
| 🟢 Achieved | Current evidence meets the target under its stated conditions. Preserve the check. |
| 🟣 Practical limit | A demonstrated bound or contradiction rules out further material gains under named guarantees. Show the best verified result, gap and what would have to change. |
| 🟠 Constrained | A specific obstacle blocks further material progress after checking safe alternatives. Name the missing capability or decision. |
| 🔵 Improving | Still short, with reliable progress toward the goal on comparable measurements. |
| 🟡 Open | Other verified misses, including flat results and unresolved alternatives. |

Use the first applicable row. Flag regressions separately in red. Carry a
verified practical limit forward while its evidence and assumptions hold.
Preserve the miss and the reopening condition across unchanged runs. Recheck
constraints and limits when dependencies, workload, evidence or guarantees
change. A limit on one design, a flat trend or exhausted retries alone
cannot prove a practical limit. An unattainable target can still leave
useful improvements. Only achieved goals count as met. Status alone never
authorizes stopping or release.

## Recheck and finish

- Compare like with like. Reuse valid evidence for unchanged code, inputs
  and assumptions. Recheck affected entries when the system, scale, workload
  or environment changes. For incompatible measurements start a new series
  and retain the old one. Explain the change and re-establish a baseline.
- Preserve comparable verdicts. Reopen a met goal for a verified regression,
  changed requirement or a new material workload. Recheck suspected drift
  before acting. A faster result alone never tightens the next target.
  A miss alone never lowers it. Preserve binding criteria until their
  owner changes them.
- Carry forward rejected approaches and exhausted attempts across fresh
  runs of the same problem. Reopen those attempts only with materially new evidence,
  constraints or an independent design that addresses the prior obstacle.
  Leave an unmet stretch goal visible when further work cannot be justified.
- Say **all benchmarks met** only when every applicable in-scope benchmark
  has current supporting evidence, coverage is complete and no material
  regression remains. Otherwise distinguish misses, unknowns and unmeasured
  work. A justified stop can leave stretch goals unmet.
- If goals hold and no material requested work remains, finish after the
  applicable [stopping check](cycles.md#decide-what-remains).
  Report a successful no-change run. Skip speculative changes, empty commits
  and unnecessary releases. For assessment, use the usual planning challenge
  and report findings without implementation or release.
