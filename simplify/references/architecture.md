# Test a structural alternative

Use only for the [material decisions](benchmarks.md#choose-where-to-focus)
that could change the plan. Scale the comparison to the risk. In assessment
give the ranked proof plan only.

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
