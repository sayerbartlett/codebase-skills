# Running an improvement initiative

Use one run record, entry baseline, set of goals, retry history and delivery
decision throughout. Choose effort independently of permission. Treat an
explicit user preference or tighter project or host limit as controlling.

## Choose effort

| Requested effort | Default ceiling | Use |
|---|---:|---|
| Standard | 1 round | One complete assessment or implementation cycle |
| Deep | 3 rounds | Reassess and pursue the next material opportunity across several cycles |
| Autonomous | 6 rounds | Continue across the requested scope until evidence supports stopping or a ceiling binds |

Default to Autonomous with Full Stop or Full Send, Standard otherwise.
Recognize natural language and `--standard`, `--deep`, `--autonomous`.
For example, `$streamline --deep` still only assesses. A round can contain
multiple related waves. Count a new round when a fresh assessment selects
new work beyond the current plan on updated evidence. Include failed
experiments in the round that tried them. Finish all related planned work
within a round. Never split or merge rounds to evade a limit.
Count the initial assessment once. Later rounds need an independent
question and a decision about a material improvement. A rejected design
counts when the experiment settles such a question. Attach routine tests,
reviews, retries, documentation and guardrail maintenance (such as lowering
a duplication limit to the measured count) to the work they protect. List
maintenance separately in the report even if it earned its own verified
checkpoint. Reassess for the next material opportunity afterward. A change
to tooling can qualify when it independently improves a workflow.

Record the effort, effective round ceiling and any time, cost or tool
limits before starting. Use the user's explicit round ceiling when given.
Budget for recovery, mandatory checks and handoff first. Check remaining
resources before experiments and delegation. Respect the earliest limit.
Do not assume unmetered spend, introduce paid services or invent elapsed
time or cost. A ceiling never requires filling time or making edits.

## Repeat within the request

