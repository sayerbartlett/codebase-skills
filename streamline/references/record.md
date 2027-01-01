# Run record and reporting

Follow [project memory](../../council/references/memory.md). Link the shared
[project benchmarks](benchmarks.md) from the persistent run directory.
Start `report.json` alongside `state.md`. Keep it current during the work.
Every persisted run requires both plus generated `chat.md` and
`final-report.md`, and `modernization.md` when proposals exist. Supporting
notes cannot substitute for those files. For a small scope combine sections in one report
with a short `state.md` entry point. For an application-wide effort use
the following files as they become useful.

| File | Contents |
|---|---|
| state.md | Goal, scope, baseline and checkpoint SHAs, effort, limits, used rounds, next action, links and blockers. Log preservation operations, stash IDs, incidents and recovery evidence as they occur. |
| architecture.md | Workflows, ownership, integrations, clean-slate comparison |
| behavior-inventory.md | Case, expected result and effects, protection, status, gaps |
| baseline.md | Changes since the last run, affected workflows, refreshed entry measurements, reproduction, environment, methods, failures and link to the permanent original |
| findings.md | ID, file and line, observed cause, measurement, alternative, expected gain, uncertainty |
| bugs.md | Confirmed pre-existing defects, suspected problems and what to check next |
| roadmap.md | Ranked opportunities, round results, risks, proof, rollback and stop criteria |
| decisions.md | Chosen and rejected options, dissent, reviewer value and revisit conditions |
| verification.md | Wave, task paths, commands, results, discrepancies, evidence links and commits |
| scorecard.md | Baseline, current results and deltas using consistent definitions |
| report.json | Structured benchmark, investigation, review, proposal and delivery data |
| chat.md | Generated plain-language summary for the user |
| final-report.md | Generated detailed report with the final delivery outcome |
| modernization.md | Generated only for material proposals outside the current authority |

## Bug findings

Record each credible lead once and update it on resume. Give the trigger,
expected result and its source, actual result, user impact, file and line,
baseline evidence, and the smallest safe reproduction or next check. Use
sanitized local examples. If intent is unclear, describe the uncertainty.

- **Confirmed pre-existing** requires a supported expectation and a concrete
  counterexample on the original version. Keep it as a separate follow-up.
- **Suspected** means the contract, reproduction or origin is uncertain.
  Identify missing proof. Dismiss disproven leads with a short reason.
- **Introduced by this run** belongs in verification. Repair or undo the
  responsible change and rerun proof. Do not defer it as an existing bug.

In both assessment and final reports, rank confirmed bugs by impact and
list unresolved suspicions separately. Flag credible risks of data loss or
other serious harm promptly. Do not create external tickets without permission.
If nothing surfaced, state what was checked without claiming a bug-free app.

## Scorecard

Use a row per relevant measurement with units, original, current, absolute
and relative change, method and evidence. Use unknown or inapplicable with
reasons. Zero baseline has no percentage change. Separate targets from results.

- Production source files and nonblank lines, test files and lines, duplication,
  high-complexity functions and direct dependencies.
- Build time, shipped size, runtime, peak memory, calls, reads and writes,
  frequency-weighted usage, billing impact and user wait times.
