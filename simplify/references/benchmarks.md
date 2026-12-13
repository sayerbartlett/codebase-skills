# Project benchmarks

Use this on fresh runs as well as resumes. The project keeps its goals
across runs. Each run keeps its own starting point for measuring changes.

## Keep one project record

Read existing project budgets, benchmark definitions and prior evidence.
Use the project's established persistent benchmark location if available.
Otherwise keep the original measurements and a living `benchmarks.md` index
in a project-root `.simplify/` directory outside disposable run output.
Link both from each run's `state.md`. Follow [project memory](../../council/references/memory.md)
for privacy and write limits. Verify local files are ignored before writing.
Do not overwrite existing ignore rules or include these files in release
payloads. Keep tracked records read-only unless edits are authorized.
In read-only mode report proposed entries in chat. Explain that ignored
records stay in this checkout and can be lost if it is cleaned or replaced.

On broad runs map every major component to its representative workflows,
including background and operational work. Share one end-to-end benchmark
where several components contribute to the same wait. For a narrow request
only update relevant entries. Leave other goals and concurrent edits intact.
Record gaps explicitly so unmeasured work cannot disappear from coverage.

Use a short table and link details to run records. Each entry should cover
the following information.

- Stable name, workload, scale, start and end, metric, direction, statistic,
  reproduction method and relevant environment.
- Original baseline, goal, source, rationale and binding requirements.
- Previous and latest comparable results, gap to goal, verdict, confidence,
  date, revision and evidence link. Keep failed or inconclusive observations
  separate. Reused evidence is a recheck, never another sample.
- Remaining constraint, experiments already tried and what would justify
  reopening them. Append a short dated history of material changes.

Update at verified checkpoints and final handoff. Keep proposals distinct
from measured results. Preserve prior values when a goal changes. Never
store raw private inputs, credentials or inferred release authority.

## Preserve the starting point

Before the first broad implementation, inventory the core workflows and
measure representative cases on the original code. Save a **write-once**
`baseline.md` with coverage, gaps, definitions, revision and dirty state,
date, environment, commands, sample counts, results and uncertainty. Include
enough sanitized information to interpret it if temporary logs disappear.
Use exclusive creation (for example Python's `open(path, "x")`). If the
file exists, read it. Never edit, replace or regenerate it on resume,
goal revision, rollback or a fresh run.

For a project already using Simplify, look for the earliest trustworthy
pre-change evidence per workflow before creating this record. Use “before
Simplify” only with proof that it predates the first relevant changes.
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
percentages or attribute intervening work to Simplify. A first observation
has no trend. Show incompatible series separately with no cross-series delta.

## Set objectives

Preserve user targets and project requirements. A goal the user sets or
pins stays user-owned until they change it. A release condition is
binding. Treat other targets as stretch goals unless explicitly required.
Resolve a material ambiguity about workload or acceptance criteria before
relying on it for release. Never select a favorable statistic after trials.

For each major component in scope without an applicable goal, identify what is
likely achievable from measured costs, comparable paths and avoidable
work. Consider user wait, resource efficiency and maintenance burden where
relevant. Set an ambitious outcome before choosing fixes. Show the estimate
and assumptions. For timing, [budget the limiting steps](measurement.md#judge-feasibility)
and account for replacement costs. Guard against shifting costs elsewhere.
If evidence is thin, measure first or identify the missing observation.
Use a concrete change scenario when a number would be arbitrary. For
example, three copies of the same rule could require one independent edit.

Rank work by impact, frequency, risk and effort. Focus experiments on
material gaps. Where an area is already healthy, name the evidence to
preserve and the check that would detect deterioration. Never invent a
quota, require an edit or carry a one-off percentage into every later run.

## Learn from each pass

Compare the gap with the last comparable run. Show movement in the original
units, accounting for whether higher or lower is better. If variation can
explain it, report no clear trend. Keep the run's own before-and-after
comparison separate when unrelated changes intervened.

Record the best verified result, the realistically attainable range if
supported, and any proven limit separately. Repeated flat results may
justify stopping on value or risk. Claim a limit only with a bound or
contradiction under named constraints. State what would change that judgment.

Keep the current pass accountable to its starting goals. If new evidence
invalidates an automatic goal's assumptions, challenge the conclusion in
review. For future runs, revise only that automatic goal when a better
target is supported. Record old and new values, reason, evidence, date
and confidence. If no replacement is defensible, leave it unresolved.
Never turn a miss into a pass retroactively or revise a user or project
requirement on the agent's authority.

## Recheck and finish

- Compare like with like. Reuse valid evidence for unchanged code, inputs
  and assumptions. Recheck affected entries when the system, scale, workload
  or environment changes. For incompatible measurements start a new series
  and retain the old one. Explain the change and re-establish a baseline.
- Keep comparable goals stable. Reopen a met goal for a verified regression,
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
  applicable [stopping check](implementation.md#decide-whether-to-stop).
  Report a successful no-change run. Skip speculative changes, empty commits
  and unnecessary releases. For assessment, use the usual planning challenge
  and report findings without implementation or release.
