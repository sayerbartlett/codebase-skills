# Run record and reporting

Follow [project memory](../../council/references/memory.md). Keep one
persistent run directory. For a small scope combine sections in one report
with a short `state.md` entry point. For an application-wide effort use
the following files as they become useful.

| File | Contents |
|---|---|
| state.md | Goal, scope, baseline and checkpoint SHAs, active work, next action, links and blockers |
| architecture.md | Workflows, ownership, integrations, clean-slate comparison |
| behavior-inventory.md | Case, expected result and effects, protection, status, gaps |
| baseline.md | Reproduction, environment, inputs, methods and prior failures |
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
- For measurable goals record [feasibility](measurement.md#judge-feasibility)
  per workflow, the remaining gap, evidence, confidence and best defensible
  result. Link attempted designs and [dispositions](implementation.md#decide-whether-to-stop)
  to that outcome. Include independent plans and their common brief.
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
   For implementation use **Area | Before | After | Why it matters**.
   Lead with the most meaningful gain. Show the size of the change in
   terms the user cares about, such as four fewer files per policy edit.
   For an assessment use **Area | Current state | What I recommend**.
   Keep estimates separate from verified results. Include an important
   unchanged result, tradeoff or gap when it affects confidence. For speed
   goals, show the target beside observed results and flag missed or untested
   workflows. Use everyday names for waits and explain what the clock includes.
   Never invent a comparison.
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
5. **Stopping point.** Explain what ended the run. For assessment, give the
   first experiment and the ranked plan. After implementation, identify any
   real constraint, failed approaches and what new evidence or authority
   could change the result. Offer a focused request only for a meaningful
   change of scope, evidence or authority. Name the saved run when useful.
   Skip routine handoffs. Finish feasible authorized work in this run.

For a requested target, make four answers easy to find in that summary.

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
