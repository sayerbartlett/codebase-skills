# Measurement and investigation

Use only the investigations and metrics relevant to the requested scope.
For a cost-only question, start with event traces and billing. Skip source
counts unless they help answer it.

## Define acceptance conditions

Before testing, identify each binding check from the user or project rules.
Record its source, applicable delivery step, workload, readiness condition,
clock, threshold, statistic and any retry or exclusion rule. Use only the
conditions that apply. Separate required checks, owner aspirations,
engineering objectives and optional diagnostic or stress tests.
Record pre-existing failures alongside the
applicable check. Their origin does not change its authority.

Keep different starting conditions separate even when the command is the
same. For example, the first request while a service recovers and the first
after recovery measure different workloads. Resolve ambiguity from the
governing instructions. If it affects acceptance and remains unresolved,
hold the affected step and seek the missing decision.

## Reconcile failed checks

For a suspected material regression or a claim that a failure predates
the work, seek a matched control within this run's authority. Reuse valid
evidence in assessment. In execution run the failing check on the untouched
entry revision and candidate with equivalent data, runner, dependencies,
startup state and clocks. If upstream changes landed, also compare the
integrated candidate with that same upstream revision excluding this work.
Keep the original result. Isolate merge interactions. If a matched control
is unavailable, report attribution as unresolved. A shared failure still
counts against the applicable gate. Before updating expected results,
prove and independently review each intentional difference.

For every failure keep the original result, conditions, cause or uncertainty,
subsequent evidence and final disposition in the verification record. Check
the final revision against the original rule. A passing retry counts only
as that rule allows. Explain any invalid trial with evidence and replace
it under the required conditions. Never discard a valid miss by relabeling
it, waiting longer, changing the workload or selecting the best trial.

