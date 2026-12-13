# Run record and reporting

Follow [project memory](../../council/references/memory.md). Link the shared
[project benchmarks](benchmarks.md) from the persistent run directory.
For a small scope combine sections in one report
with a short `state.md` entry point. For an application-wide effort use
the following files as they become useful.

| File | Contents |
|---|---|
| state.md | Goal, scope, baseline and checkpoint SHAs, active work, next action, links and blockers |
| architecture.md | Workflows, ownership, integrations, clean-slate comparison |
| behavior-inventory.md | Case, expected result and effects, protection, status, gaps |
| baseline.md | Changes since the last run, affected workflows, refreshed entry measurements, reproduction, environment, methods, failures and link to the permanent original |
| findings.md | ID, file and line, observed cause, measurement, alternative, expected gain, uncertainty |
| bugs.md | Confirmed pre-existing defects, suspected problems and what to check next |
| roadmap.md | Ordered IDs, dependencies, risks, proof, rollback and stop criteria |
| decisions.md | Chosen and rejected options, dissent, reviewer value and revisit conditions |
| verification.md | Wave, task paths, commands, results, discrepancies, evidence links and commits |
| scorecard.md | Baseline, current results and deltas using consistent definitions |
| final-report.md | Same visual report as the reply, updated with the final delivery outcome |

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
- Files touched for a representative change, duplicated authorities removed
  and conventions consolidated. Include concrete before and after examples.
- Automated tests, critical cases covered, visual and functional discrepancies,
  known pre-existing failures, regressions detected, resolved and outstanding.
- For each priority track the goal, its source and whether it is binding.
  Record baseline, target, final result, remaining gap, confidence and
  [feasibility](measurement.md#judge-feasibility). Include the limiting
  step's budget, matched sample counts and variation where applicable.
  Link experiments, [dispositions](implementation.md#decide-whether-to-stop)
  and, for implementation, the independent stopping verdict. Keep untested
  alternatives visible.
  Record independent plans and their common brief.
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
- [ ] Every goal has a source, comparable evidence or explicit unknown,
  [status](benchmarks.md#track-progress), gap and decision. Complexity has
  a concrete example and maintenance consequence.
- [ ] Every material miss links to an [architectural decision](implementation.md#decide-whether-to-stop).
  No material, safe, authorized test remains within budget. In assessment
  check the proof plan instead.
- [ ] Independent [depth and stopping verdict](benchmarks.md#challenge-assessment-depth)
  recorded, including the case for continuing and resolution of objections.
- [ ] For execution, behavior, final comparison, regressions, review
  conditions and [failed checks](measurement.md#reconcile-failed-checks)
  reconciled with the governing requirements and exact candidate.
- [ ] Delivery authority, scope, prerequisites, payload, rollback and
  launching agent's decision verified for the step. Record actual delivery
  and post-release evidence afterward.
- [ ] Index, latest verified link, scorecard and reply agree at handoff.

Do open work now. Hold the affected step for missing prerequisites. Continue
independent work. A documented stretch miss can satisfy the investigation
check while the goal stays unmet. Keep this checklist in the record.

## Chat report

Write a compact decision summary in chat and mirror it in the saved report.
Aim for a one-minute scan. Use short labels, a few compact tables and
brief explanations. Give each fact one home. Leave full matrices, trial
logs and the checklist in the linked records. Keep blockers, failures,
regressions, uncertainties and decisions visible. Expand when requested or
needed for material risks. Adapt the examples below to the evidence.

### At a glance

**🟢 This run · shared validation** · **🟡 Goals · 1 stretch miss** · **🟢 Delivery · verified**

Lead with the practical benefit and biggest remaining limitation. If a
required check is unresolved, lead with 🔴 and the held step. Report any
already completed action accurately. Separate required outcomes from
stretch progress. Use counts only for reconciled sets of goals.

**Since last run** — Give the prior and entry revisions, material intervening
changes and how they affected evidence or priorities in one line. Identify
a first baseline, unchanged state or missing history explicitly.

### Changes and progress

| Measure | Original | Prior | Entry → final | Impact |
|---|---:|---:|---|---|
| Build | 80 s | 60 s | 58 → 56 s | 2 s less this run, 30% less overall |
| Places to edit one rule | — | 3 | 3 → 1 | One edit covers all commands |

Use representative comparisons. Keep [historical progress](benchmarks.md#preserve-the-starting-point)
distinct from this run. Merge identical prior and entry columns when
labeled. Mark incompatible series. Don't credit noise, unrelated changes
or line counts alone. On a no-change run explain what held. In assessment
show current evidence and proposed work.

### Goals

Keep binding requirements and stretch goals in separate blocks even when
they share a measurement. Use [one labeled status per goal](benchmarks.md#track-progress).
For regressions or failed requirements use 🔴 as the only marker on the
affected row and give any progress status in words.

**Required**

| Check | Result / limit | Verdict |
|---|---|---|
| Build | 56 s / ≤60 s | 🟢 Achieved · 4 s spare |

**Stretch**

| Workflow | Result / goal | Change needed | Status |
|---|---|---|---|
| Build | 56 s / ≤50 s | −6 s (10.7%) | 🔵 Improving |
| Export | Unknown / ≤2 s | Missing fixture | ⚪ Unverified |

Show [gaps](measurement.md#calculate-the-remaining-gap) in units and percent
where meaningful. Include all required checks and material goals. Group
minor or unchanged goals by shared status and reason, naming the workflows
and linking exact figures. Never hide mixed outcomes, new misses or
unresolved failed trials in an aggregate. Distinguish fresh, reused (date
or revision), stale and unknown evidence. Use a short note for trial count,
spread, clock boundaries, scale, environment and limits on comparison.
Separate diagnostic findings, with their impact on acceptance.

Identify automatic targets and why any were added, reopened or revised.
Keep the original verdict visible. Users can change or pin automatic goals.
Where supported use a compact labeled chart for a useful comparison in
place of redundant rows. Use like units or clearly label normalization.
Keep values, targets and verdicts readable without interaction.

### Health and decisions

| Area | Finding | Decision or reason |
|---|---|---|
| Maintenance | 🟢 One validation rule | Removed two copies |
| Recovery | 🟡 Retry can repeat a write | Keep the safeguard, verify interrupted retries |

On broad runs cover architecture, duplication, maintainability, development
friction, operations and debt. Combine related findings. For [complexity](measurement.md#explain-complexity)
name a real task, what makes it difficult, what is necessary or avoidable,
and any missing protection or frequent edits. A raw score alone is incomplete.

Rank remaining opportunities. For each material gap give the strongest
alternative and decisive test, blocker or reopening condition. Distinguish
new trials, reversions, prior evidence and untested ideas. In assessment
give the first experiment. For [issues](#bug-findings) state impact,
evidence, action and reason. Separate suspicions and their next check.
Group unchanged follow-ups with a shared reason. Link available tickets.
For requested model comparisons show contributions and differences together.

### Decision and delivery

Close with the independent depth verdict, strongest argument to continue
and the launching agent's decision. Summarize verification, failed trials
and their resolution, review findings, exact revision, delivery state,
rollback and remaining risks as applicable. Distinguish local proof from
live verification. Include mode-specific disclosures. End with links to the
original, current benchmarks and detailed run evidence where available.
