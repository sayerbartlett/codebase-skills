# Test a structural alternative

Enter on `--architecture` or a [material decision](benchmarks.md#choose-where-to-focus)
that could change the plan. Check prior runs for recurring constraints,
including different symptoms of the same design choice. If local gains
keep stalling there, investigate it now before more cleanup. Reuse settled
evidence after checking its assumptions. Work inside this run's limits.

Give the driver and any permitted independent investigator the same
[neutral brief](discovery.md). Have each rank designs before sharing
solutions. Challenge the requested mechanism itself. For example, would
avoiding the work dominate making each step faster? Reconcile competing
assumptions with evidence. Disclose any missing independent perspective.
Keep discovery distinct from the design challenge and final review.

## Assessment trials

Use existing evidence by default. An assessment or architecture request
alone grants no permission to prototype. When the user explicitly permits
isolated synthetic experiments, identify the uncertainty most likely to
change the recommendation. If a small disposable alternative can settle it
safely, test it now within that permission. A probe of today's behavior
establishes the problem only. Compare the proposed behavior on the same
cases before claiming it solves the problem.

Use ignored scratch, synthetic inputs and disabled external effects.
Never modify the application, its tests, shared state or real data.
Keep the trial separate from implementation and release evidence. Include
a healthy control, a known failure and incomplete evidence where relevant.
Report misses, false alarms and unknowns separately. State what the trial
cannot establish. If blocked, name the specific missing authority, unsafe
dependency or limit. If a trial would not affect the decision, explain why.

## Compare alternatives

1. Start from the result and guarantees a fresh design must deliver. Trace
   the dominant work across producers, readers and failure paths. Separate
   freshness, durability and recovery obligations from how they are met.
   What result already exists? What actually invalidates it? Who else can
   change it? Test the premise imposing the cost.
2. Compare keeping, improving locally, consolidating, eliminating and
   replacing the work or its representation, owner or sequence. Pursue
   credible alternatives on equal terms. Estimate the end-to-end ceiling
   if the work were free. Account for displaced cost on writes, reads,
   misses, retries and cleanup, workload frequency, maintenance, migration
   and rollback. State a break-even condition or concrete reason to retain
   the design. Name the counterexample most likely to reverse the decision.
3. In execution test the strongest different design for each material
   bottleneck within the [existing limits](implementation.md#when-proof-stalls).
   Use the cheapest reversible test that could rule it out. A bypass can
   bound savings but cannot prove safety. Compare representative successes
   and adverse controls against entry, including changes that look unchanged.
   Use disposable data and storage with external effects off. Simulate
   interrupted writes, migration, recovery and rollback where relevant.
   If integration fails, isolate the algorithm or replay sanitized inputs.
   Try a compatible variant before deferring. Record decisive existing proof
   or the specific obstacle if even an isolated test cannot proceed.
   A failed setup or rollout restriction alone cannot settle a design.
4. Measure the whole journey. Compare competing prototypes and new costs
   against the original budget, variation and risk. A smaller intermediate
   result proves only that saving. Never add overlapping gains. Preserve
   binding requirements. Keep a worthwhile partial gain even if a stretch
   goal stays open. Remeasure the next constraint.
5. Record what the test established and what remains unknown. Carry proven,
   authorized gains through [normal waves and compatibility checks](implementation.md#protect-the-original-first).
   Safely remove failed or inconclusive trials. Re-rank remaining designs.
   A prototype cannot qualify a release. For a material transition outside
   scope, [finish safe research and prepare the decision](modernization.md#finish-local-research).

In the run's architecture record compare keeping the design, the best local
change and the strongest structurally different alternative. Show affected
users, expected net benefit, uncertainty, failure modes, compatibility,
rollback and the decisive observation for each. Explain the choice and
the strongest objection. If new scope or evidence warrants another design
pass, [recommend it explicitly](reporting.md#recommend-architecture-mode).
Never send the user back to repeat this comparison on unchanged evidence.
