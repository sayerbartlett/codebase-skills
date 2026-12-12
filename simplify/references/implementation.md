# Protect, simplify and verify

## Protect the original first

Build a behavior inventory from the actual app, tests, docs and callers.
For each affected workflow name the inputs, preconditions, observable output,
side effects, invariant, evidence and remaining uncertainty. Cover relevant
success, boundary, failure and recovery paths. Examples include permissions,
rounding and dates, ordering, API and file formats, persistence and upgrades,
offline reconciliation, retries, concurrency and partial failures.

Run existing checks before edits. Add characterization tests against the
original implementation. Where feasible show a deliberate mismatch is
detected using a disposable fixture. Capture representative sanitized inputs
and expected outputs. Freeze time, random seeds and dependencies as needed.
Use isolated storage. Compare user-visible state, outputs, stored records,
events and errors. Preserve apparent bugs unless separately authorized.

For UI work replay critical interactions and compare baseline and final
screenshots at matching viewport, data and theme. Include supported devices,
keyboard behavior and accessibility where affected. Control nondeterminism
and inspect every unexplained difference. Test speed and resource use with
the same workloads and account for measurement noise. Document justified
internal differences such as fewer queries with identical returned data.
If protection is insufficient, improve it or defer the affected change.

## Work in reversible waves

Choose by dependency and risk. A typical order is confirmed dead code,
duplicate logic, local abstractions and UI, domain logic, state ownership,
architectural boundaries, then remaining measured operational costs.
Skip empty waves. Start each with the expected gain, affected inventory
items, proof commands, rollback point and stop criteria.

Never compress syntax, remove useful explanations, merge unrelated modules,
create generic frameworks, shift code into dependencies or generated files,
remove compatibility or safeguards without proof, update snapshots to hide
changes, weaken tests, fix unrelated bugs, redesign screens or rewrite the
app to meet a target. Count added tests separately. A net increase can be
appropriate when it removes a demonstrated maintenance burden.

After each wave replay the affected cases against the original baseline,
run relevant checks and inspect the diff. Verify the expected simplification
actually occurred. On regression, isolate and repair or undo only your
own affected change. Recheck. Defer a change if risk exceeds value. Apply
[Review](../../review/SKILL.md) to consequential waves before committing.
Use the selected delivery mode for local checkpoints. Update state and
remeasure. Reopen rejected ideas only on new evidence.

## Final comparison

Compare the complete scoped change from the original state, including tests,
new files, deleted behavior and interactions across commits. Run the full
applicable suite, build, representative workflows, visual comparisons and
performance checks again. Revisit the simpler paths for incorrect outcomes
that were harder to spot originally. Replay new leads against the original
and current versions with the same inputs. Update the [bug findings](record.md)
and scorecard. Treat unexplained behavior differences as unresolved until
investigated, even if the new outcome looks better. Obtain an independent
cumulative review before the final checkpoint. Ask for missed regressions,
pre-existing defects and worthwhile remaining simplifications. For broad architectural work
include a structural assessment. Resolve findings, repeat affected proof
and reassess if material opportunities remain. Retain the original baseline
throughout. Never call a run complete on partial or missing material proof.
State what was verified and what remains unknown. No absolute guarantees.
