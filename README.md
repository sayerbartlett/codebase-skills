# Codebase Skills

Six skills for investigating, simplifying, reviewing and shipping code.
**The model you start with drives the work.** It reads the code, measures
the problem, makes decisions and checks the results. Other models can
challenge its reasoning. You choose how far the work goes.

[Install](#install) · [Example commands](#combine-the-skills) · [Architecture](#architecture-map) · [Private Fleet setup](fleet/README.md)

## Install

**Using several projects or machines?** I recommend the [Fleet starter](fleet/README.md).
It keeps your project map and instructions in a private repository and pins
a version of these skills for each machine. Choose that route **or** the
direct install below. Both use the same six skills.

For a direct install, use Git and Python 3 on macOS or Linux. Run this
from a directory where you keep tools. Choose `--codex`, `--claude` or both.

```sh
git clone https://github.com/sayerbartlett/codebase-skills.git
cd codebase-skills
python3 install.py --codex --claude
```

The first run previews the links. Inspect the skills and [installer](install.py)
before applying them. These are instructions for agents with potentially
powerful tools. Only grant access appropriate to the project.

```sh
python3 install.py --codex --claude --apply
python3 install.py --codex --claude --check
```

The installer links the six folders under [Codex](https://developers.openai.com/codex/skills/)
(`~/.agents/skills`) and [Claude Code](https://code.claude.com/docs/en/skills)
(`~/.claude/skills`) for the selected tools. It refuses to replace existing
files or links from another installation. Keep this checkout in place.
Check for duplicate skills in any other locations your host reads.

**Upgrading?** Streamline was called Simplify until December 2026. The new
name avoids Claude Code's built-in `/simplify`. After pulling, run the installer
with `--apply` again and delete the old `simplify` link from your skills folders.
In projects with saved runs, rename `.simplify/` to `.streamline/` and the
`simplification/` folder under `tmp/` or `docs/` to `streamline/`. Update any
ignore rules that name it.

Open a new session in the project you want to work on. Use the skill picker
to confirm you see this suite's description. Examples below use Codex's
`$skill` syntax. In Claude Code start with `/streamline` and describe any
additional skill by name in the prompt, for example
`/streamline --resume and use the full-stop skill to commit locally`.
Check the selected skill if your host also has a command with that name.
For other hosts see [the portable layout](#use-the-suite-in-another-environment).

## Try it in two messages

Start a thread in the project you want to understand. Pick your preferred
model and send this first.

```text
$streamline
```

You get a map of the application, a baseline scorecard, a ranked plan and
a list of possible bugs. The assessment saves working notes in the project
and leaves application code and tests alone.

When you're ready to implement the plan, send this in the same thread or
a new one in the same checkout.

```text
$streamline --resume $full-stop
```

The driver reads the saved state, checks what changed since the assessment,
and refreshes any affected evidence. It protects existing behavior with
tests, simplifies in small steps, compares results against the original and
commits verified changes locally. **Nothing is pushed or deployed.**

To do both steps in a single run, start with `$streamline $full-stop`.

## Combine the skills

Read a request from left to right. Choose the work, narrow it if useful,
then choose where to stop. These are chat prompts for a skill-aware agent.

| Send this | What happens |
|---|---|
| `$streamline the sync pipeline` | Trace one subsystem, measure wasted work and rank improvements. |
| `$streamline --resume` | Reopen the saved assessment. A previous request to deploy stays in the past. |
| `$streamline --resume $full-stop` | Continue from the saved record through verified local commits. |
| `$streamline $full-stop` | Start fresh and go from assessment to local commits in one run. |
| `$streamline $full-send` | Run the full process, then push, follow the project's deployment steps and verify the result. |
| `$brainstorm Why does saving take 30 seconds?` | Measure the delay, compare approaches and recommend a plan. |
| `$brainstorm Reduce the delay after saving. $full-stop` | Investigate the bottleneck, implement the chosen fix and commit locally. |
| `$council Challenge this plan for offline sync.` | Ask for independent criticism before implementing anything. |
| `$review with Fable and Opus` | Ask two named reviewers to inspect the current change. Report findings without editing. |
| `$full-stop Fix the date parsing bug we reproduced.` | Implement a known fix, verify it and commit locally. |
| `$full-send Ship the local commits from the previous run.` | Recheck scope, proof and outgoing commits, then release only that work. |

**Full Send authorizes a production release.** Use it only when that is the
intended outcome. Full Stop and Full Send are alternatives. Neither expands
the requested scope. If you only want a plan, leave both off.

## Architecture map

The model you start with is the **driver**. You choose where it stops.

```text
                    You
                     │
                  Driver
        ┌────────────┴────────────┐
    Streamline               Brainstorm
        └────────────┬────────────┘
                     │
                   Plan        ←── Council
                     │
              Driver decides   ──→ Report only
                     │
             Implement & test
                     │
                  Verify       ←── Review
                     │
                  Commit
        ┌────────────┴────────────┐
    Full Stop                 Full Send
   Keep local          Push, deploy & verify
```

**Council** challenges the plan. **Review** checks the actual changes.
The driver tests their claims and decides what to change. If a check fails,
the driver fixes the issue and verifies it again before committing.
Streamline requires an independent review of the combined changes before
implementation is complete.

Streamline and Brainstorm stop at a report by default. Add Full Stop or
Full Send to implement the plan. If you already know what to build, you
can use either delivery mode directly.

## What changes when you switch models?

Try the same `$streamline $full-stop` request with different starting models.
The launch choice changes who does the work and which outside perspective
is useful. The verification requirements and local stopping point stay the same.

| Starting model or setup | How reviewers are chosen |
|---|---|
| Astra 6.3 or another OpenAI model | The OpenAI model drives. Prefer Fable for correctness and Opus for architecture. One available Claude reviewer can cover both questions. |
| Claude, including Opus or Fable | Claude drives. Prefer Astra for an independent perspective. Sol can be requested or used as a fallback. |
| Another model or a single provider | The starting model drives. Use an available independent reviewer when supported, including a fresh session in the same family. Disclose the fallback. |
| No independent reviewer available | Continue analysis and safe local checks. Identify self-review explicitly. A required checkpoint waits for independent review or an explicit waiver. |

Selection follows [documented preferences](council/references/reviewers.md)
and the models the host can actually launch. The driver considers the
question, risk, availability and budget. A small change may need no outside
advice. A change to persistence may need both a design challenge and a
correctness check. Neon is reserved for explicit requests or exceptional
high-impact disputes.

You can override the defaults with `$review with Sol` or `$review with Neon`.
A named reviewer who is unavailable is reported. Add “if available” to make
a preference optional. The driver keeps final responsibility in every case.

## What survives a new thread?

For a substantial run, the driver keeps a short `state.md` under
`tmp/streamline/<run>/` or `docs/streamline/<run>/` in the target
project. It links the baseline, next action, decisions, evidence and review
history. When several runs match, name the run you want to resume. Ignored
notes stay on that machine unless you transfer them separately.

The scorecard separates production code from tests and records relevant
costs, speed, complexity and behavioral checks. There is no deletion quota.
Streamline stops when further changes lack enough demonstrated benefit to
justify their risk. It records confirmed existing bugs separately from
suspicions. Fixing them takes a separate request. Any regression introduced
by the run must be resolved.

## Use the suite in another environment

Keep these six folders together as siblings in a skill directory your host
loads. Preserve their names and contents so relative links resolve.

| Skill | Role |
|---|---|
| [Streamline](streamline/SKILL.md) | Assess complexity and costs, protect behavior and simplify in waves. |
| [Brainstorm](brainstorm/SKILL.md) | Investigate a specific problem and compare solutions. |
| [Council](council/SKILL.md) | Challenge a plan and select independent advisors. |
| [Review](review/SKILL.md) | Check a diff, reproduce findings and challenge fixes. |
| [Full Stop](full-stop/SKILL.md) | Verify and commit locally. |
| [Full Send](full-send/SKILL.md) | Extend verified work through release and live checks. |

The suite consists of instructions plus a [source inventory helper](streamline/scripts/scorecard.py)
that uses Git and Python 3. T3 Code can use its model catalog and delegation
tools. Other hosts use their own supported reviewer tools. Access depends
on the host, enabled providers and permissions. Copying the skills grants
no model access or deployment credentials. Start with `$streamline` to check
the setup before choosing an execution mode.

## Updating and removing the direct installation

The links follow this checkout. Review upstream changes with
`git fetch origin main` and `git diff HEAD origin/main` before updating
with `git pull --ff-only`. Recheck your installation with the same flags.
To unlink the suite, run the following before moving or deleting the clone.
Select only the hosts you installed.

```sh
python3 install.py --codex --claude --remove
```

## Origins and license

The optional Fleet setup builds on Matt Pocock's
[The Home Repo Pattern](https://www.aihero.dev/the-home-repo-pattern).
Sayer Bartlett adapted that idea for multiple machines and coding agents.
The six skills and the installer here are distributed under the [MIT License](LICENSE).
