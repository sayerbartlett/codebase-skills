# Fleet · a private home for your coding agents

Use this setup if you work across several repositories or computers. For one
checkout, the [standalone install](../README.md#install) is enough.

Matt Pocock describes the [Home Repo pattern](https://www.aihero.dev/the-home-repo-pattern)
and gives a [video walkthrough](https://www.youtube.com/watch?v=hWe-j78vNpc).
His approach gives an agent one starting place for shared instructions and a
map of related repositories. **Fleet** is Sayer Bartlett's adaptation. This
starter adds a pinned copy of the six skills and a repeatable way to link them
into more than one coding tool.

## What goes where

```text
workspace/
├── fleet/                  your private Git repository
│   ├── AGENTS.md           shared working preferences
│   ├── CLAUDE.md           imports AGENTS.md
│   ├── repos.md            pointers to your other checkouts
│   └── codebase-skills/    pinned public Git submodule
├── web/                    separate project and Git history
└── api/                    separate project and Git history
```

The private parent records which public commit you use. Personal instructions,
project names and paths live in the parent. Keep secrets out of both. The
installer only links skills. It never changes global instruction files, Git
hooks, credentials or machine settings.

## Set up once

Pick a parent directory for your projects. Run the commands below there
with Git, Python 3 and a POSIX shell. Use a new directory for `fleet`.
If you already keep a private home repo, add the submodule there and merge
the examples manually. Keep your existing instructions.

```sh
mkdir fleet && cd fleet &&
git init -b main &&
git submodule add https://github.com/sayerbartlett/codebase-skills.git codebase-skills &&
cp codebase-skills/fleet/AGENTS.md.example AGENTS.md &&
cp codebase-skills/fleet/repos.md.example repos.md &&
printf '@AGENTS.md\n' > CLAUDE.md
```

Edit `repos.md` and `AGENTS.md`. Keep the same relative checkout layout
across machines when possible. Add only the files you intended to share
with your private remote.

```sh
git add .gitmodules codebase-skills AGENTS.md CLAUDE.md repos.md
git diff --cached
git commit -m "Start my private home repo"
```

If you use GitHub CLI and want a private backup, run this in the **parent
fleet repository**, after checking the active account and staged content.

```sh
gh repo create fleet --private --source=. --remote=origin --push
```

## Connect your tools

Choose one or both flags. Preview first. If you installed from a standalone
clone earlier, remove its links using that clone before switching.

```sh
python3 codebase-skills/install.py --codex --claude
python3 codebase-skills/install.py --codex --claude --apply
python3 codebase-skills/install.py --codex --claude --check
```

For a cross-project question, start the agent in `fleet` and let it read the
index. For example, ask “Which parts of the web app depend on the API's date
format?” Give the agent access to the relevant checkouts. For work on one
application, start in that application and run `$streamline`. If the session
needs your home instructions, point it to the private `AGENTS.md` explicitly.
Symlinking skills does not make those instructions global.

## Set up another machine

Clone the private repository with its recorded dependency, then run the
installer there. Replace the example owner with your own account.

```sh
git clone --recurse-submodules https://github.com/YOUR-ACCOUNT/fleet.git
cd fleet
python3 codebase-skills/install.py --codex --claude --apply
```

Clone your projects separately at the paths in your index. On existing
machines use `git pull --ff-only` in the private parent followed by
`git submodule update --init` and the installer's `--check` mode.

## Choose when to update

Start from a clean checkout. Fetch the public changes and inspect them
**before** changing the linked skills. Close active agent sessions first.

```sh
git -C codebase-skills fetch origin main
git -C codebase-skills diff HEAD origin/main
```

If you want that revision, record it in the private parent.

```sh
git -C codebase-skills switch --detach origin/main
python3 codebase-skills/install.py --codex --claude --check
git add codebase-skills
git commit -m "Update codebase skills"
```

Push your private parent when ready. To undo a local installation, run
`python3 codebase-skills/install.py --codex --claude --remove` before
moving or deleting the checkout. This leaves your private notes intact.
