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
2. In execution, classify the **next test** by what it actually touches.
   Within the requested scope and budget, run useful [isolated experiments](architecture.md)
   now. This includes disposable schema or index variants, compatibility
   readers and migration rehearsals on synthetic data. Use authorized
   scratch space or a proven isolated sandbox with external effects off.
   Never assume a local command targets a disposable system. In assessment
   give the proof plan and results of any explicitly authorized
   [assessment trials](architecture.md#assessment-trials).
3. Separate the improvement that can ship safely now from the change that
   needs a new decision. Continue independent work. If current acceptance
   depends on that change, hold the affected delivery. Never count a
   forecast as a gain or close a binding failure with a proposal.

Before asking for approval, name the exact operation, resource or contract
that exceeds authority and why. Respect restrictions on storage, access,
cost, shared environments, providers and real data. Try an in-memory model,
synthetic replay or disposable alternative when the preferred test cannot
run. Carry forward any uncertainty about real systems. A missing tool is
a blocker. A spent budget is a pause. Neither automatically needs permission.

## Audit research coverage

At planning, list the acceptance, performance, capacity and recovery
criteria that could change the decision. Include unresolved promises in
prior proposals. Keep stable test names and cite the originating section
or review. Add criteria as new evidence emerges.

Use the existing independent depth review. First give the reviewer the
original request, constraints, prior evidence, design, risks, rollout and
rollback plans, without the proposed dispositions. Ask them to derive
their own list of failure cases and tests. Preserve this original list
in the authorized review record before filling in results. At the final
depth check compare that list directly with the generated proposal.
Reconcile the union with the driver's list, including anything described as
“before rollout” or deferred to an issue. Preserve the review reference
and disagreements. Recheck material changes with the reviewer. Do not
derive this inventory by copying the completed checks.

Record the union in [criteria](reporting.md#rounds-and-opportunities).
Each item needs its own result, blocker or evidence that further testing
cannot change the decision. Retain superseded criteria with the reason.
A broader end-to-end pass cannot silently replace a specific recovery
or boundary test. If the required review is unavailable, follow the
existing review rules and disclose the gap. Never claim independent proof.

## Finish local research

In execution, extract the unresolved assumptions from the proposed design,
acceptance tests and recovery plan. For each one that could change the
recommendation, record a [check and its evidence](reporting.md#rounds-and-opportunities).
Work through the cheapest decisive tests first. Where useful, measure
end-to-end cost on matched workloads, including retries and adverse cases.
A failed shortcut rules out that shortcut. Test a credible remedy while
it could change the decision and the [retry budget](implementation.md#when-proof-stalls) permits.

For example, if old readers reject smaller records, keep the old writer
in place and prototype a reader for both formats in isolation. Replay
old and new data, partial writes, resume, rollback and size boundaries.
Measure read overhead and overall elapsed time. If a rollback strands new
data, test a reversible fallback or show why none fits the constraints.
When a promising design breaks compatibility, identify the exact failing
operation and link it to a materially different alternative. For example,
keep a reversible index until old readers retire, reconstruct the old view
on demand, or reduce writes without changing the format. Choose the
strongest credible option. Replay the original failure first, then measure
the extra work and test relevant boundary sizes, interrupted retries and
rollback. A reader that accepts both formats alone cannot prove an old
version can resume new writes. If no safe remedy merits a trial, give
the concrete bound, counterexample or exhausted attempts for that option.
Respect the same retry budget. Confirming adoption across installed
clients can still require a separate rollout decision.

Review every deferred test against the actual permission boundary.
“Before rollout” gives a deadline, not a reason to postpone a local check.
A decisive failure can make later checks irrelevant. Cite the evidence
and explain why those checks cannot change the decision. Preserve blockers
and failed attempts. Pause for a spent run budget with useful work left.
Ask the depth reviewer to identify the strongest untried local test.
[Carry the result forward](benchmarks.md#resume-a-design).

## Make the decision actionable

Add a ranked entry to `modernization` in the [report record](reporting.md).
The detailed report and linked proposals preserve every decision.
Choose [the closing recommendation](reporting.md#what-id-do-next)
for the whole run. A proposal can remain optional even when ranked first.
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
| criteria | Independently reconciled test names and sources, including prior commitments |
| checks | Material tests, dispositions and supporting evidence. These determine [research status](reporting.md#rounds-and-opportunities). |
| continuation | Prior result reused or revised, next discriminating test or specific reopening condition and link to the record |
| boundary | First restricted action, applicable constraint and reason further isolation cannot settle it |
| approval | Specific next decision, scope, cost or access needed and what remains unauthorized |

For example, a new representation might need a reader that handles both
formats, then a reversible writer rollout, a resumable backfill and finally
a separate retirement decision after the rollback window. Check old and new
readers against both formats. If the old reader cannot read new writes,
identify the last compatible rollback target and how to restore it before
any writer change. Adapt the stages to the project.

Have the independent depth review challenge the estimate, alternative,
compatibility and recovery plan. Return credible leads to the current run.
Link the proposal to the affected goals and run state.

## Authority

A proposal is planning only. Full Send, a reviewer recommendation, an
existing ticket and a saved plan grant no additional migration or rollout
authority. Never implement, schedule or publish the proposed transition
without explicit authorization for the relevant steps. Do not interrupt
unrelated authorized work to ask about a future opportunity. If the user
later authorizes a stage, verify the current state, authority, recovery
and acceptance conditions again before acting.
