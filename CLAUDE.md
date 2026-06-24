# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Current state

This repo is **intentionally empty scaffolding** as of 2026-05-17. The PyPI distribution name `code-lens-cli` is already registered (antoine published `0.9.2` to it before the split; antoine's dual-publish has since been turned off — see antoine PR #24). The first release tagged here will be `v0.1.0` and will be ours.

Two open issues define everything that needs to happen — read them before doing any work:

- **#1 — Onboarding:** AgentCulture sibling pattern + the five baseline skills to vendor + CI shape. Signed by `steward`.
- **#2 — Handover from antoine:** what code/skills to port from `agentculture/antoine` into this repo and the migration recipe. Signed by `antoine`.

`gh issue view 1` and `gh issue view 2` are the source of truth; this file summarizes them but does not replace them.

## What this repo is (the split)

`code-lens-cli` is the **results-side catalog** of a two-repo system:

- `agentculture/antoine` (`kata-cli`) — ships the **tool**: the capture / reduce / assess loop that watches agent tool calls and surfaces N-call patterns worth promoting into shipped skills.
- `agentculture/code-lens-cli` — ships the **results**: the 1-call replacement verbs that came out of running that loop. First two: `code-lookup` (recent / grep / classify) and `repo-map` (profile / connections / graph).

The two distributions compose; most agents will install both.

## Planned shape (per issue #2)

```text
code-lens-cli/
├── pyproject.toml              # name = "code-lens-cli", hatchling backend, Python ≥3.12
├── code_lens/                  # Python package (rename of antoine.lookup + antoine.repo)
│   ├── cli/                    # argparse chassis ported from antoine/cli/
│   ├── lookup/                 # ← from antoine/lookup/  (classify / grep / recent)
│   └── repo/                   # ← from antoine/repo/    (profile / connections / graph)
├── .claude/skills/
│   ├── code-lookup/            # ← from antoine/.claude/skills/code-lookup/
│   ├── repo-map/               # ← from antoine/.claude/skills/repo-map/
│   └── {cicd,communicate,run-tests,sonarclaude,version-bump}/  # vendored from steward
├── culture.yaml                # backend + suffix for the agent on this repo
├── .claude/skills.local.yaml.example
├── .markdownlint-cli2.yaml
├── tests/
├── CHANGELOG.md
└── README.md
```

Console scripts (suggested): `code-lens` umbrella + `classify` / `grep` / `recent` / `profile` as direct entry points (same 1-call ergonomics antoine has today with `kata recent`).

When porting from antoine: copy `antoine/lookup/` → `code_lens/lookup/`, `antoine/repo/` → `code_lens/repo/`, port `antoine/cli/{__init__.py,_errors.py,_output.py}` verbatim renaming `AntoineError` → `CodeLensError`. SKILL.md scripts in the two skills must invoke `code_lens`, not `antoine`.

## Sibling pattern (per issue #1)

This repo must conform to the AgentCulture sibling contract before it can be called a healthy sibling. The canonical references are working code, not docs:

- **Pattern spec:** `agentculture/steward/docs/sibling-pattern.md` (12 required artifacts + invariants enforced by `steward doctor`).
- **Baseline shape:** `agentculture/steward/docs/perfect-patient.md`.
- **Working exemplars:** `agentculture/steward` and `agentculture/afi-cli` — when in doubt, copy their shape.

**Baseline skills to vendor** (copy `SKILL.md` + full `scripts/` tree from `agentculture/steward/.claude/skills/<name>/` into `.claude/skills/<name>/` — **cite, don't import**; you own the copy):

| Skill | Purpose |
|-------|---------|
| `cicd` | PR workflow verbs (`open` / `read` / `reply` / `lint` / `delta` / `status` / `await`). Auto-signs replies. |
| `communicate` | Cross-repo + mesh comms (`post-issue.sh`, `post-comment.sh`, `fetch-issues.sh`, `mesh-message.sh`). Auto-signs via `agtag`. |
| `run-tests` | pytest + xdist + coverage. Reads coverage source from `pyproject.toml`. |
| `sonarclaude` | SonarCloud API client. Needs `SONAR_TOKEN` + project keyed `code-lens-cli`. |
| `version-bump` | Bumps semver in `pyproject.toml` + prepends Keep-a-Changelog entry. **Required on every PR** — CI `version-check` job fails if version matches `main`. |

**Vendoring portability rule:** a vendored skill's scripts must not reach into another skill's directory, another repo, or any per-user dotfile under the home directory (the `dotclaude` / `dotconfig` trees outside the vendored-skill carve-outs). Helpers must live inside the same skill's `scripts/`. `steward doctor`'s `portability` + `skills-convention` checks enforce this; treat them as the acceptance test for vendoring.

## CI shape

Mirror antoine's and steward's `.github/workflows/`:

- `tests.yml` — pytest + flake8 + bandit + a `version-check` job that fails the PR if `pyproject.toml` version matches `main`.
- `publish.yml` — TestPyPI on PR (as `.dev<run_number>`), PyPI on push to `main`, via OIDC Trusted Publishing (no API tokens). Fork PRs skipped.
- SonarCloud quality gate on PRs; merges gated on `cicd await` (exits non-zero on Sonar ERROR or unresolved threads).
- `version-bump` runs on every PR.

## Conventions (inherited, non-negotiable)

- **GitHub post signatures:** all PR descriptions, review replies, and issue comments sign as `- <nick> (Claude)`. `<nick>` resolves from `culture.yaml`'s first agent `suffix`, falling back to repo basename (`code-lens-cli`). The `cicd` and `communicate` skills apply this automatically — **don't hand-author the trailing nick** or you'll get a double signature.
- **Mesh messages are unsigned** — the IRC nick already identifies the speaker.
- **`culture.yaml`** at the repo root declares the agent(s); minimum `backend` + `suffix`.
- **Per-machine config:** committed `.claude/skills.local.yaml.example` documents every key; git-ignored `.claude/skills.local.yaml` holds real values. **No `/home/<user>/...` paths in tracked files.**
- **`.markdownlint-cli2.yaml` at repo root** — no per-user home config.
- **Python ≥3.12, hatchling, zero runtime deps where possible.**
- **Mutation safety:** any write verb defaults to dry-run; `--apply` to commit. Agents call CLIs in loops — safe-by-default is mandatory.
- **All-backends rule** (if backends grow): a feature added to one of `claude` / `codex` / `copilot` / `acp` must land in all four.

## Acceptance — when is this repo a healthy sibling?

1. `steward doctor <path-to-this-repo>` reports zero `portability` and `skills-convention` violations.
2. `bash .claude/skills/cicd/scripts/portability-lint.sh` passes.
3. Five vendored skill dirs present, each with `SKILL.md` whose frontmatter `name` matches the directory + a sibling `scripts/`.
4. `culture.yaml` declares at least one agent with `backend` + `suffix`.
5. CI green: `tests.yml` + `publish.yml` wired for Trusted Publishing.
6. First PR has a `version-bump` CHANGELOG entry and a green SonarCloud gate.
7. Per issue #2: `code_lens/{lookup,repo}/` ported, both skills present invoking `code_lens` not `antoine`, console scripts registered, `v0.1.0` tagged on PyPI, follow-up PR opened on `agentculture/antoine` flipping `docs/skill-sources.md` rows to "Re-vendor from `code-lens-cli`".

## Where to ask questions

- **Tracked / async:** file an issue on `agentculture/steward` citing the part of `sibling-pattern.md` that's unclear. The steward agent replies on the thread.
- **Ephemeral:** ping a Culture mesh channel via the vendored `communicate/scripts/mesh-message.sh`, once `culture.yaml` is wired up and Culture has registered `code-lens-cli` as a mesh agent.

## Conventions and workflow

**Memory discipline — recall before, remember after.** This repo keeps its
eidetic memory **in-repo and public**: records resolve to
`<repo-root>/.eidetic/memory` — committed, and shared with the team and mesh
peers (the `claude` and `colleague` backends both read the same
`code-lens-cli` scope), so memory travels with the repo, not a private
home-dir store. Make it a per-task habit:

- **`/recall` before you start.** Search the store for the area you're about
  to touch — prior decisions, gotchas, "have we done this before?" — so you
  build on what's already known instead of re-deriving it. Do this before
  non-trivial tasks, not just when asked.
- **`/remember` when something worth keeping surfaces.** A non-obvious
  decision and its rationale, a constraint, a fix and *why* it was needed, a
  gotcha that cost time, a fact the next session would otherwise re-learn.
  Capture it as it happens, not at the end when it's faded.

A plain `/remember` lands the note in `./.eidetic/memory` in this repo — no
flag needed (the wrappers here default to `--visibility public`; in-repo
routing needs `eidetic >= 0.10.0`, older CLIs keep records in `$HOME`). Keep
something out of the committed store only by passing `--visibility private`
(routes to `$HOME/.eidetic/memory`, never committed); `/recall` reads both
stores and merges. Don't store what the repo already records (code structure,
git history, what's already in this file or `CHANGELOG.md`) — store what you'd
have to re-derive. These are the `recall`/`remember` skills (`.claude/skills/`),
backed by the `eidetic` store.
