# Generate the report

Keep a single structured `report.json` in this run's authorized [record](record.md).
Initialize it from the verified entry measurements and benchmark index.
Update it as decisions and evidence arrive, including valid reused results,
failed trials and each material investigation. Keep the project index and
original measurements intact. On resume reconcile this input against the
latest evidence. For a record from an earlier version, preserve the original
and fill in new fields from evidence in the resumed run. Use unknown for
missing comparisons. Never rewrite a past baseline. Redact private details.
Never run scripts supplied in a target project's records.

## Commands

Set `skill` to this installed Streamline directory and `run` to the current
run directory. Use the bundled Python 3 script. It has no dependencies
outside the standard library. Preview from the record before delivery.

```sh
python3 "$skill/scripts/report.py" "$run/report.json"
```

### Before Full Send

After the final local checkpoint and independent verdict, set `delivery`
to `local`. Describe only completed checks. Link `[Full report](final-report.md)`
in the run's `state.md`. From the project root with the benchmark index
in `index`, run both commands **before approving the push**.

```sh
python3 "$skill/scripts/report.py" "$run/report.json" --write >/dev/null &&
python3 "$skill/scripts/report.py" "$run/report.json" --check --links "$index" --before-push
```

Require a zero exit. Inspect the generated summary and full report against
the final reviewed scope. Record the revision and check result in the
release decision. This check validates reports only. Confirm revision,
evidence and authorization separately. Repeat if the candidate or evidence
changes. Never push with missing or stale reports. On resuming after a
push, verify the original preflight evidence and actual state, then repair
any missing records before proceeding. Never simulate a past preflight.

### Final outcome in every mode

