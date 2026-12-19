# Independent reviewers

Use this for both plan advice and code review. Pick reviewers by the question
and available budget. Preserve the user's reviewer choices and restrictions.

## Selection

1. Honor named reviewers, including multiple names, and any effort preference.
   Resolve the newest matching model from the live catalog unless a version
   was specified. Named requests take priority over defaults and fallbacks.
   If unavailable, report the gap and use only other requested reviewers
   unless the user allows substitution. Hold explicitly required reviews
   until completed or waived. A preference like “if available” is optional.
2. For an Astra or other OpenAI driver, prefer Claude Fable for behavioral
   risk and Opus for architecture. If one is unavailable, give the other the
   necessary questions in one brief. For a Claude driver, prefer Astra as
   the outside perspective. Sol is available on request or as a fallback.
3. Reserve Neon for explicit requests or an exceptional unresolved high-impact
   dispute where a third family adds value. Use the Antigravity Gemini Neon
   reviewer in T3, excluding orchestrators. Never require Neon by default.
4. If automatic selection cannot find a preferred provider, use a fresh
   independent native reviewer when allowed, even in the same family.
   Disclose the fallback.
   A separate session matters. A driver checking its own diff is self-review.
   If no independent reviewer can run, record the gap. Continue analysis and
   safe local verification. For required reviews, hold the affected checkpoint
   or release until reviewed or explicitly waived. Ask only if blocked.
   Optional advice can be skipped. Report unmet named requests.

## Limit access before dispatch

For advice, discovery and review, define the authorized evidence first.
When the checkout is authorized for reading, let reviewers trace callers,
writers and controls independently within scope, including working changes.
Prefer scoped read-only tools. Record ordinary checkout access as
unconfined. A new session, read-only mode or a prompt cannot isolate reads.

When instructions, permissions or sensitive data exclude material, use a
technically confined view or supply a frozen, redacted packet to a tool-free
reviewer. A restricted reader confines the reviewer only if no other read
path exists. Check host capabilities and test exclusions with a harmless
sentinel. A voluntary restriction is instruction-only. Include necessary
rules, callers, controls, evidence and the full authorized diff for code
review. Withhold excluded data, paths and hashes. No out-of-scope reads,
searches, metadata checks or hashing. No blanket copy or permission changes.

Record actual limits. Route requests for missing context through the driver.
If necessary context or confinement is unavailable, or scope is breached,
stop that assignment. Discard compromised advice, disclose the gap and
replace safely within budget or hold the affected required checkpoint.

## Dispatch

Use only supported tools, authorized providers and the minimum necessary
context. Redact secrets and personal data. Never start a paid API, install a
provider, change accounts or export a repository to obtain a review.

In T3, call `orchestrator_capabilities`. Check `inheritedModel` and
`inheritedProviderInstanceId`. Select a live provider, model and advertised
options (high effort for consequential work). Use `delegate_task` with
`role: "review"`, `mode: "async"` and that `target`. Leave isolation unset for an
authorized current checkout. A worktree omits uncommitted edits and cannot
confine reads. Use a fresh `clientRequestId` per assignment.
Save the task ID and verify the returned provider, model and settings.
Use completion notifications, yielding if the host requires it. Never use
`childThreadId` as a messaging target. For a confirmed failure or empty
response, cancel any still-running attempt with `task_cancel` if available
and retry once. A timeout or empty response is never approval.

Elsewhere use the available native reviewer mechanism (e.g. Claude Code
Agent or Codex subagents) within host permissions. Do not invent tools,
model IDs, cross-provider access or successful results.

Each assignment is read-only, with no edits, commits, deployment, messaging
or subagents. Give a self-contained brief and a stable snapshot. Freeze
scoped edits until results arrive. Record actual outcomes using the
[project record](memory.md).
