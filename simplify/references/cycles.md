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
For example, `$simplify --deep` still only assesses. A round can contain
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

1. Assess the whole requested scope. Rank user impact, maintenance burden,
   risk and operating cost. Keep unresolved opportunities visible even
   outside the most recently edited area. Choose the highest-value safe
   investigation and state what would disprove its benefit.
2. In execution, test, implement and verify in [reversible waves](implementation.md#work-in-reversible-waves).
   In assessment, improve the evidence and proof plan without making changes.
   Update the scorecard against both the prior checkpoint and the original.
3. Reassess after meaningful changes or decisive negative evidence.
   Re-rank untouched areas, newly exposed costs and alternative designs.
   For Deep and Autonomous, seek a [fresh independent search](discovery.md#fresh-search)
   at the changed checkpoint before deciding to finish. Reconcile its leads
   with previous experiments. Record the new information and next decision.
4. Continue immediately when a material safe test or improvement remains.
   A new substantive priority starts another round. A reviewer saying “stop” cannot
   dismiss a concrete lead. Finish independent work when one path requires
   approval. Never restart the whole skill, reset the [retry budget](implementation.md#when-proof-stalls)
   or wait for another prompt between rounds.

Before deferring a lead, identify the smallest test that could still
change the decision. Filing or linking a ticket never closes an in-scope
investigation. Run safe, material diagnostics now within the budget.
For an unexplained delay, try a controlled replay separating waiting
from execution. If blocked, record what was tried, the concrete constraint
and what would reopen it. Keep unrelated bugs and any behavior-changing
fixes outside scope unless separately authorized. Respect assessment,
privacy, tracker permissions and retry limits.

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
| Optimized | A measurement, bound or tradeoff shows further gains here are negligible under stated conditions. Record what could change that judgment. |
| Improving | A concrete, worthwhile next step remains. Do it while authorized and within budget. |
| Approval needed | Safe research is complete. Name the exact decision and supply a proposal for any material transition. |
| Research exhausted | Distinct attempts failed to establish a safe gain. Record attempts, uncertainty, reversion and reopening evidence. |
| Blocked | A specific dependency or resource prevents progress even in isolation. Explain what would unblock it. |

Keep disproved designs and their counterexamples in the evidence. Only
the first two outcomes indicate success in that area. Never equate a lack
of ideas, repeated flat timings, approval limits or exhausted attempts
with a proven performance ceiling. Claim convergence only with complete
scope coverage and no remaining material opportunities or unknowns.

## One delivery decision

Use focused proof at intermediate checkpoints, including every required
project check and review at its prescribed point. Reserve the full
[cumulative comparison](implementation.md#final-comparison) and release
preparation for the end. Reuse exact valid evidence. If the final review
uncovers worthwhile work, return to the loop, recheck affected evidence
and obtain the final verdict on the updated scope. Never ship per round.

If a limit interrupts material in-scope work, mark the run **paused**.
Keep verified checkpoints, safely undo unproven edits and record the exact
next test, limit and remaining proof. Hold delivery. Reaching a limit
with no remaining material work allows the ordinary stopping check.
A separate optional migration can remain a proposal while a complete,
verified improvement ships under [existing authority](modernization.md#authority).
