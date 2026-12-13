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

## Chat report

Use the following layout in the final reply. Populate it from the run
record. Replace examples with actual evidence. On broad runs keep every
section. On narrower runs combine sections while retaining the relevant
goals, evidence and decisions. In assessment mode show findings and
proposed work. On a no-change run show what was checked and why it held.

### At a glance

Open with the main benefit and largest unresolved item. Use a strip of
three independent verdicts. A mixed outcome might look like this.

**🟢 This run · 2 cleanup goals met**   **🟡 Benchmarks · requirements passed, 1 stretch miss and 1 unknown**   **🟢 Delivery · verified**

Pair each marker with a label. For summary verdicts use 🟢 for verified success, 🟡 for a
shortfall, uncertainty or remaining work, 🔴 for a regression, failed
requirement or blocker, and ⚪ for unavailable, stale or inapplicable
evidence. Never mix delivery, test counts and stretch goals into one grade.
Use totals only for an explicit, reconciled set. Count workflows separately
from goals when one workflow has several targets.

### What changed since the last run?

Identify the prior checkpoint and this run's starting point. Summarize
[intervening changes](benchmarks.md#what-changed-since-the-last-run) and
how they changed the plan. Report new goals, reopened opportunities and
affected measurements, including uncommitted changes when relevant.

| Change before this run | Affected workflow | Evidence at entry | Decision |
|---|---|---|---|
| Shared parser replaced | Open document | 🟡 Remeasured at 1.3 s against a 1 s goal | Reopen and profile parsing |
| New export format | Export | ⚪ Fixture unavailable under current permissions | Keep prior format separate |

Give reasons for reuse and blockers for missing readings. If nothing
material changed, say what was checked. On first use identify the new
baseline and any missing coverage. Keep this section separate from credit
for improvements below.

### What changed this run

| Measure | At entry | Final | Change | Why it matters |
|---|---:|---:|---:|---|
| Places to edit one rule | 3 | 1 | 🟢 2 fewer | One edit now covers all three commands |

Quantify the main changes, in absolute and relative terms where meaningful.
Explain what was removed, shared or retained, and what users or maintainers
gain. Translate internal scores into everyday language and note their limits.
Identify untouched paths. Say explicitly when no new timings were taken.

### Progress since the first measurement

| Measure | Original | Previous run | At entry | Latest | Total change |
|---|---:|---:|---:|---:|---:|
| Build time | 80 s | 60 s | 58 s | 56 s | 🟢 24 s less (30%) |

Follow [baseline rules](benchmarks.md#preserve-the-starting-point). Separate
intervening changes from gains this run. Use the actual date or revision
of reused readings. Mark missing or incompatible comparisons. A first
observation has no historical gain.

### Workflow benchmarks

Use separate tables for binding requirements and stretch goals when both
apply, including when they share a measurement. Show the actual target,
[remaining gap](measurement.md#calculate-the-remaining-gap) in units and
percent where meaningful, and [progress](benchmarks.md#track-progress)
for each. Show failed requirements in red even if improving. An unknown
required result blocks acceptance. Flag any failed trials and their
resolution alongside the verdict.

**Requirements**

| Workflow | Requirement | Latest evidence | Verdict and margin |
|---|---:|---|---|
| Build | ≤60 s | 56 s · measured this run | 🟢 Achieved · 4 s spare |

**Stretch goals**

| Workflow | Target | Latest evidence | Change still needed | Status |
|---|---:|---|---|---|
| Build | ≤50 s | 56 s · matched trials | Reduce by 6 s (10.7%) | 🔵 Improving |
| Export | ≤2 s | Unknown · new fixture unavailable | Unknown | ⚪ Unverified |

Cover **all** major in-scope workflows, including untouched ones and every
open goal. Group comparable rows by area. Combine history and benchmark
tables only if all distinctions remain clear. Separate fresh trials, valid
reuse, stale readings and unknowns. Never put an earlier value in a fresh
column. Give the direction of progress, sample strength, uncertainty and
material slowdowns. Use consistent units, describe when each clock starts
and ends, and distinguish cumulative waits from additional time.

Label automatic goals, the basis for new targets, and which goals reopened
or stayed met. For [revisions](benchmarks.md#learn-from-each-pass), show the
original outcome and explain the future change. When applicable add
“Simplify set these goals from the evidence. You can ask to change or pin them.”

Where inline visualization is supported, add a compact comparison chart
for the most decision-relevant measures. Label values and targets directly.
Use a shared scale for like units or label each row's normalization. Keep
exact figures and status text readable in chat without interacting with a
chart. Markdown tables with labeled status dots work on text-only hosts.

### Codebase health

| Area | Assessment | Evidence and practical impact |
|---|---|---|
| Duplication | 🟢 Improved | Two commands now share validation |
| Operations | ⚪ Unverified | Recovery was outside the measured workload |

Cover architecture, duplication, maintainability, development friction,
operational complexity and technical debt on broad runs. Identify strengths
worth preserving and remaining risks. A local improvement alone cannot
establish overall health. Explain [complexity](measurement.md#explain-complexity)
through concrete cases. Distinguish necessary rules, avoidable work, gaps
in protection and frequently edited hotspots. Attribute changes before
entry separately. A count alone cannot explain maintenance risk.

### Experiments and discoveries

State what was tested this run, what failed or was reverted, and what the
results actually rule out. Separate earlier attempts and untested ideas.
When comparing investigators, show contributions, agreement, differences
and what survived checking side by side.

For each [issue](#bug-findings) explain the consequence, evidence, origin,
action and why it remains open or was fixed. Rank by impact. Link the issue
when available. A ticket alone cannot demonstrate investigation.

| Finding | What someone experiences | Evidence | Action and reason |
|---|---|---|---|
| 🟡 Existing defect | An export omits the final page | Reproduced before and after | Tracked separately. A fix changes existing behavior and needs its own authorization. |

Separate suspected issues from confirmed ones. Identify the smallest
remaining check for each suspicion. Preserve the existing bug-fix boundary.
Resolve introduced regressions before completion.

### Remaining opportunities

Rank material opportunities by expected impact, confidence, effort and risk.
Distinguish the best verified result, plausible range and proven limits.
In assessment give the first experiment and proof plan.

### Why work stopped

Summarize the [decision for each open goal](implementation.md#decide-whether-to-stop)
in chat. Name the strongest different design, the decisive test and result
or specific obstacle, and what would reopen the decision. Distinguish
fresh experiments from prior proof. Group only decisions supported by
the same evidence. Include the independent assessment of investigation
depth and the strongest argument for continuing. If an authorized material
experiment remains, run it before handing off.

### Verification and delivery

Separate fresh checks from reused proof. Give reviewer findings and their
resolution, the launching agent's decision, exact commit, delivery state,
post-release evidence and limits where applicable. Report outstanding
decisions and risks. End with links to the baseline, benchmarks and run
record when available. Keep all substantive conclusions in the reply.
