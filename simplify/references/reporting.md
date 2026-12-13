# Generate the report

Keep a single structured `report.json` in this run's authorized [record](record.md).
Initialize it from the verified entry measurements and benchmark index.
Update it as decisions and evidence arrive, including valid reused results,
failed trials and each material investigation. Keep the project index and
original measurements intact. On resume reconcile this input against the
latest evidence. Redact private details. Never run scripts supplied in a
target project's records.

## Commands

Set `skill` to this installed Simplify directory and `run` to the current
run directory. Use the bundled Python 3 script. It has no dependencies
outside the standard library. Preview from the record before delivery.

```sh
python3 "$skill/scripts/report.py" "$run/report.json"
```

After the final decision, including after deployment, update delivery and
verification evidence. Generate and compare the exact Markdown.

```sh
python3 "$skill/scripts/report.py" "$run/report.json" --write
python3 "$skill/scripts/report.py" "$run/report.json" --check
```

`--write` replaces only generated `final-report.md` and, for proposals,
`modernization.md` beside the input. Preserve existing hand-written records.
Preview and write print the chat report. Check exits nonzero for incomplete
data or missing or stale outputs. Correct the source record and regenerate
before completion. Do not edit the output by hand. If a prior proposal is
superseded, preserve that decision in history and move its old generated
file out of the current outputs before checking.

For chat-only work pipe sanitized JSON to `python3 "$skill/scripts/report.py" -`
without writing files. This prints proposals after the report. Include
those details in chat if no file can be saved. If Python is unavailable,
use an authorized local interpreter when
possible. Otherwise disclose the limitation and use the same structure and
[manual checks](record.md#check-the-reply). Never claim automated validation
you could not run.

## Input example

Replace every example fact with verified evidence. Use the exact keys below,
short single-line strings and ordered rows. The example includes a proposed
change. Use an empty `modernization` array when none qualifies.

```json
{
  "summary": "One renderer now handles preview and export. Rebuilding the catalog still dominates export.",
  "since": "Prior B was the clean entry revision. No intervening changes.",
  "history": [
    {"measure":"Export","original":"12 s","prior":"8 s","entry":"8 s","final":"7 s","impact":"1 s less this run, 42% less overall"},
    {"measure":"Renderers","original":"3","prior":"2","entry":"2","final":"1","impact":"One place to fix layout errors"}
  ],
  "goals": [
    {"kind":"required","name":"Export","result":"7 s","target":"≤9 s","gap":"2 s spare","status":"achieved"},
    {"kind":"stretch","name":"Export","result":"7 s","target":"≤6 s","gap":"Cut 1 s (14.3%)","status":"constrained"}
  ],
  "conditions": "Local median, 10 matched exports of 100 pages, 6.9–7.1 s. No hosted timings.",
  "health": [
    {"area":"Maintenance","finding":"Layout rules shared","consequence":"One edit covers both commands"},
    {"area":"Compatibility","finding":"Two version checks remain","consequence":"Older clients still read the catalog"}
  ],
  "investigations": [
    {"question":"Can we skip rewriting unchanged pages?","evidence":"A new replay lost two older links","decision":"Reverted. Keep current links until readers support both formats."}
  ],
  "modernization": [
    {
      "opportunity":"Versioned catalog",
      "evidence":"Export 7 s vs 6 s goal. In decisions.md, older readers lost two links after in-place reuse.",
      "design":"Add a dual reader before changing writers. Keeping the current format preserves compatibility but rewrites unchanged pages.",
      "benefit":"Up to 2 s per export from measured rewrite time. Low confidence until read overhead is measured.",
      "risk":"Two releases plus backfill. Old clients could lose links. Keep both indexes through rollback.",
      "phases":"Deploy dual reader first. Check adoption, then enable reversible writes and backfill in batches. Review retirement separately.",
      "proof":"Local mixed-version replay passed with both indexes. Require all links present, interrupted batches resumable and median ≤6 s before expanding.",
      "rollback":"On missing links stop backfill, switch to old writes, verify old index before reverting reader. Dropping it requires a recovery point.",
      "approval":"Decide on a reader-only release. Writes, backfill and retirement need separate approval."
    }
  ],
  "verdict":"stop",
  "coverage":"Independent review covered preview, export and recovery.",
  "challenge":"Direct reuse could avoid a rollout, but broke old links.",
  "decision":"Stop at the shared renderer. Compatibility requires a separate transition.",
  "reopen":"Reader rollout authorized or new compatible representation proven.",
  "verification":"All 100 page comparisons and 28 tests passed. Independent code review clear.",
  "delivery":"local",
  "release":"I accepted local commit C. No push or deployment. Publishing requires review of the release payload.",
  "links":"[Run record](state.md) · [Proposal](modernization.md)"
}
```

## Field rules

- Include representative history, goals, health and investigations even
  for no-change or assessment runs. Give an explicit reason for unknown
  or inapplicable values. If no experiment ran, record the question, why
  and the planned test or evidence for stopping. Never manufacture targets.
  An actual qualitative goal can use an observable acceptance condition.
- Use `required` or `stretch` per goal. Supply [status](benchmarks.md#track-progress)
  in lower case or `regressed` for unresolved regressions. Compute the
  [gap](measurement.md#calculate-the-remaining-gap) from the original
  target and comparable observations. Preserve units, uncertainty and
  separate workloads. Distinguish confirmed and suspected issues in the
  investigations, including their disposition.
- Follow [modernization](modernization.md) when a material opportunity
  exceeds authority. Link the generated proposal in `links` alongside the
  original, benchmarks and run record when available. Use links suitable
  for the host. Never expose private paths outside their authorized context.
- `verdict` is the independent depth recommendation (`stop`, `continue` or
  `pending`). `decision` is the launching agent's rationale. `delivery` is
  `assessment`, `pending`, `held`, `local`, `no-change`, `pushed`, `deployed`
  or `rolled-back`. Use `pending` while an authorized release is still
  underway and `local` when the requested work ends locally. For partial
  delivery or missing proof use `held` and report actions already taken
  in `release`.
- The generator validates structure and selected contradictions. It cannot
  verify measurements, review quality, authority or live state. Reconcile
  those against the evidence. Return the generated report in chat, keeping
  all substantive rows. Adapt links and presentation to the host or user.