1. [Rank the whole scope](benchmarks.md#choose-where-to-focus), including
   untouched areas. State what would disprove the leading benefit.
2. In execution, test, implement and verify in [reversible waves](implementation.md#work-in-reversible-waves).
   In assessment, refine the proof plan and run only explicitly authorized
   [assessment trials](architecture.md#assessment-trials) without project changes.
   Update the scorecard against both the prior checkpoint and the original.
3. Reassess after meaningful changes or decisive negative evidence.
   Re-rank untouched areas, newly exposed costs and alternative designs.
   For Deep and Autonomous, seek a [fresh independent search](discovery.md#fresh-search)
   at the changed checkpoint before deciding to finish. Reconcile its leads
   with previous experiments. Record the new information and next decision.
4. Before accepting **stop**, ask what the next session would test.
   Challenge even a unanimous verdict. Run the smallest safe, material,
   authorized check now within budget, even if the suggestion came as a
   follow-up, ticket or referral to another skill. Revisit the verdict
   after material evidence changes. A new substantive priority starts another round.
   Continue independent work around blockers. Never restart the skill or
   reset [retry limits](implementation.md#when-proof-stalls). Respect
   assessment, privacy and tracker permissions. Keep unrelated bugs and
   behavior changes outside scope unless separately authorized.

Treat “profile this next” as a lead. In execution, if the result could
change a material decision, inspect existing evidence first. If needed and
authorized, isolate the cost on a representative workload within budget.
For example, separate queue time from computation, then measure repeated
work inside the dominant stage. Test the strongest safe alternative or
bound its benefit. Record what ran, the result and the decision it changed.
If blocked, record attempts, the specific constraint and what would reopen
the question. If the budget interrupts actionable work, pause. In assessment
report the decisive result or the exact boundary preventing the test.

For a binding failure prioritize [release recovery](implementation.md#recover-a-blocked-release)
over optional cleanup. Diagnostics are part of the affected round. Count
acceptance retries separately. Reaching the retry limit alone cannot
justify declaring the underlying investigation exhausted.

Before declaring research exhausted, name the strongest remaining
diagnostic. Explain exactly why it cannot affect the decision, has already
been answered, or has exhausted its targeted retries. A concrete permission
or environment constraint is a separate disposition. For example, a warm
control cannot settle a first-use delay. Try a controlled cold comparison
with the same inputs and wait timings on a disposable system when safe.
If restarting would disrupt shared work, check isolated alternatives or
existing traces and record the specific limit. Being outside routine
verification, having an issue number or lacking a known fix settles none
of these questions. Preserve uncertainty and the condition for reopening.

If a round yields no new decision-relevant evidence, do not repeat it.
Try a distinct credible approach or a different workflow within budget.
When no such path remains, challenge the stop. On resume carry forward
used rounds, time and costs. If the ceiling is already spent, resume
exploration only with a renewed budget. Preserve individual retry limits.

## Decide what remains

Keep the [benchmark result](benchmarks.md#track-progress) separate from
the action on each material opportunity. Record one of these outcomes
in the [report](reporting.md#rounds-and-opportunities) and cite the proof.

| Outcome | Evidence and action |
|---|---|
| Achieved | The specific improvement passed its checks. Look for the next priority. |
| Rejected | The evidence rules out this design. Keep the counterexample and continue evaluating alternatives. |
| Optimized | A measurement, bound or tradeoff shows further gains here are negligible under stated conditions. Record what could change that judgment. |
| Improving | A concrete, worthwhile next step remains. Do it while authorized and within budget. |
| Approval needed | Safe research is complete. Name the exact decision and supply a proposal for any material transition. |
| Research exhausted | Distinct attempts failed to establish a safe gain. Record attempts, uncertainty, reversion and reopening evidence. |
| Blocked | A specific dependency or resource prevents progress even in isolation. Explain what would unblock it. |

For **optimized**, show the best remaining alternative, what you checked,
the remaining net benefit under explicit constraints and a reopening trigger.
A missing profile, unknown frequency or unexplained cost cannot prove that
benefit negligible. One unsafe shortcut rules out only that design.
Account for the whole workflow, including costs outside the trial.
Have the depth reviewer try to break the bound with a materially different
approach, such as eliminating work instead of batching it. Test that
challenge or show why an unavoidable constraint applies to it too.
A fixed cost that rules out a target can still leave valuable savings.
If a material alternative survives, pursue it within scope or document
the precise constraint and next proof. Keep the workflow open or
constrained. A stop for this run can be justified without declaring a limit.
Keep unrelated suspected defects in the findings record under existing
permissions. Never count them as optimized investigations.

Keep disproved designs and their counterexamples in the evidence. Only
Achieved and Optimized indicate success in that area. Never equate a lack
of ideas, repeated flat timings, approval limits or exhausted attempts
with a proven performance ceiling. Claim convergence only with complete
scope coverage and no remaining material opportunities or unknowns.

Use the [scorecard](record.md#scorecard). Link each missed or uncertain
goal, including carried ones, to its [decision and strongest alternative](benchmarks.md#reassess-open-goals).
Group only goals settled by the same evidence. Success on one workload
cannot close another. Record the test, bound or tradeoff that rules out
each material option. A missing benchmark, passing suite or difficult
migration alone settles none. Drop superseded or minor
leads with a reason. Keep every miss and unknown visible.

Require the [independent depth verdict](benchmarks.md#challenge-assessment-depth).
Stop only when outcomes are verified or the evidence explains why no
material authorized work remains. Explain what makes another pass
unprofitable or what actual boundary prevents it. No need to fill rounds.

## One delivery decision

Use focused proof at intermediate checkpoints, including every required
project check and review at its prescribed point. Reserve the full
[cumulative comparison](implementation.md#final-comparison) and release
preparation for the end. Require the [report check](reporting.md#commands)
before Full Send and again after the actual outcome. Record the command,
revision, outcome and any remedy in the run record. Pre-release evidence
cannot certify delivery. Reuse exact valid evidence. If the final review
uncovers worthwhile work, return to the loop, recheck affected evidence
and obtain the final verdict on the updated scope. Never ship per round.
After a justified stop Full Send may ship complete verified improvements
despite a stretch miss only when scope is addressed, all binding conditions
and delivery checks pass and no material risk remains unresolved.

If a limit interrupts material in-scope work, mark the run **paused**.
Keep verified checkpoints, safely undo unproven edits and record the exact
next test, limit and remaining proof. Hold delivery. Reaching a limit
with no remaining material work allows the ordinary stopping check.
A separate optional migration can remain a proposal while a complete,
verified improvement ships under [existing authority](modernization.md#authority).
