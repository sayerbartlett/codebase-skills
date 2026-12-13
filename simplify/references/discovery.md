# Independent discovery

Use this for substantial performance goals, such as halving wait time
across workflows or redesigning a slow pipeline, and for requested plan
comparisons. Scale to the question. A local cleanup, incidental timing
check or routine resume needs no extra model. Reuse valid discovery on
the same problem. For comparisons outside performance, substitute the
requested measures of success.

## Define success before proposing fixes

- Name the important journeys within scope, including maintenance and
  background work where relevant. Define each clock from a concrete start
  event to the result the user cares about. Distinguish acknowledgment,
  visible result, current data and all work complete. Say what the timer
  excludes. Separate cold, warm, queued, fallback and recovery cases.
- Translate the requested goal into a budget per journey. Halving elapsed
  time means 4 seconds becomes 2 seconds on that journey. A fast average
  cannot offset a miss elsewhere. Use targets as aspirations unless the
  user makes them acceptance criteria. Keep existing gates intact.
- Apply the [feasibility check](measurement.md#judge-feasibility) to each
  workflow. If removing a whole stage still misses the goal, identify the
  other stages or design assumptions that must change together.
  Avoid adding overlapping durations, cumulative milestones or gains from
  mutually exclusive changes. Track CPU, bytes, reads, writes and cost
  separately. Verify the cause of a gap before attributing it to a
  specific operation.

## Run independent investigations

The driver investigates directly. For substantial performance work invite
Gemini Neon in parallel when permitted and available. This is a separate
planning assignment. Keep Council and Review selection unchanged. Respect
explicit model choices, restrictions and budget. Skip optional discovery
partners when unavailable and disclose the gap. If a requested
model is unavailable, report it and continue permitted work without
substitution. Leave a required comparison open until completed or waived.

Use the host's supported dispatch and privacy rules. In T3 reuse the
[dispatch guidance](../../council/references/reviewers.md#dispatch) for
transport only. Override its review role with `role: "research"` for this
read-only assignment. Select and verify the live Antigravity Gemini Neon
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

> Independently plan how to achieve [goal] for each [workflow and endpoint]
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

Compare by workflow, credit unique findings and check shared assumptions
too. Trace each material claim to callers, limits and measurements. Look
for existing reuse, different inputs that only look identical, costs moved
to another stage and unsupported changes in failure order. Record which
ideas survive, need an experiment or fail, with the deciding evidence.
A bolder estimate earns no extra weight. If evidence is missing, rank the
smallest discriminating measurement first. Return one roadmap to the
driver's normal planning and review process. Only the driver implements
under the original authorization.