- [Independent decisions](measurement.md#measure-meaningful-duplication),
  coordinated edits and obsolete paths removed. Show a concrete before
  and after, remaining divergence risk and justified repetition. Keep
  scanner counts and their interpretation in this supporting record.
- Automated tests, critical cases covered, visual and functional discrepancies,
  known pre-existing failures, regressions detected, resolved and outstanding.
- For each priority track the goal, its source and whether it is binding.
  Record baseline, target, final result, remaining gap, confidence and
  [feasibility](measurement.md#judge-feasibility). Include the limiting
  step's budget, matched sample counts and variation where applicable.
  Link experiments, [dispositions](cycles.md#decide-what-remains)
  and, for implementation, the independent stopping verdict. Keep untested
  alternatives visible.
  Record independent plans and their common brief. Check each material
  disagreement against the [comparison record](reporting.md#engineering-evidence).
  For timing, label the start and end events, distinguish cumulative times
  from extra waits, and separate normal use from first use after startup.
  Report percentage reductions as less time spent. Halving elapsed time
  means taking 50% less time.
  Keep unmeasured workflows visible.
- Reviewer contributions, elapsed time and measured usage if available.

## Completion checklist

The launching agent checks these items in the run record before concluding
assessment or execution and before each authorized delivery step. Use the
existing records. For each applicable item record **verified** with evidence,
**open** with the next action, or **blocked** with the reason. Explain any
exclusion. Include additional project, user and selected mode requirements.
Mark later steps pending until due. Recheck affected items after changes.

- [ ] Scope, authority, original baseline, intervening changes, current
  coverage and [choice of focus](benchmarks.md#choose-where-to-focus) established.
- [ ] [Workflow inventory](reporting.md#workflow-inventory) reconciled
  against entry and current evidence. Each exclusion is justified. Each
  optimized finding rules out material gains under stated conditions.
  Verified changes to responsibilities or data flow have separate evidence
  from experiments. No feasible material diagnostic was left for later.
- [ ] Every goal has a source, comparable evidence or explicit unknown,
  [status](benchmarks.md#track-progress), gap and decision. Complexity has
  a concrete example and maintenance consequence. Each performance
  objective has a supported estimate, decisive investigation or proven
  limit. Any unresolved opportunity is reflected in the closing decision.
- [ ] [Predictions](reporting.md#check-predictions) reconciled with results
  and workload frequency. Relevant [failure tests](implementation.md#exercise-recovery),
  matched controls and review of corrections cover the final change.
- [ ] [Rounds and opportunities](reporting.md#rounds-and-opportunities)
  reflect the latest evidence, resource use, fresh searches or limitations,
  disposition of new leads and any pause. Check [counts and secondary results](reporting.md#show-what-the-run-covered)
  against distinct decisions and comparable measurements. Every material miss links
  to an [architectural decision](cycles.md#decide-what-remains).
  Before completion no material, safe, authorized test remains. In assessment
  check the proof plan and the results of any explicitly authorized
  [assessment trials](architecture.md#assessment-trials).
- [ ] Independent [depth and stopping verdict](benchmarks.md#challenge-assessment-depth)
  covers the full request, including untouched areas, the case for
  continuing and resolution of objections.
- [ ] For execution, behavior, final comparison, regressions, review
  conditions and [failed checks](measurement.md#reconcile-failed-checks)
  reconciled with the governing requirements and exact candidate.
  [Release recovery](implementation.md#recover-a-blocked-release) accounted
  for separately from acceptance retries. Record any missing signal,
  repair and replay or the reason capture cannot help, and unresolved causes.
- [ ] Delivery authority, scope, prerequisites, payload, rollback and
  launching agent's decision verified for the step. Record actual delivery
  and post-release evidence afterward.
- [ ] Every material transition outside scope has a [proposal](modernization.md)
  with evidence, impact, risks, rollback and approval boundaries. Review
  the independent inventory against the proposed rollout steps, including
  named alternatives for compatibility failures. Reconcile every exhausted
  diagnostic and show adverse observations in chat. Save the next test or
  reopening trigger in the [project record](benchmarks.md#resume-a-design).
- [ ] Match every material deferred option in the roadmap, searches and
  reviewer findings to the [design decisions](reporting.md#account-for-deferred-designs).
  Include options that have no proposal yet. Resolve unexplained omissions.
- [ ] Index, latest verified link and scorecard agree at handoff.
  [Generate and validate](reporting.md#commands) the report and any proposals. The
  [actual chat reply](#check-the-reply) conveys the decisions and evidence.

Do open work now. Hold the affected step for missing prerequisites. Continue
independent work. A documented stretch miss can satisfy the investigation
check while the goal stays unmet. Keep this checklist in the record.

## Chat report

Use [report.py](../scripts/report.py) with the [input format and commands](reporting.md).
Return the generated `chat.md` by default. Aim for a 30-second scan,
with detail proportional to the decision. Open with two or three short
sentences covering the actual work, the problem it addressed and its
practical effect. Back that up with a few meaningful comparisons,
one takeaway per substantive round, the health scorecard, the reason for stopping,
verification and [what to do next](reporting.md#what-id-do-next). Keep technical evidence accessible in the linked
`final-report.md` and proposal. When paused, name the limit and next test.
Keep blockers, regressions, serious risks,
uncertainty affecting conclusions and required disclosures in chat even
when space is tight. Adapt relative links for the host.

## Detailed report

Use the following coverage for the linked report. Preserve the evidence
even when only a few results are featured in chat. Scale to the request.
Keep raw logs and the checklist in the linked records.

### At a glance

Summarize the practical benefit and biggest remaining limitation. If a
required check is unresolved, name the held step. Report any completed
action accurately. Reconcile the goal counts with the benchmark index.

**Since last run** — Give the prior and entry revisions, material intervening
changes and how they affected evidence or priorities in one line. Identify
a first baseline, unchanged state or missing history explicitly.

### Changes and progress

Show both this run's gains and [historical progress](benchmarks.md#preserve-the-starting-point)
in one table. Include representative long-term maintenance and user
outcomes when tracked, even when flat. Give the overall change separately
from credit this run. Merge identical prior and entry columns when labeled.
Mark missing or incompatible history. Don't credit noise, unrelated changes
or line counts alone. On a no-change run explain what held. In assessment
show current evidence and proposed work.

### Goals

Separate binding requirements, aspirations and engineering objectives even when
they share a measurement. Use [one labeled status per goal](benchmarks.md#track-progress).
For regressions or failed requirements use 🔴 as the only marker on the
affected row and give any progress status in words.

Show [gaps](measurement.md#calculate-the-remaining-gap) in units and percent
where meaningful. Include all required checks and material goals. Group
minor or unchanged goals by shared status and reason, naming the workflows
and linking exact figures. Never hide mixed outcomes, new misses or
unresolved failed trials in an aggregate. Distinguish fresh, reused (date
or revision), stale and unknown evidence. Use a short note for trial count,
spread, clock boundaries, scale, environment and limits on comparison.
Share a note only across measurements it actually covers. Leave unknown
sample counts and missing historical values explicit.
Separate diagnostic findings, with their impact on acceptance.

Explain the basis and confidence of each engineering objective and why any
were added, reopened or revised. Keep the original verdict visible.
Users can change or pin goals. Say what evidence could justify aiming lower
or higher and whether further effort would pay off.
Where supported, supplement the report with a compact comparison chart
when useful. Use like units or clearly label normalization.
Keep values, targets and verdicts readable without interaction.

### Codebase health

On broad runs cover architecture, maintainability, duplication, development
friction, operations, technical debt, performance and reliability. Give
each a current assessment and direction since the last pass. For [complexity](measurement.md#explain-complexity)
name a real task, what makes it difficult, what is necessary or avoidable,
and any missing protection or frequent edits. A raw score alone is incomplete.

### Experiments and discoveries

Rank by impact. Include useful negative results, surprises and discarded
options that changed the plan, even when nothing shipped from them.
Quantify material findings. Distinguish fresh trials, earlier evidence,
reversions and untested ideas. If no new experiment ran, explain why.
For each material gap give the strongest alternative and decisive test,
blocker or reopening condition. Group only shared decisions. In assessment
distinguish proposed tests from completed trials. For [issues](#bug-findings) state impact,
evidence, action and reason. Separate suspicions and their next check.
Group unchanged follow-ups with a shared reason. Link available tickets.
For requested model comparisons show contributions and differences together.

### Modernization

When applicable, include the generated opportunity, projected benefit and
specific decision needed. Follow the [proposal guidance](modernization.md).
Keep forecasts separate from delivered results.

### Why work stopped

Give the independent **continue** or **stop** verdict and what scope it
covered. State the strongest case for continuing, the launching agent's
decision and the evidence that would reopen the highest-value opportunity.
If coverage or work remains incomplete, say what remains and why. In
assessment explain the priority and first test.

### Verification and delivery

Group passing checks in one line where possible. Preserve failed trials
and their resolution, material review findings, exact revision, delivery
state, rollback and remaining risks. Distinguish local proof from live
verification. Include mode-specific disclosures. Close with the same
recommendation as chat, then link to the original, current benchmarks
and detailed run evidence where available.

## Check the reply

After the last delivery update, compare both outputs to the completed
checklist, scorecard and decisions. Can a reader tell what changed this
run, whether it matters, what is still uncertain, why work stopped and
what needs approval without knowing the implementation? Check that every
claim has support, every material finding and reviewer condition has a
disposition in the full report, and no summary omits an important risk.
Check that the largest structural change, strongest comparisons and any
material reviewer corrections are visible. Reconcile incident disclosures
with failed commands, partial effects and recovery evidence, including
recovered near misses. Check that every follow-up threshold has a defensible basis.
Confirm the next step fits the evidence and current authority.

Send the complete [checked reply](reporting.md#commands) unchanged. Never
substitute a release recap. For a separate draft or any difference, run
`--check-reply` on the exact intended message, including links. Checking
`chat.md` against itself cannot validate a rewrite. On failure correct
`report.json`, regenerate, check again and use the passing output. Compare
the outgoing text one last time. Only an explicit format request for this
run changes presentation. A saved preference never waives validation.
For an incompatible requested format follow the [manual comparison](reporting.md#commands)
after generating the complete report. Disclose missing evidence or checks.