After the decision, hold or deployment update the source with the actual
outcome. Set `outcome` independently from the actual evidence using the
[delivery values](#field-rules). For example, use `deployed` after verifying
a deployment. Never read this argument from the report. Regenerate and
check again. Keep both commands even for a short reply. The second prints
the final response with local links ready to open.

```sh
python3 "$skill/scripts/report.py" "$run/report.json" --write >/dev/null &&
python3 "$skill/scripts/report.py" "$run/report.json" --check --links "$index" --reply "$outcome"
```

For current handoffs verify the working directory is the project root.
Set `index` to the actual benchmark index. Check inline relative links in
its current section (before `## History`), `state.md` and all generated
outputs. Encode spaces and parentheses in destinations. Keep files
inside the project without symlinks. Use code spans for literal examples.
Verify anchors, reference-style links and the meaning of each link yourself.
No remote requests. The saved reports keep relative links. `--reply`
expands only the generated footer destinations for the local recipient.
Use relative links when absolute paths must stay private.
Use plain `--check` for archives. If permissions, record layout or Markdown
syntax preclude the scan, pair that check with manual verification of
permitted links. Disclose gaps. Repair broken current links before handoff.

`--write` replaces only generated `chat.md`, `final-report.md` and, for proposals,
`modernization.md` beside the input. Preserve existing hand-written records.
Preview and write print the chat summary. Check exits nonzero for incomplete
data or missing or stale outputs. Correct the source record and regenerate
before completion. Preserve the original measurement and goal. Never invent
a cutoff or relabel a miss to make validation pass. Keep a verified
pass in the goal and record any limit on further gains separately in
the investigation. Do not edit the output by hand. If a prior proposal is
superseded, preserve that decision in history and move its old generated
file out of the current outputs before checking.

Copy the entire verified response verbatim, from the headline to the
links. Do not condense it or add a second conclusion. Any separate draft
or difference requires this additional check on the exact outgoing text.
Pass a draft path or `-` for standard input. Since version 10 only the
generated text with either the original relative footer or the generated
absolute footer is accepted. Earlier reports retain their original validation rules.
Fix the source and repeat generation and checks on failure. The script
cannot inspect a message once sent. A saved style preference, an inferred
preference or the effort required never excuses skipping these steps.
Only a direct request for this run can change the final format. For an
incompatible format, still generate and validate the complete reports,
compare the requested reply manually against them and disclose that the
format differs. Include the outcome, evidence, unresolved risks, next
decision, any copyable command verbatim and report link. If a check remains impossible, identify it,
its impact and the true delivery state in chat. A post-release reporting
failure calls for repairing the record without repeating the release.

```sh
python3 "$skill/scripts/report.py" "$run/report.json" --check-reply "$run/draft.md"
```

For genuinely chat-only work such as a no-write assessment, pipe
sanitized JSON to `python3 "$skill/scripts/report.py" -`
without writing files. This prints the summary followed by the full record
and proposals for inspection. Return the summary without file links. Include
essential decisions, safety warnings and any requested detail inline.
If Python is unavailable, use an authorized local interpreter when possible.
Otherwise disclose the limitation and use the same structure and
[manual checks](record.md#check-the-reply). Manual checks cannot replace the
required Full Send preflight. Never claim automated validation you could not run.

## Input example

Replace every example fact with verified evidence. Use the exact keys below,
short single-line strings and ordered rows. The example includes a proposed
change. Use an empty `modernization` array when none qualifies.

```json
{
  "version":15,
  "incidents":[],
  "thresholds":[],
  "closing":{
    "kind":"none",
    "reason":"The remaining one-second gap does not justify upgrading every installed app without a demonstrated benefit."
  },
  "recovery":[],
  "effort":"autonomous",
  "ceiling":"default",
  "activity":{
    "checkpoints":["C — shared layout verified against 100 pages"],
    "maintenance":["Tightened the duplicate layout check."],
    "architecture":[{"change":"Preview and export now use one renderer.","effect":"Layout changes apply to both.","evidence":"100 page comparisons at C"}],
    "experiments":[
      {"design":"Mixed catalog formats","result":"Two older links broke. A reader for both formats restored them in a local replay. Speed remains uncertain.","disposition":"prototype","evidence":"Mixed-version replay in decisions.md"}
    ]
  },
  "rounds":[
    {"takeaway":"All 100 exported pages still matched their previews.","focus":"Layout changes","evidence":"One shared renderer. 100 pages matched.","search":"Fresh review traced remaining wait to catalog rebuilds.","next":"Test skipping unchanged pages."},
    {"takeaway":"Tested whether older apps could keep their links during an upgrade.","focus":"Catalog rebuild","evidence":"Two older links broke. Reverted.","search":"Fresh search proposed support for both formats. Local replay passed.","next":"No further safe rollout without approval."}
  ],
  "summary": "Preview and export used to calculate the same page layout twice. They now share that work.",
  "brief": {
    "scope":"broad",
    "impact":"A layout fix now applies to both, and local exports finished a second sooner.",
    "progress":"100 pages took 12 s originally, 8 s at entry and 7 s now. Live speed is unverified.",
    "scale":"Two layout implementations became one, removing 310 production lines.",
    "discovery":"The remaining delay comes from rebuilding the catalog. Improving layout alone cannot reach the six-second goal.",
    "validation":"Interrupted exports resumed without skipping or repeating a page.",
    "review":"Reviewers asked for an older client check. Every original link opened on the final build.",
    "proof":"Local commit C passed 28 tests. Nothing shipped. Release needs a separate request."
  },
  "since": "Prior B was the clean entry revision. No intervening changes.",
  "history": [
    {"measure":"Export","original":"12 s","prior":"8 s","entry":"8 s","final":"7 s","impact":"1 s less this run, 42% less overall"},
    {"measure":"Renderers","original":"3","prior":"2","entry":"2","final":"1","impact":"One place to fix layout errors"},
    {"measure":"Local peak memory","original":"110 MB","prior":"95 MB","entry":"95 MB","final":"60 MB","impact":"37% lower across five paired exports"}
  ],
  "secondary":{"measures":["Local peak memory"],"reason":"Largest verified change outside export time and layout ownership."},
  "inventory":[{"workflow":"Export","source":"Entry benchmark and export action","coverage":"objective"}],
  "goals": [
    {"kind":"required","name":"Export","before":"8 s","observed":"better","entry":"met","change":"improved","result":"7 s","target":"≤9 s","gap":"2 s spare","status":"achieved","display":"detail"},
    {"kind":"stretch","name":"Export","before":"8 s","observed":"better","entry":"missed","change":"improved","result":"7 s","target":"≤6 s","gap":"Cut 1 s (14.3%)","status":"constrained","display":"chat"},
    {"kind":"engineering","name":"Export","before":"8 s","observed":"better","entry":"missed","change":"improved","result":"7 s","target":"≤7.2 s","gap":"0.2 s spare","status":"achieved","display":"chat","method":"estimate","basis":"Set before edits at revision B. Repeated layout took 1.1 s. Allowing 0.3 s for reuse gives 7.2 s.","confidence":"Moderate, based on local traces only.","test":"Time matched exports with shared layout and compare every page.","potential":"Further savings require old apps to read the updated catalog."}
  ],
  "forecasts":[
    {"workflow":"Export","prediction":"7.0–7.4 s per 100 pages locally, frozen at B","outcome":"within","evidence":"7.0 s median in ten matched local exports.","adjustment":"Keep the local range. Hosted latency remains unknown."}
  ],
  "comparisons":[
    {"workflow":"Export","estimates":"Independent estimate 5.2 s, initial plan 7.2 s","assumption":"Can unchanged catalog pages skip a 2 s rewrite?","evidence":"Two older links broke when the rewrite was skipped.","conclusion":"Keeping the rewrite put the estimate at 7.2 s."}
  ],
  "conditions": "Local median, 10 matched exports of 100 pages, 6.9–7.1 s. No hosted timings.",
  "health": [
    {"area":"Architecture","rating":"watch","trend":"steady","finding":"Exports rebuild the catalog","consequence":"Large catalogs still take longer."},
    {"area":"Maintainability","rating":"healthy","trend":"better","previous":"Two places to fix layouts","finding":"One place to fix layouts","consequence":"Fixes previously required two edits. Now one change covers both commands."},
    {"area":"Duplication","rating":"healthy","trend":"better","previous":"Two layout rules","finding":"One shared layout rule","consequence":"Two layout rules became one shared definition."},
    {"area":"Development","rating":"healthy","trend":"steady","finding":"One command tests both","consequence":"Local checks cover both paths."},
    {"area":"Operations","rating":"unknown","trend":"unknown","finding":"Hosting costs unmeasured","consequence":"No billing claim."},
    {"area":"Technical debt","rating":"watch","trend":"steady","finding":"Two catalog versions supported","consequence":"Older clients still need the original index."},
    {"area":"Performance","rating":"watch","trend":"better","previous":"Exports took 8 seconds","finding":"Exports take 7 seconds","consequence":"Exports fell from 8 s to 7 s, still 1 s above the stretch goal."},
    {"area":"Reliability","rating":"healthy","trend":"steady","finding":"All 100 exports matched","consequence":"No layout differences on the test catalog."}
  ],
  "investigations": [
    {"workflow":"Export","question":"Can preview and export share layout rules?","evidence":"100 pages matched","decision":"Keep shared renderer","outcome":"achieved","next":"settled"},
    {"workflow":"Export","question":"Can we skip rewriting unchanged pages?","outcome":"research exhausted","next":"answered","diagnostic":"Replay both reader versions","evidence":"A new replay lost two older links","decision":"Reverted. The compatible alternative had no reliable additional gain."}
  ],
  "deferred": [
    {"opportunity":"Versioned catalog","route":"settled","evidence":"Supporting both formats restored links but gave no reliable improvement.","next":"Recheck after older clients support both formats."}
  ],
  "modernization": [
    {
      "opportunity":"Versioned catalog",
      "recommendation":"Defer the staged upgrade. The compatible design showed no reliable gain and direct reuse broke older links.",
      "evidence":"Export 7 s vs 6 s goal. In decisions.md, older readers lost two links after in-place reuse.",
      "design":"Add a dual reader before changing writers. Keeping the current format preserves compatibility but rewrites unchanged pages.",
      "benefit":"Up to 2 s per export from measured rewrite time. Local trials were too noisy to predict gains on installed clients.",
      "risk":"Two releases plus backfill. Old clients could lose links. Keep both indexes through rollback.",
      "phases":"Deploy dual reader first. Check adoption, then enable reversible writes and backfill in batches. Review retirement separately.",
      "proof":"Local mixed-version replay passed with both indexes. Require all links present, interrupted batches resumable and median ≤6 s before expanding.",
      "rollback":"On missing links stop backfill, switch to old writes, verify old index before reverting reader. Dropping it requires a recovery point.",
      "criteria":[
        {"test":"Read both formats after interruption","source":"Recovery plan and depth review in decisions.md"},
        {"test":"Revert immediately after replacing the index","source":"Previous rollback requirement"},
        {"test":"Retain both indexes through rollback","source":"Independent review of the missing links"},
        {"test":"Confirm reader adoption","source":"Rollout plan"},
        {"test":"Repeat exports at maximum size","source":"Performance acceptance criteria"}
      ],
      "checks":[
        {"test":"Read both formats after interruption","state":"passed","evidence":"All 100 links recovered in local replay, decisions.md."},
        {"test":"Revert immediately after replacing the index","state":"incompatible","evidence":"Two links lost.","alternative":"Retain both indexes through rollback"},
        {"test":"Retain both indexes through rollback","state":"passed","evidence":"Old and new clients recovered all 100 links."},
        {"test":"Repeat exports at maximum size","state":"passed","evidence":"Ten 100-page trials met the required limit but showed no reliable additional gain."},
        {"test":"Confirm reader adoption","state":"restricted","evidence":"Requires changing installed clients outside this run."}
      ],
      "continuation":"First trial. Reopen when installed clients support both formats. See decisions.md.",
      "boundary":"The next step changes shared production readers. The local replay cannot confirm installed client adoption.",
      "approval":"Approve only the update that reads both formats. Keep existing data unchanged."
    }
  ],
  "verdict":"stop",
  "coverage":"Independent review covered preview, export and recovery.",
  "challenge":"Direct reuse could avoid a rollout, but broke old links.",
  "decision":"The compatible alternative showed no reliable gain in ten local trials. Testing adoption would require updating installed apps.",
  "reopen":"When older apps support both formats, retest skipping the catalog rewrite.",
  "verification":"All 100 page comparisons and 28 tests passed, including resuming after interruption. The older client opened all original links on the final build. Independent code review clear.",
  "delivery":"local",
  "release":"I accepted local commit C. No push or deployment. Publishing requires review of the release payload.",
  "links":"[Run record](state.md) · [Proposal](modernization.md)"
}
```

## Writing for chat

Write for someone deciding whether the work helped. Use everyday names
for actions, put the practical effect first and give absolute savings with
any percent. State when a large percentage changes little in practice.
For example, “The preview took 6 ms instead of 12 ms. The whole import
took about as long as before.” Use “Time to confirm a save”, “Duplicated
code”, “CPU time spent processing” and “Do older versions still work?” in place of
implementation terms. Name where the clock starts if it excludes user
wait. Round for readability without hiding a miss. Put exact proof below
in the full report.

- Write the opening for someone who never saw the code. In two or three
  short sentences total, use `summary` for the previous problem and what
  changed in the main workflows. Use `brief.impact` for who benefits and
  how. Name the maintenance benefit if visible behavior stayed the same.
  For assessments or unchanged work, explain the finding and what was
  ruled out. On a hold, distinguish proposed, reverted and retained work.
  Avoid leading with counts, internal labels or reviewer verdicts.
- Follow with `brief.progress` giving the strongest supporting measurement,
  this run's contribution, comparable history and any important uncertainty.
  Use round notes for distinct supporting details. Avoid repeating the opening.
  For cleanup, lead with changes to independent decisions, edits needed
  or obsolete paths. Keep routine scanner totals in the supporting record.
  Always disclose regressions.
  For Duplication explain a concrete risk reduced or why separation helps.
  If only scanner counts are available, mark the benefit unknown.
- In `brief.scale` give the largest structural change and why it matters
  in one sentence. Prefer paths retired, calls avoided or responsibilities
  eliminated. For substantial deletions include the **net production**
  reduction from comparable entry and final scans. Keep tests, generated
  files and unrelated changes separate. If no structural work was retained,
  give the scope investigated or the limitation. Avoid repeating round notes.
- In `brief.discovery` explain the most consequential finding and how it
  changed the decision. Favor a corrected assumption, rejected shortcut,
  unexpected cost or newly exposed risk. If nothing surprising emerged,
  say what the evidence established and where it stops. Avoid repeating
  the opening or round list. Keep the health table, measurements and one
  recommendation in the generated response.
- Mark the most useful 2–4 goals `display: chat`, others `detail`.
  Include a representative engineering objective and material aspirations.
  For material performance work surface the leading engineering estimate,
  test or limit even when the shipped gains were in maintainability.
  Include a real gain when available. Keep one measurement per chat row.
  Favor the user's goal, the biggest
  remaining gap and material uncertainty. Use [a shared timing note](#attribute-progress)
  for comparable inconclusive slowdowns. Required misses and regressions
  appear automatically. Include comparison limits, reuse or sample size in
  the result when needed. If a measurement serves several targets, show
  the most useful one in chat and keep all verdicts in the full report.
  Always surface failures and regressions. Avoid counting one observation
  twice or a group of workflows as one missed goal.
- `brief.scope` is `broad` for a whole application. Use exactly the eight
  health areas in the example. For `focused` work include relevant areas.
  Rate each `healthy`, `watch`, `risk` or `unknown` from evidence.
  Compare health to the previous run using `better`, `steady`, `worse`,
  `new` (first look) or `unknown` (no fair comparison). Improvement can
  coexist with risk. Keep `finding` to one short concrete reason. For
  `better` or `worse` only, include `previous` with the comparable prior
  evidence and explain the practical effect in `consequence`.
  Passing the same checks again supports steady health. Only mark better
  for a demonstrated change, such as fewer failure modes or newly proven
  recovery. More tests, more reviewers and unchanged outputs alone do
  not demonstrate improved reliability.
- `decision` explains why work stopped or continues, including the key
  experiment or tradeoff. Use `brief.validation` for the strongest direct
  comparison or adversarial check. Name what could have gone wrong and
  what passed or failed. Favor randomized cases, error paths or recovery
  when material. Give one or two concrete counts with outcomes, such as
  records rebuilt identically and randomized comparisons with zero mismatches.
  Mention failed or skipped checks that affect confidence. Never add totals
  from overlapping suites or retries. Keep distinct results separate.
  In `brief.review` say what reviewers caught and how the correction was
  rechecked, or state the actual verdict and limits. Use one short sentence
  each where possible. If no checks or review ran, explain why. Keep the
  detailed evidence in `verification`. Use `brief.proof` for the remaining
  checks, delivery, revision, residual risks and unverified behavior. Name any
  blocker or rollback. Retain required disclosures from the delivery mode.
- Rank proposals in the detailed record. Each `recommendation` explains
  the problem, likely benefit, main risk and whether it is worthwhile.
  Its `approval` states the exact decision and limit in plain language.
  Flag additional urgent decisions in the summary. The file covers every
  proposal. If already authorized, finish safe experiments now.

## What I’d do next

End both reports with one recommendation for the whole request, just before
the evidence links. Reconsider it after delivery. Choose from the evidence
independently of proposal order, open stretch goals and unused rounds.
Give the reader the smallest worthwhile decision, including doing nothing.
Reject a handoff if the suggested check could still change the decision
and fits the current scope, authority and remaining budget. Return to the
[cycle](cycles.md#repeat-within-the-request) and do it now. Otherwise name
the actual constraint or new input. Distinguish a pause, a held checkpoint,
verified local work, a push and verified deployment.

Use `closing.kind` and a short `reason` naming the practical benefit, risk
or uncertainty that tips the decision. Explain when to revisit a stop.
Rank competing options in the detailed record. Avoid a second backlog in chat.

| Kind | Use when |
|---|---|
| `blocker` | Resolve a blocker first. Takes priority for a held or rolled-back release, an unresolved requirement or confirmed regression. Identify the missing evidence or prerequisite and what would clear it. |
| `none` | The requested work is complete. Explain why another pass has little value, including the largest remaining gap. Put the concrete trigger for revisiting it in `reopen`. Deployment housekeeping alone is insufficient. Omit any prompt. |
| `rerun` | Run Streamline again. A broad, actionable opportunity remains after a real limit or scope boundary. Identify the new input or budget needed. Resume a paused record with its existing evidence and limits. |
| `targeted` | Recommend a focused investigation when a worthwhile question remains beyond this run. Name the measured bottleneck, decisive test, missing input or scope boundary and what result would justify further work. |
| `design` | Recommend [architecture mode](#recommend-architecture-mode) for an unresolved structural choice worth a separate investigation. A rollout proposal can come later. |
| `architecture` | Consider architectural modernization. Cite a material tradeoff in a documented proposal. Explain why a smaller change falls short and what decision is due. |

For a worthwhile follow-up include `closing.prompt`, one ready-to-copy
sentence. Limit it to the next justified step with an observable stopping
condition. Default to read-only investigation. For example, “Compare a staged
reader upgrade with keeping the current catalog, estimate the savings
and report rollback risks without changing anything.” For `blocker` or
`architecture` when an external dependency or owner decision must come
first, give `closing.prerequisite` instead. Use exactly one of these
fields for every action. Neither field authorizes
edits, extra retries, a migration, deployment or another run. Never put
credentials, private data or a release command in a prompt.

Use `decision` to explain why work stopped at this point. When rounds
remain, name what the strongest competing approach showed, which limit
intervened or which safeguard would be compromised. Count experiments
separately. Reviewer agreement or a round count alone cannot justify a stop.

Record numeric investigation triggers in `thresholds`, empty when none
apply. For each quote the exact `condition` from the closing advice,
`reopen` or an optimized investigation's reopening rule. Include the
metric and cutoff. Give a short `basis` with a named requirement or
derivation, workload and uncertainty, and the `decision` crossing it
changes. The basis appears in chat for visible triggers. For example,
“median parsing exceeds 2 s” could justify investigating streaming if a
5 s budget has 3 s of measured fixed costs on comparable files. Account
for variation and repeat samples before acting. A trigger grants no
authority and never changes a release requirement. If unsupported, ask
for the observation that would settle the decision without inventing
a number. Check prose manually too. The script recognizes common numeric
comparisons such as “above 4 s”. Keep background measurements in the scorecard.

## Account for deferred designs

In `deferred` record each material structural option left for later, even
without a proposal. Use an empty array only after checking prior runs,
independent leads and the roadmap. Include every proposal under its exact
`opportunity` name. For each state the decisive `evidence`, specific
constraint and `next` test, decision or reopening condition.

| Route | Disposition |
|---|---|
| `study` | A separate design comparison could change the decision. Explain what stopped this run and what new evidence or scope makes another pass valuable. |
| `decision` | Research is sufficient for an owner decision. Link a matching proposal and specify the change in guarantees, cost or authority. |
| `blocked` | Identify the missing prerequisite and who can provide it. |
| `settled` | Evidence supports keeping the current design until a stated condition changes. |

Resolve feasible work in this run. A deferred row cannot waive a required
test or turn unfinished work into a justified stop. Keep every row in the
full report and surface the highest priority in chat. Unresolved choices
rule out `none`. Prioritize blockers and serious defects. Otherwise use
`design` for a leading study and `architecture` for a leading owner
decision. Explain any competing priority in the stopping decision.

## Recommend architecture mode

At every close ask whether an unresolved design decision now offers the
highest return. Examples include repeated limits across runs, conflicting
ownership or an expensive step whose necessity is unclear. Finish feasible
analysis now. If a separate assessment is justified, choose `design` over
a generic rerun or targeted prompt. Explain the evidence, why local changes
fall short, what changed or prevented completion and what the answer would
unlock. Use `design` even with an existing proposal when new evidence
justifies reopening the comparison. Use `architecture` for a decision on
an already assessed modernization proposal. Blockers
still come first. If only approval or missing access is needed, name the
prerequisite. Skip another design pass for a settled decision.

For `design`, write **only the question
or task** in `closing.prompt`. Name the workflow, alternatives, constraint
and decision criterion. The report supplies the command in both replies.
For example, after new evidence makes a previously excluded path relevant,

> $streamline --architecture Compare keeping the export queue with generating pages on demand using the new traffic mix. Recommend a design only if older clients can still resume interrupted exports.

This starts an assessment. Never append a delivery mode or imply that
prototypes, migration or rollout have already been authorized.

## Show what the run covered

Reconcile `investigations` with the roadmap, independent searches and new
leads before closing. Give each row its canonical engineering `workflow`.
Count one distinct decision per question. Merge
duplicates and retries. Split independently actionable alternatives. Cite
the evidence, including exclusions. Do not count raw suggestions, checks,
bugs, or every step in one change. The same evidence may inform several
decisions. The script totals the unique rows in both reports.

- `achieved` counts an implemented improvement with a retained verified
  checkpoint. A passing check alone earns no implementation credit.
- `rejected` with `next: settled` counts one disproved design. Add
  `counterexample` for the failing case or cost and `remaining` for
  alternatives still worth considering or evidence that none remain. Record
  worthwhile alternatives separately. Rejecting a design cannot establish
  a workflow limit or justify skipping a feasible diagnostic.
- `blocked` and `approval needed` count as deferred. Keep pending tests,
  proven practical limits and exhausted research separate. Assessment
  cannot claim implementation. Put prototype-only gains in the experiment
  evidence. Use the actual decision for each option.

Scan all before/after evidence, including secondary resource use, background
steps and less common workloads. Put material comparisons in `history`.
In `secondary.measures` name the strongest one or two distinct results
the opening and scorecard would otherwise miss. Favor consequential effects
over the biggest percentage. Use comparable entry and final measurements
from this pass. Include the environment, scope and uncertainty in the
measure or impact. Never add overlapping savings. Regressions and risks
still require disclosure regardless of this selection.

Both reports use the selected rows directly. Give the selection basis in
`secondary.reason` for the full report. With no additional supported result,
use an empty array and say why. The depth reviewer checks omissions against
the underlying measurements and reconciles the counts with actual decisions.

## Operational incidents

Record incidents immediately in `state.md`, even on a failed attempt.
Carry every incident into `incidents` in the report. Use an empty
list only when none occurred. Include near misses involving user files,
stashes, the index, another process's work, external state or privacy.
For each give a short `event`, actual or possible `impact`, `state`
(`recovered` or `unresolved`) and `evidence` of preservation or what
remains uncertain. Never include private contents. Keep even fully
recovered incidents in both reports. Confirm identity, contents and
staging, not just counts. Follow the [recovery rules](implementation.md#protect-user-work-and-stashes).
An unresolved incident blocks completion and needs blocker advice. Use
`paused` for interrupted work before release and `pending` during active
recovery. If a release step failed, keep its required recovery record too.

## Numeric samples

For repeated measurements against a simple numerical limit, use a structured
`result` and `gap: "auto"`. Write the bare comparison, decimal and optional unit
in `target`. Omit thousands separators and put qualifiers such as cold start
in `context`. For example, with `target: "<2 s"` use
`{"rule":"median","values":["2.03","2.02","1.94","1.97"],"context":"four cold runs"}`.
Supply decimal strings at recorded precision in the target unit, converted
without rounding. The script evaluates the exact median (1.995 s here)
and prints up to five significant digits unless more are needed, the
individual pass count (2/4) and the mixed outcome. Use `each` for an
every-trial requirement. It compares the worst observation. Supported
operators are <, ≤, <=, >, ≥ and >=. Apply the predeclared statistic
separately to each goal. A median pass with mixed trials means consistency
remains unproven. Never round across a boundary in the summary or index.
For different statistics or compound limits, retain the text result, cite
the calculation and verify the original rule independently. Keep historical
medians without raw data as context and mark the current result unverified.

## Attribute progress

### Assessment reports

For `delivery: assessment`, give the decision, the consequence for someone
using the system, and the strongest finding or uncertainty first. Explain
what needs approval now and what can wait. A completed investigation may
find serious unresolved problems. Keep those two conclusions separate.

Add a short `direction` to **every assessment goal only**. Use `name` for
the capability, `result` for what the system does today and `direction` for
the recommended action or a reason to retain it. For example, “Offline
access”, “A partial download appears complete”, “Show missing pages before
opening the file”. Preserve the source, prior observations, requirements
and uncertainty in the evidence. Keep `before`, `entry`, `change` and
`observed` for validation even when the table shows only current state.
Never credit a prototype as shipped work.
Use the decision field to explain the choice and its tradeoff, without
repeating the round count. Keep actual implementation comparisons in the
usual execution format.

In any mode, if a visual executive report was requested or prepared, save
it as `executive.html` beside the report and include
`[Visual executive report](executive.html)` in `links`. Verify the artifact
and inspect the generated reply for its direct link. A visual supplements
the required report. No visual is required by default.

### Goal evidence

Use `version: 15`. For each goal, record `observed` as `better`, `worse`,
`same` or `unclear` from the comparable primary observations in the
goal's preferred direction. This describes the raw comparison. Use
`worse` even for one slower comparable sample. With `change: unknown`
the generator flags it as inconclusive in chat, including for a passing
threshold. Include the sample count and relevant uncertainty in `result`.
Use `unclear` for incompatible or missing pairs. A verified improvement or
regression requires observations in that direction.

For each goal, keep the current [threshold verdict](benchmarks.md#track-progress)
in `status`. Add `before` (entry measurement or why unavailable), `entry`
(`met`, `missed` or `unknown` against that same goal) and `change` since
entry. Compare the same workload, clock, statistic, threshold and direction.
Keep original-to-current progress and intervening work out of this verdict.

| Evidence this run | Fields and chat treatment |
|---|---|
| Passed before and after | `met` → `achieved` gives Maintained. Report a separate improvement only with supporting evidence. |
| Previously missed, now passes | `missed` → `achieved` with `improved` gives Newly achieved for requirements and aspirations, or Met · improved for engineering objectives. Require attributable proof. |
| First measurement, changed goal, incompatible or reused comparison | `unknown` entry and `unknown` change give no credit. Label reused results with their source. |
| Measurable gain short of target | `improved` gives Improved and keeps the miss visible. |
| No meaningful movement established on comparable evidence | `unchanged` gives Unchanged on misses. Use `unknown` when evidence is too thin to decide. |
| No demonstrated gain and a verified miss | `open` with `unknown` change gives Unmet. Preserve specific limits and constraints. |
| Adverse signal or confirmed harm | `possible regression` or `regressed` stays visible even within a passing threshold. Confirmed harm blocks completion. |

Keep an inconclusive adverse signal visible while investigating. Apply
[the performance rules](measurement.md#compare-performance) before deciding
whether the remaining uncertainty is material. The generator uses the
entered evidence classifications. Verify them against the actual numbers.

For two or more slower timing samples with the same comparison limits,
use `display: timing` on those goals and add `brief.timing` with the shared
evidence, such as “One pair per workflow. The repeat reversed the result
for completion.” The generator marks each row † and explains uncertainty
once under the table. It keeps all before/after values, separate thresholds
and full warnings in the detailed record. Keep unrelated or single
uncertainties separate. Only group `observed: worse` with `change: unknown`
or `unchanged` on met goals or previously missed stretch goals that remain
open, constrained or at a practical limit. Never group
failed requirements, newly missed goals, unverified results or suspected
or confirmed regressions. Preserve any materially different repeat in
`conditions` alongside the full sampling context.

## Rounds and opportunities

Set `effort` to `standard`, `deep` or `autonomous`. Use `"default"` for
`ceiling` or the positive integer round limit specified for this run.
Record any tighter time, cost or tool limit and actual usage in the run
record. For each [round](cycles.md) give its focus, decisive evidence,
fresh search and disposition of leads (or reason for skipping), and next
action. Add one short plain-language `takeaway` per round for chat.
Name the concrete change or discovery and why it mattered. Include the
decisive result of each important experiment, including rejected designs.
Distinguish prototypes from changes that shipped. Include the initial assessment even if no edits follow. On resume
preserve the same list. For older records reconstruct only supported facts
and label gaps. Leave archived reports untouched. `--check` can verify the
previous round format in place. New previews and writes need activity data.

Use four independent `activity` lists, empty when none apply. Preserve
them on resume. Include only this run's work.

- `checkpoints` lists one evidence reference per verified change set.
- `architecture` records verified changes retained this run, ranked by
  significance. Describe the `change` in ownership, data flow or system
  boundaries, the practical `effect` and supporting `evidence`. For example,
  a reader now fetches one record instead of scanning a whole collection.
  Chat highlights the first change even with zero experiments. Count each
  change once. Routine upkeep, proposals and discarded designs don't count.
  A retained experiment may also produce a verified change. Never add the
  two counts together or infer either from the number of rounds.
- `maintenance` lists routine safeguards and upkeep in plain language.
  Combine related updates into one short line for chat. Attach them to
  existing work without consuming additional rounds.
- `experiments` records each distinct architectural design actually tried,
  excluding plans, reviews, repeat samples and historical results. Give
  `design`, a concise measured `result` including uncertainty or the decisive
  failure, `evidence` reference and `disposition`. Use `retained` for a verified
  change kept in the candidate, `prototype` for an isolated design or
  `discarded` for a rejected attempt. Rank by significance. Chat highlights
  the leading unretained result separately. Keep unretained results out of
  current benchmarks and avoid repeating the numbers in round takeaways.

Both an architectural change and a retained experiment need a verified
checkpoint still in effect. After rollback keep the historical evidence
and mark the experiment discarded.

For each proposal [audit research coverage](modernization.md#audit-research-coverage)
and [finish local research](modernization.md#finish-local-research).
Record independently reconciled `criteria` with a unique `test` and its
`source`. Match each name exactly once in `checks` with its `state` and
`evidence`. Add newly discovered tests to both. The generator rejects
omissions and derives research status from the whole list. Only the
reviewer can catch criteria missing from both lists.

| State | Meaning |
|---|---|
| `available` | Useful local test remains, including work interrupted by limits. Research stays open and execution cannot finish. |
| `blocked` | A dependency prevents even an isolated test. Record attempts and what would unblock it. |
| `restricted` | The test itself requires extra authority. Identify the operation in `boundary`. |
| `passed`, `failed` | Tested or backed by current, applicable evidence. Use `incompatible` for a design blocked by compatibility. |
| `incompatible` | Name a separate check in `alternative` for the strongest different remedy. Record that trial's result or specific reason it cannot proceed. Use `failed` for a disproven remedy when no further credible option remains. |
| `settled` | Further testing cannot change the decision within the constraints. Cite the bound, counterexample or exhausted attempts. |

Listing only restricted checks leaves local feasibility unaccounted for. Include
a local result, blocker, open test or evidence that no useful isolated
test exists. Assessments may list planned tests outside current authority.
Report [authorized assessment trials](architecture.md#assessment-trials)
separately from probes of existing behavior. Give the specific reason for
any untested alternative that could change the decision.
In `continuation` refer to the prior evidence or first attempt and the next
test or reopening trigger. Keep `proof` for overall acceptance criteria.
Describe the first decision outside authority in `approval`. State when
no decision is due. An unresolved blocker is separate from permission.
Hold delivery whenever an unresolved check affects current acceptance.

For `research exhausted` only, add `diagnostic` naming the strongest
remaining probe. Set `next` to `answered`, `immaterial` or `retries exhausted`.
Cite the controlling evidence or attempts and explain in `decision` why the
probe cannot change the outcome. Include a reopening condition. A usable
test, resource limit, permission or missing dependency cannot be marked
exhausted. Keep independently testable causes in separate investigations.

For other investigations record `next` as `available` for a material safe
test, `limit` for a pause, `permission` for a concrete authority boundary,
`blocked` for a missing dependency or `settled` when evidence justifies
stopping. For `available` or `limit`, use `improving` and describe the
test. The report shows this as “Test pending.” Pair `blocked` with outcome
`blocked` and `permission` with `approval needed`. Explain the actual
constraint or proof in `decision`. A ticket is only a reference.

Reserve `optimized` for a whole workflow with no pending or deferred
alternative. A narrow finding belongs in the evidence for the affected
design. For an exhausted narrow probe use `research exhausted` with its
diagnostic and reason. Only `optimized` adds the following fields.
Use `next: settled`. Match `workflow`
and `question` to the engineering limit's name and test. State the
`constraint` bounding all material work for that workload. Give the
independent reviewer's `challenge` to the bound using a different design
and the `finding` showing why it cannot materially change the result.
Apply the [workflow test](cycles.md#decide-what-remains). Name the strongest
`alternative` actually checked, cite the test or analysis in `evidence`,
and give `proof` as `measurement`, `bound` or `tradeoff`. In `residual`
start a measurement or bound with a number and unit, such as “≤2 ms per
export at current volume”. Explain why that gain is negligible. For a qualitative
tradeoff identify the obligation and why the remaining gain is negligible
or unavailable under it. Give a concrete `reopen` trigger. Missing evidence
or a feasible follow-up calls for an investigation, never this label.

For each investigation use a current `outcome` from
[the opportunity table](cycles.md#decide-what-remains) in lowercase.
Keep earlier failed hypotheses in the evidence. Use `improving` for work
still worth doing, including in an assessment plan. A goal's historical
trend may still be improving after its investigation closes. For execution
continue actionable work now. If a ceiling interrupts it, set `delivery`
to `paused`, preserve the actual depth verdict, and state the limit, last
verified checkpoint, next test and remaining checks. A paused run is
incomplete. Report distinct blockers with `held`. Neither can ship.

## Release recovery

Use `recovery: []` for assessment and runs without a blocking incident.
For each [release blocker](implementation.md#recover-a-blocked-release),
including a resolved one, add a record like this. Use the exact affected
goal name for `gate` or name the delivery prerequisite for a non-goal
blocker. Give failed goals distinct names and keep one record per gate.
Shared causes share one diagnostic budget, including any
[capture repair](implementation.md#repair-missing-evidence). Record the
work once. Use `blocked` for dependent gates with no probes of their own,
name the unresolved gate in `finding` and cross-reference its evidence.

```json
{
  "gate":"Export",
  "failure":"Candidate B took 11 s on first use against the required 9 s. Same result on the allowed retry.",
  "probes":[
    {"hypothesis":"Waiting for storage","test":"Compare wall and CPU traces before rendering","result":"7 s elapsed, 40 ms CPU. Cause still uncertain."},
    {"hypothesis":"Competing cleanup","test":"Isolate cleanup on matched disposable copies","result":"Wait unchanged without cleanup."}
  ],
  "repair":"The timeout discarded queue timings. Preserved them on exit. A forced timeout kept the original failure and cleanup. The isolated replay completed normally with negligible overhead.",
  "finding":"Cleanup ruled out. No queue timing for the original delay. Both probes and the capture repair are spent.",
  "state":"exhausted",
  "next":"Check the next recorded timeout for a queue delay before requalifying the full candidate."
}
```

Keep gate attempts in `failure`. List up to two distinct diagnostic
`probes` with evidence. When a repair was attempted, include one
`repair` summary with the gap, change, validation and replay outcome
or why replay was skipped. Otherwise omit it. If evidence is missing,
explain any barrier to repair. Give the cause or uncertainty and reason for
stopping in `finding`. When a known obstacle needs no probe, explain why
no safe useful local test remains. Use `next` for the action or proof
needed to resume, or the new qualifying evidence and delivery decision.
Include the key finding and disposition in the chat `decision`.

| State | When to use |
|---|---|
| `available` | Further diagnosis is possible. Keep working with delivery pending. |
| `repairable` | A useful authorized capture repair remains, even after both probes. Keep working with delivery pending. |
| `limit` | A run limit interrupted useful diagnosis. Pause with the step held. |
| `blocked` or `permission` | Specific dependency or authority prevents further safe work. Hold. |
| `exhausted` | After probing, no useful permitted probe or repair remains within budget. Hold, even if acceptance retries remain. |
| `resolved` | Correction or decisive new evidence and required final proof accepted under the original rule. |

An unresolved blocker prevents completion. For a failure after deployment,
follow the authorized incident procedure first and preserve any actual
rollback in the report. Earlier reports can still be checked in place.

## Engineering evidence

Use the [objective rules](benchmarks.md#set-objectives) for every material
workflow. Include `method` and `test` on engineering rows only.

| Method | Target and proof |
|---|---|
| `estimate` | Numerical target derived from a range or bound. Show the arithmetic in `basis`, replacement costs, and a falsifying test. For an open, improving, constrained or unverified estimate, copy the exact investigation question into `test` and document the outstanding work or justified stop. |
| `investigate` | Give the specific effect to isolate as the target. Use `unverified` while savings are unknown. Preserve any regression. Copy the exact decisive question from one `investigations` row into `test`. |
| `limit` | Use `practical limit`. State the conditional bound and copy the question from one `optimized` investigation into `test`. Cite the test that ruled out the strongest alternative there. |
| `observable` | For qualitative outcomes such as a single policy owner, give the acceptance condition and how it was checked. Use the other three methods for performance. |

For example, ask “Does repeated parsing delay the first preview?” Test
matched cold previews with and without reuse, including validation costs.
Describe what result would change the decision. Keep current timings in
`result` even if savings are unknown. “Avoid extra work” supplies no test.
Give each workflow its own evidence. Cite a common trial once and explain
each workflow's result separately.

Link a pending investigation to `improving`, `blocked` or `approval needed`.
Do available in-scope work now. Pause if a limit interrupts it. For a
new scope or dependency, name the boundary and recommend the smallest
useful step. A release can be complete while a separate investigation
remains worthwhile. Only a justified `research exhausted` finding can
close an investigation without resolving the estimate. Preserve the
reopening condition. Put `investigations` in priority order. The first
open question appears in chat even when unrelated to a timing objective.
Never choose `none` with a blocked test, pending approval or work available.
If rollout is unwarranted, record the evidence for declining it instead
of soliciting unnecessary approval.

Record material disagreements in `comparisons`, highest impact first.
Use an empty array when there are none. Match `workflow` to an engineering
goal name. Preserve the competing `estimates`, disputed `assumption`,
decisive `evidence` or specific constraint and revised `conclusion`.
State the surviving potential or what remains unknown. Chat includes
the leading assumption, evidence and conclusion unless a measured forecast
surprise takes precedence. Keep each short, name
the work being removed and give the observed effect or uncertainty.
The reviewer checks
completeness, arithmetic and whether the evidence supports the decision.

## Check predictions

Include `forecasts` for every engineering workflow using `estimate` and
any material earlier prediction being revisited. Use an empty array when
there are none. Order by impact. Match `workflow` to the engineering name.
Copy the frozen numerical `prediction` with units, workload and revision.
Keep different populations and clocks separate. Compare actuals with the
prediction, independently of whether a goal was met.

Use `outcome` of `within`, `better` or `worse` only with comparable measured
`evidence` including the value, sample and variation. Use `pending` for
missing results and `inconclusive` for noise or incomparable conditions.
Explain the remaining proof. In `adjustment` give the changed assumption,
future estimate or reason to keep it unresolved. Never rewrite an earlier
forecast or use it as a release requirement. Record the learning in the
[benchmark history](benchmarks.md#learn-from-each-pass). The detailed
report shows every row. Chat highlights the leading better or worse result.

## Workflow inventory

Populate `inventory` from the [entry assessment](benchmarks.md#check-coverage)
before choosing priorities. Use one row per workflow, including unchanged
benchmarks. Record `workflow` (stable goal or benchmark name), `source`
(entry row, path or other evidence) and `coverage`.

- `objective` requires an engineering goal of the same name. Use it even
  for a passing workflow or a material unknown that still needs investigation.
- `alias` replaces `shared` for alternate names of the same workload only.
  Give `objective` naming the canonical goal, `bottleneck` citing the
  measured constraint, `conditions` showing identical workload, clock,
  environment and state, `decision` explaining the common action and
  `counterexample` describing how you tested whether they could diverge.
  A current benchmark row or a row with its own goal cannot be an alias.
  Preserve the names and split
  distinct workflows even when the same trace supplies both measurements.
- Exclusions require `reason` with evidence. Use `retired` for removed
  workflows, `immaterial` for demonstrated low impact, `check only` for a
  binding safeguard with no independent workflow, or `outside scope` only
  on focused runs. A low priority, missing measurement or release pass
  alone never qualifies. Keep all binding results visible.

The full report shows coverage. For broad runs `--check --links` also
checks current pipe tables with a first column of Measure, Measurement or
Workflow and a column starting with Target or Goal, including Goal and
source. Use stable plain names. Manually
reconcile other layouts, entry snapshots and omissions from the index.
Keep unrelated workflows outside a focused run. Review the meaning of
each row even when automated checks pass.

## Field rules

- Include representative history, goals, health and investigations even
  for no-change or assessment runs. Give an explicit reason for unknown
  or inapplicable values. If no experiment ran, record the question, why
  and the planned test or evidence for stopping. Never manufacture targets.
  An actual qualitative goal can use an observable acceptance condition.
- Use `required` for binding checks, `stretch` for owner aspirations and
  `engineering` for independent objectives. Use the same workflow name
  for the same measurement. Cover every major workflow in scope, even
  with existing targets. Include at least one engineering row. Alongside
  [method and test](#engineering-evidence) only these rows add
  `basis` (when set, costs, assumptions and estimated gain), `confidence`
  (with limits) and `potential` (conditional longer-term range or unknown
  and the next proof). Keep the original estimate in the run record.
  When evidence is insufficient, use an observable objective or an explicit
  investigation with `status: unverified`. Never score an estimate as a result.
  A missed objective alone cannot block delivery. Confirmed regressions
  always block completion. Use one recovery record when the same regression
  affects several kinds of goal with identical measurements. Give distinct
  failures different workflow names.
- Supply [status](benchmarks.md#track-progress)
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
  `assessment`, `pending`, `held`, `local`, `no-change`, `pushed`, `deployed`,
  `paused` or `rolled-back`. Use `pending` while an authorized release is still
  underway and `local` for a verified local finish or the Full Send check
  before approval. After any push, `local` is no longer accurate. A completed
  local or no-change run also requires a stop verdict and all binding
  checks applicable to that scope. For partial
  delivery or missing proof use `held` and report actions already taken
  in `release`.
- The generator validates structure and selected contradictions. It cannot
  verify measurements, review quality, authority or live state. Reconcile
  those against the evidence. Return the checked [chat summary](record.md#chat-report).
  Resolve relative links against the run folder for the host. Keep the full
  report and any proposal directly accessible.
