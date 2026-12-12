# Measurement and investigation

Use only the investigations and metrics relevant to the requested scope.
For a cost-only question, start with event traces and billing. Skip source
counts unless they help answer it.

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

## Four investigations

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

## Challenge the design

Sketch the simplest clean-slate design for the same requirements. Compare
it to the actual system. Use differences to identify incremental changes.
Prefer retaining a complex boundary when the simpler alternative loses a
guarantee. Require measured justification for a redesign. Rank by demonstrated
impact, reach, confidence, effort and regression risk. Include a do-nothing
option, testable rejection criteria and remaining essential complexity.
