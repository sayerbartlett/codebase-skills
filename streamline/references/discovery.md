# Independent discovery

Use the initial comparison below for substantial performance goals, such as halving wait time
across workflows or redesigning a slow pipeline, for requested plan
comparisons and for explicit or automatically triggered architecture
investigations. Scale to the question. A local cleanup, incidental timing
check or routine resume needs no extra model. Reuse valid discovery on
the same problem. For comparisons outside performance, substitute the
requested measures of success. See [fresh search](#fresh-search) for later rounds.

## Define success before proposing fixes

- Name the important journeys within scope, including maintenance and
  background work where relevant. Define each clock from a concrete start
  event to the result the user cares about. Distinguish acknowledgment,
  visible result, current data and all work complete. Say what the timer
  excludes. Separate cold, warm, queued, fallback and recovery cases.
- Give investigators the same workloads, priorities and binding constraints.
  Where feasible withhold aspirational numbers, prior estimates and proposed
  fixes until each has recorded an independent [objective](benchmarks.md#set-objectives)
  per journey. Keep required context and safety rules visible. Where goals
  were already visible, record that limitation and derive the budget from
  measured costs. Never claim blindness on shared context.
- Apply the [feasibility check](measurement.md#judge-feasibility) to each
  workflow. If removing a whole stage still misses the goal, identify the
  other stages or design assumptions that must change together.
  Avoid adding overlapping durations, cumulative milestones or gains from
  mutually exclusive changes. Track CPU, bytes, reads, writes and cost
  separately. Verify the cause of a gap before attributing it to a
  specific operation.

## Run independent investigations

The driver investigates directly. For architecture outside substantial
performance work request one independent read-only design investigation
under the [reviewer guidance](../../council/references/reviewers.md)
when permitted and available. For substantial performance work invite
Gemini Neon in parallel when permitted and available. Count an overlapping
design and speed investigation once. This is a separate
planning assignment. Keep Council and Review selection unchanged. Respect
explicit model choices, restrictions and budget. Skip optional discovery
partners when unavailable and disclose the gap. If a requested
model is unavailable, report it and continue permitted work without
substitution. Leave a required comparison open until completed or waived.

Apply [access limits](../../council/references/reviewers.md#limit-access-before-dispatch)
on every host. In T3 follow the same dispatch rules with `role: "research"`
for this read-only assignment. Select and verify the live Antigravity Gemini Neon
model, excluding orchestrators. If the driver is Neon, use an independent
non-Neon perspective when allowed. Never send private data, install a
provider or grant an advisory model implementation authority.

Freeze one neutral brief with the same source revision, working changes,
constraints and sanitized evidence for each investigator. Omit proposed
fixes and previous conclusions. When prior context would bias a blind
comparison, use a fresh session of the same model when allowed. Its
ranking represents that side of the comparison. The original driver still
investigates, checks both plans and makes the decision. Freeze each
initial ranking before either side sees the other plan. If independence
was limited, say how.

### Brief to adapt for both sides

> Independently estimate what is achievable for each [workflow and endpoint]
> at [snapshot]. Use only [local source, rules and sanitized measurements].
> Preserve [guarantees], including failure timing, retries, recovery and
> rollback. Question whether each costly structure needs to exist. Compare
> improving it, eliminating work and changing the architecture. Give a
> scorecard per workflow, a feasibility judgment with confidence, and the
> best defensible result or range. Separate fixed limits from design choices
> and missing evidence. Rank proposals by end-to-end benefit,
> effort and risk. Cite code locations, evidence, the smallest test that
> could disprove each major idea and when to abandon it. Separate measured
> facts, estimates, hypotheses and unknowns. Return a plan only. No edits,
> services, external access, delegation or consulting other plans.

## Reconcile before implementation

Reveal aspirations after freezing the estimates. Credit unique findings.
Compare like endpoints, workloads, required guarantees and replacement
costs. Check apparently identical inputs for hidden differences. Challenge
shared assumptions as well as divergent ones. Give no extra weight to a
bolder forecast.

For every discrepancy that could change priority, design or stopping,
preserve both positions in [comparisons](reporting.md#engineering-evidence).

1. Identify the assumption responsible for the gap. Price it against
   measured work on the critical path. Check earlier reuse, overlapping
   stages, displaced cost and failure timing.
2. Run the smallest permitted check that could distinguish the estimates.
   In assessment use existing evidence, run any decisive, explicitly
   authorized [assessment trial](architecture.md#assessment-trials) and
   plan any execution-only trial.
   If blocked, identify the missing input and what outcome would decide it.
3. Recompute the credible range with the disputed saving removed or
   bounded. Keep supported portions. Never average forecasts or turn
   disagreement alone into an unknown. State what remains uncertain.
4. If one design fails, test the strongest materially different way to
   preserve the obligation, within authority and budget. For example,
   if delaying validation breaks recovery, test whether unchanged inputs
   can be proven once while preserving the original validation point.

Return one ranked roadmap. Only the driver implements under the original
authorization. Require the depth reviewer to challenge unresolved
discrepancies before accepting a stop.

## Fresh search

For [repeat rounds](cycles.md#repeat-within-the-request), use one fresh
read-only investigator per materially changed assessment when delegation
is permitted and available. Use the host and model rules above for
substantial speed comparisons and the existing [reviewer guidance](../../council/references/reviewers.md)
for other searches, with a research brief. No new model requirement.
Respect resource limits. Skip redundant assignments for unchanged
snapshots. If unavailable, disclose the gap, independently re-rank what
you can and preserve all required review gates.

Supply the requested outcome, current snapshot, constraints, workflow
inventory and sanitized measurements. Exclude earlier rankings, proposed
fixes, aspirational numbers where feasible, verdicts and decision logs until the initial findings are recorded.
Use fresh context where possible. Disclose inherited conclusions. Ask:

> If you owned this application for another uninterrupted session, what
> would you change next, including areas outside the latest patch? Which
> work or component could disappear? Rank material gains, identify the
> smallest decisive test and explain what prevents doing it now. Return
> evidence or a reason no worthwhile lead remains. Read only.

Check each lead against prior proof and the remaining budget. A failed
design rules out alternatives only when the same failure applies. Record
what changed in the ranking, including any rejected lead and why. This
search cannot substitute for required planning, depth or correctness review.
