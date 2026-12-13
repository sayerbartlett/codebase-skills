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

Give a self-contained answer the user can scan in about a minute. Put the
verdict and a compact **scorecard in the reply**, even when a detailed file
exists. Link the actual saved record last when available. Adapt to the
scope and any requested format.

1. **Bottom line.** Give your judgment of the system, the most important
   reason and the practical outcome. Say what was authorized and what
   actually happened. Separate proposed, attempted, rolled back, verified
   locally and shipped work. Claim approval only when explicitly given.
2. **Scorecard.** Pick roughly three to six decision-relevant rows. Use a
   short Markdown table with clear units and a plain-language takeaway.
   For a first run use **Outcome | Original | Goal | Current | Verdict**.
   On repeat runs use **Outcome | Original | Goal | Previous | Current | Total change**.
   Show [cumulative progress](benchmarks.md#preserve-the-starting-point)
   and say whether the gap is closing, widening, met or uncertain.
   If the starting state changed between runs, add **Start** or state it
   alongside the table and isolate this run's effect.
   Mark incompatible or missing comparisons clearly.
   Lead with the result that most affects the decision. Show the change in
   terms the user cares about, such as four fewer files per policy edit.
   For assessment give recommendations alongside the applicable measures.
   Link the original baseline and living benchmark record when available.
   Keep estimates separate from verified results. Include an important
   unchanged result, tradeoff or gap when it affects confidence. Label
   automatic goals and distinguish stretch goals from release requirements. Include
   material slowdowns alongside gains. Label results met, missed, inconclusive
   or unmeasured and say why. Group similar rows only if the verdict holds for
   each. Summarize coverage, newly met or reopened goals and what stayed
   closed. Include every new or revised automatic benchmark in chat,
   grouping related items when needed. Explain the basis briefly. For a
   [revision](benchmarks.md#learn-from-each-pass) show the original verdict,
   new goal for future runs and why it changed. Distinguish best observed
   from a proven limit. Use everyday names for waits and explain timing.
   When automatic goals apply, add a short note such as “Simplify set these
   goals from the evidence. You can ask to change or pin any of them.”
   Treat a pinned goal as user-owned. Only explicit acceptance conditions
   make it a release requirement. Never invent a comparison.
   When comparing investigators, give a short side-by-side in chat by task.
   Show what each uniquely added, where they agreed or disagreed, and what
   survived checking. Distinguish promising proposals from measured gains.
3. **Codebase health.** For a broad run, cover duplication, ease of making
   changes, development and operational effort, and accumulated technical
   debt. Group related areas. Give a concrete reason for each judgment
   and name the strengths worth protecting. Use short labels like **Strong**,
   **Needs work** or **Unverified**. Combine this with the scorecard if clearer.
   Avoid arbitrary grades and claims about areas you didn't examine.
4. **Proof and limits.** Summarize what was compared, meaningful failures
   or review findings and their disposition, remaining risks, commits and
   delivery status. Include any user decision that affected the result.
5. **Stopping point.** Explain what ended the run. When work remains after
   assessment, give the first experiment and ranked plan. After implementation,
   identify real constraints, failed approaches and what evidence or authority
   could change the result. Offer a focused request only for a meaningful
   change of scope, evidence or authority. Name the saved run when useful.
   Skip routine handoffs. Finish feasible authorized work in this run.

For user and automatic goals, make four answers easy to find in that summary.

- Did we meet it on each requested workflow?
- What explains each shortfall? Separate fixed limits, design choices and unknowns.
- What did we actually try, learn and roll back before stopping?
- What result is realistically attainable, and how confident are we? Separate
  the best verified result from estimates. If no range is defensible, say
  what evidence is missing. In assessment mode distinguish proposals from trials.

Translate measurements into consequences. For example, “Changing a retry
rule now takes one edit instead of three” explains a maintenance gain.
A branch count estimates how many decisions someone must follow. If it
matters, describe “functions with many decision points” and explain the
risk in a real workflow. Keep the formula and cutoff in the record.
Distinguish total code removed from duplicate code removed, tools from
customer-facing code, and local measurements from user or billing savings.
