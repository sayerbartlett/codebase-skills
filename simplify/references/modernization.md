# Modernization proposals

When the strongest remaining improvement needs a staged rollout, persistent
data migration, incompatible contract, new external authority or a change
in guarantees outside this request, automatically prepare a decision for
the owner. Cover each material opportunity, grouping only those with the
same rollout and risks. Keep ordinary, authorized refactors in the current
run. An unfamiliar design or a missed stretch goal alone is insufficient.

## Establish the boundary

1. Identify the costly work, the guarantee it protects and who relies on
   it. Cite the current measurement and the strongest compatible approach
   tried. Explain exactly which assumption failed.
2. In execution, finish safe [isolated experiments](implementation.md#test-a-different-design)
   now within the proof budget. No live migrations, provider calls or
   rollout rehearsals on real data. If existing software cannot read the
   new format, test a disposable version that reads both when safe and
   material. Distinguish this local test from shipping it. In assessment
   give the proof plan.
3. Separate the improvement that can ship safely now from the change that
   needs a new decision. Continue independent work. If current acceptance
   depends on that change, hold the affected delivery. Never count a
   forecast as a gain or close a binding failure with a proposal.

## Make the decision actionable

Add a ranked entry to `modernization` in the [report record](reporting.md).
The generator highlights the top recommendation in chat and preserves
every decision in the detailed report and linked proposals.
Use one clear field per item.

| Field | Include |
|---|---|
| opportunity | Workflow and the specific change under consideration |
| recommendation | Plain-language problem, likely benefit or uncertainty, main risk and your recommendation |
| evidence | Current cost, target, affected users, evidence reference and why compatible options fall short |
| design | Preferred design, alternative including staying put, and the tradeoff |
| benefit | End-to-end estimate or bound, basis, confidence and shifted costs. If unknown, say why and how to measure it |
| risk | Correctness and operational risks, dependencies, effort, ongoing burden and mitigations |
| phases | Ordered stages, compatibility across mixed versions, prerequisites and hold points |
| proof | Cheapest falsifying test, results or blocker, pass criteria and monitoring before advancing |
| rollback | Failure triggers, how to revert each stage, recovery prerequisites and any irreversible point |
| approval | Specific next decision, scope, cost or access needed and what remains unauthorized |

For example, a new representation might need a reader that handles both
formats, then a reversible writer rollout, a resumable backfill and finally
a separate retirement decision after the rollback window. Check old and new
readers against both formats. If the old reader cannot read new writes,
identify the last compatible rollback target and how to restore it before
any writer change. Adapt the stages to the project.

Have the independent depth review challenge the estimate, alternative,
compatibility and recovery plan. Link the proposal to the affected goals,
run state and reopening condition. On later passes recheck the evidence
and carry forward or revise existing proposals without duplicating them.

## Authority

A proposal is planning only. Full Send, a reviewer recommendation, an
existing ticket and a saved plan grant no additional migration or rollout
authority. Never implement, schedule or publish the proposed transition
without explicit authorization for the relevant steps. Do not interrupt
unrelated authorized work to ask about a future opportunity. If the user
later authorizes a stage, verify the current state, authority, recovery
and acceptance conditions again before acting.
