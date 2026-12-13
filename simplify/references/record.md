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
| baseline.md | This run's starting state, reproduction, environment, methods, failures and link to the permanent original |
| findings.md | ID, file and line, observed cause, measurement, alternative, expected gain, uncertainty |
| bugs.md | Confirmed pre-existing defects, suspected problems and what to check next |
| roadmap.md | Ordered IDs, dependencies, risks, proof, rollback and stop criteria |
| decisions.md | Chosen and rejected options, dissent, reviewer value and revisit conditions |
| verification.md | Wave, task paths, commands, results, discrepancies, evidence links and commits |
| scorecard.md | Baseline, current results and deltas using consistent definitions |
| final-report.md | Outcome, essential complexity retained, remaining risks and stopping reason |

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

Give a self-contained report in chat even when a detailed file exists.
Lead with a short verdict, then use descriptive headings and tables so
the reader can choose how deep to go. Let the findings determine length.
Cover the following on broad runs. Combine related sections for narrow or
no-change runs. Respect user format requests. Keep material gaps visible.

### Executive summary

Say whether the requested outcomes were achieved, the most important
reason and what the user will notice. Identify what was assessed, changed
and delivered. Separate the simplification verdict from release status.

### This run's accomplishments

Compare this run's entry state with its final state. Describe each material
change, the original problem, how the change works and the verified benefit.
Quantify the biggest gain in absolute and relative terms when possible.
Say which paths stayed untouched. If this was tooling work, explain the
operator impact and whether application behavior or user waits changed.
If no changes were justified, show what was checked. For assessment,
describe discoveries and proposed changes without implying implementation.

### Historical progress

Show the [original baseline](benchmarks.md#preserve-the-starting-point)
through today. For repeat runs use
**Outcome | Original | Previous | Current | Total change**.
Identify intervening changes and separate this run's effect.
Mark missing or incompatible comparisons. Reused results give historical
context only. If no fresh timing was taken, say so directly.

### Application benchmark scorecard

Show **Component or workflow | Goal | Current | Gap and verdict | Evidence**.
Use everyday names, units and clear start and finish events. Show every
major in-scope component and each outstanding benchmark. Group rows only
when their meaning and verdict are preserved. Combine with the historical
table if clear. Distinguish fresh measurements, inspection, reused results
and unknowns. Show sample strength, material slowdowns and uncertainty.

Label goals met, missed, inconclusive or unmeasured. Explain whether each
gap is closing, widening or unclear. Separate binding criteria from stretch
goals, even when the same metric has both. Identify new, revised, reopened
and still satisfied goals. Give the basis for automatic goals. For a
[revision](benchmarks.md#learn-from-each-pass) preserve the original verdict
and explain the new value for future runs. When applicable add “Simplify
set these goals from the evidence. You can ask to change or pin them.”

### Codebase health

Assess architecture, duplication, maintainability, development friction,
operational complexity and technical debt. Give concrete evidence, practical
consequences and strengths worth protecting. For example, explain how
many places a maintainer must edit to change one rule. Keep technical
counting formulas in the record. Mark unexamined areas unknown.

### Experiments and discoveries

Explain what was tried this time, what failed, what was reverted and what
each result actually establishes. Distinguish prior experiments, estimates
and proposals. Report [bug findings](#bug-findings) separately. When comparing
investigators, show contributions, agreement, differences and what survived
checking in a side-by-side table.

### Remaining opportunities

Rank by expected benefit, confidence, effort and risk. For each meaningful
miss give its cause, best defensible outcome or missing evidence, and the
strongest remaining alternative. Separate design choices from proven limits.
For assessment give the first experiment and proof plan.

### Why execution stopped

Explain each open goal's decision, the independent judgment on assessment
depth and the strongest argument for continuing. State what evidence
settled it and what would reopen it. If an authorized material experiment
remains, continue before handing off. Avoid routine follow-up prompts.

### Verification and delivery

Separate fresh checks from reused evidence. Report meaningful failures,
review findings and resolutions, open risks, commits, the launching agent's
release decision when applicable, actual delivery and post-release checks.
Name any decision still required and why. Link the original baseline,
living benchmarks and run record when available.