An unresolved required failure or missing proof blocks the step it governs,
even if the baseline also failed or reviewers approved. During execution
[diagnose the blocker](implementation.md#recover-a-blocked-release)
within its own bounded allowance. A successful probe cannot replace
evidence under the original conditions. For an optional
diagnostic, explain why it is outside the requirement and assess the risk
independently. Investigate regressions and hold for unresolved material
risk. Keep failures visible in the reply even when resolved.

## Baseline

Use real local or test workloads with reproducible inputs. Record the commit,
dirty paths, tool versions, dataset, environment, repeat count, typical and
tail results when meaningful. Use authorized read-only production evidence
only. No real writes or live jobs to manufacture samples. If an event can
only be observed later, use a safe replay or existing trace, or leave that
ranking provisional and identify the missing sample. Never invent numbers.

For source counts, run the Python 3 helper from the target repo root. Substitute the
actual skill and ignored run paths. Keep outputs outside the measured set.
Record the helper version and never overwrite the original snapshot on resume.

```sh
python3 "$skill/scripts/scorecard.py" snapshot > "$run/before.json"
python3 "$skill/scripts/scorecard.py" snapshot > "$run/after.json"
python3 "$skill/scripts/scorecard.py" compare "$run/before.json" "$run/after.json"
```

The helper counts physical nonblank lines including comments in recognized
working-tree source, with tests separate. It includes nonignored untracked
source. Inspect file classifications and skipped extensions. Use identical
options both times, e.g. `--scope app --scope lib --exclude 'lib/vendor/*'
--test 'app/checks/*' --extension .elm`. For unsupported layouts use a
verified repo tool or explicit inventory. Keep definitions stable, including
renames. Do not compare different coverage as savings. File counts alone
cannot establish dead code, duplication, readability or behavior.

## Compare performance

Before trials define the representative workload, endpoint, statistic,
practically meaningful difference and comparison plan. Match inputs,
environment, build mode, load and starting state. Alternate original and
candidate where possible. Restore the same test conditions between trials,
including each cold start. Keep warmups separate. Record paired results, count,
typical value and spread. Preserve slow trials and explain exclusions.

Compare the original observations in the target unit at full recorded
precision before rounding for display. Preserve strict versus inclusive
limits. For an even sample count take the mean of the middle two sorted
values for the ordinary median. Keep enough digits to show which side
of a boundary the result falls on. Report how many individual trials
passed alongside the statistic. A median can pass while consistency
remains unproven. An every-trial limit still fails on one miss. Never
change the statistic after seeing the samples. If no statistic was agreed,
describe the observed median and spread without claiming a durable pass.
See [numeric samples](reporting.md#numeric-samples).

Use repeated matched trials for speed claims. A single comparison is an
observation. If noise, ordering or drift could explain the result, isolate
the cause or collect more pairs within the proof budget. Report inconclusive
results honestly. Claim a target only when the evidence supports its
threshold, including any required tail behavior. Recheck on the final
revision or show why intervening edits cannot affect that measurement.
Keep simulated, component and stress results separate from everyday
end-to-end outcomes. Fewer operations alone prove only less work.

Keep the primary comparison visible when a secondary workload tells a
different story. For example, an undo operation can reverse a slowdown
in the original edit. Report both separately. A pooled median cannot
erase the adverse observation. Separate time waiting from time executing
with a controlled replay or existing timestamps when safe and useful.

Record the observed direction separately from the confidence in a change.
A slower final sample with too few pairs to distinguish noise is an
inconclusive adverse observation. Show it in the scorecard with the
workload, before and after, sample count and threshold status. Do not
bury it in narrative or infer a regression from that sample. If the
primary statistic is stable but one material case worsens, give the case
its own row. Keep unpaired startup conditions explicitly unverified.

Investigate slower cases with the same rigor as wins. Trace the difference,
isolate the responsible change and repeat the comparison. Repair or undo
introduced regressions. Hold affected work if material risk remains
unresolved. Retain a change with inconclusive timing only for a separately
verified benefit with adequate evidence of no material harm.

## Calculate the remaining gap

Use the original goal's units, direction, statistic and comparison operator.
Translate an owner’s percentage goal once using its agreed baseline. Keep
that reference fixed across runs. For example, halving 80 s means reaching 40 s.
At 50 s the remaining reduction is 10 s, or 20% of today's time.

For a miss subtract the target from the current result when lower is better,
or the current result from the target when higher is better. For a positive
current value on a ratio scale, divide the gap by that value and multiply
by 100. Label the required increase or decrease. For metrics expressed
as percentages give the absolute gap in percentage points. Omit meaningless
percentages for zero, signed or qualitative measures.
For a pass show headroom. Evaluate before rounding. Equality misses a strict
limit. Report the need to cross it even if the displayed gap rounds to zero.

Preserve observed ranges and uncertainty. Use the specified statistic or
show the range of gaps. A range crossing a target needs the agreed
acceptance rule or an explicit unknown. Never select a favorable endpoint.

## Judge feasibility

For each measurable goal, record the workload, start and finish, baseline,
target, gap, assumptions and confidence. Use realistic user actions, including
bulk operations where supported. Separate deliberate stress cases. For a
broad goal list every material workflow, including those without a baseline.
Measure missing cases when authorized, or name the specific missing access,
fixture or observation. Keep the original target even if you estimate a
different attainable range.

Estimate the best possible effect of each idea on the whole outcome. For
time, remove its cost on paper and recompute the longest dependency chain,
including parallel branches. For other goals bound how much of the measured
cost the change can affect. Test the assumptions behind any apparent floor.
First estimate from the work itself. Separate queueing, active processing
and external waits where measurable. Distinguish user-visible elapsed time
from internal timers. Use matched observations to estimate a plausible
range after replacement costs. State what depends on redesign and what
remains unknown. A best sample is neither a forecast nor a floor.

Then work backward from each target to a budget for the limiting steps.
For example, if a 10 s operation must reach 6 s and 4 s of sequential work
stays unchanged, the remaining 6 s must fit into 2 s. If another parallel
path already takes 7 s, both paths need attention. Identify which assumptions
can change. Recompute after each wave as the limiting path shifts.
Classify each target early and revisit it when evidence changes.

| Judgment | Evidence needed |
|---|---|
| Achievable | A measured result or a supported path fits the budget. Only a verified result counts as achieved. |
| Challenging | A plausible path could meet the target but substantial work or proof remains. |
| Architecture-dependent | The current design prevents success. Identify the changeable constraint and a replacement to test. |
| Infeasible under current constraints | An unavoidable bound or required guarantee rules out the target. Show the calculation or contradiction and what would have to change. |
| Undetermined | Evidence cannot distinguish the cases yet. Name the smallest check that could. |

For example, a required external acknowledgment with a guaranteed minimum
of 20 ms rules out a 1 ms end-to-end target while that contract holds.
A 20 ms delay introduced by the app invites redesign. A 20 ms sample alone
proves neither. If the target is ruled out, explain it promptly. Identify
the best useful improvement within scope. Pursue it when implementation is
authorized unless the user made the threshold a condition of doing the work.
Keep any hard acceptance gate intact.

## Investigations

**Structural.** Map import boundaries, fan-in, cycles, dependency ownership,
obsolete migrations and adapters, abandoned flags, wrappers, conflicting
patterns, excess customization, fragmentation and one-off infrastructure.
Check dynamic references, registrations, external consumers and version
support before treating anything as dead. Count direct dependencies by
manifest, separately from transitive packages.

**Operational.** Trace every material event class (save, scheduled sync, job,
retry, cold start, screen reads) through each step. Capture a representative
example of each before final ranking. Measure compute, memory, network,
calls, bytes or rows read and written, elapsed time and frequency. Ask
whether that frequency matches input freshness. Look for repeated inputs,
recomputed unchanged results, overfetching, excessive invalidation and work
performed before demand. Check the applicable billing unit, plan allowances
and marginal rates or mark them unknown. Multiply per-event work by observed
frequency. Avoid double counting shared work, parallel latency and overlapping
fixes. Rank user wait time and actual bill savings separately. A lower
resource count can save zero dollars. Never silently change schedules or
freshness guarantees.

**Code.** Measure duplicates and complex functions with available tooling,
recording thresholds. Examine redundant implementations, generated boilerplate
in handwritten code, defensive branches, state mirrored across stores,
synchronization, component variants, repeated calculations and unused
platform capabilities. Similar syntax can encode different business rules.

**Cognitive.** Trace representative changes. Count files, decisions, sources
of truth and competing conventions a maintainer must understand. Show one
specific example of how a proposed design shortens that path. Explain where
extra separation reduces risk.

**Development and operations.** Follow a routine edit through setup, build,
test and delivery, and a failure through diagnosis, retry and recovery.
Identify repeated work, fragile manual steps, conflicting instructions and
obsolete compatibility paths. Separate necessary safeguards from friction.
Use local evidence or a walkthrough where a live action would be unsafe.

## Measure meaningful duplication

Pick a representative change. Trace every independent decision it would
touch, including differently worded implementations, obsolete paths,
writers, consumers and recovery. Count independent edits before and after.
Distinguish callers of one rule from separate definitions. Show what
could disagree, the user consequence and the check proving equivalence.
Count retired paths separately. Include new coordination costs such as
flags, exceptions or coupling. Keep intentional repetition when policies,
failure order, compatibility or independent checks require it. Say why.

Keep existing scanner limits and failures binding wherever required.
Record scanner coverage, exclusions, minimum match, treatment of both
copies and overlaps, and any change of method. Inspect representative
matches and the ones driving a claimed reduction. A match can be syntax,
declarations or layout. A renamed rule can evade detection. Never infer
removable code, correctness, speed or debt from the count. Never split or
rename a match just to improve the score. If only the count changed,
report the guardrail result and leave the maintenance benefit unproven.

## Explain complexity

Translate a complexity threshold into the decisions or paths a maintainer
must reason about. Compare the prior run, entry and final counts under
the same definition. Trace representative high-impact examples and explain
their consequences in ordinary language.

- **Essential complexity** protects distinct requirements. Give an example
  that would break if the distinction disappeared.
- **Avoidable complexity** repeats a decision or adds unnecessary state.
  Show which change would become simpler.
- **High-risk complexity** has consequential failure paths with thin
  protection. Name the missing check.
- **Maintenance hotspots** combine difficult logic with frequent edits,
  coordination or incidents. Cite history when available.

These can overlap. State what was sampled and where evidence is missing.
Do not classify an entire codebase from a sample or treat every threshold
crossing as technical debt.

## Investigate the hard cases

For a broad assessment, look across active workflows as well as unused code.
Follow the most promising leads beyond counts. Check past edits or incidents
when available. Where must a maintainer remember to change two things? Can
two writers disagree? Which state, ordering rule or exception makes that hard
to fix? Show the current and proposed path for one realistic change. Count
what actually gets easier, including any new coordination the proposal adds.

For example, two writers might build the same record but handle retries
differently. Trace when each checks for an existing record and which effects
precede that check. Try sharing the common construction while keeping retry
decisions with each caller. Specify how to compare fresh writes, replay,
partial failure and ordering. Keep separate rules when their contracts differ.
Assessment stops at the proof plan. Authorized implementation tests it.
