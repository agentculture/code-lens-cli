# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.12.0] - 2026-06-24

### Added

- **Memory-discipline "Conventions and workflow" section in `CLAUDE.md`** — a
  per-task *recall-before / remember-after* convention (scope localized to this
  repo's nick) so the vendored `remember` / `recall` skills are actually used,
  not just present: `/recall` before non-trivial work to build on prior
  decisions instead of re-deriving them, and `/remember` when a non-obvious
  decision, constraint, fix-and-why, or hard-won gotcha surfaces. The section
  documents this repo's memory as **in-repo and public** — records resolve to
  `<repo-root>/.eidetic/memory` (committed, team- and mesh-shared). Inserted
  idempotently (skipped if already present), slotted under an existing
  "Conventions and workflow" heading when one exists, else appended.

### Changed

- **Refreshed the `remember` + `recall` wrappers from eidetic-cli 0.10.0**
  (cite-don't-import) — picks up eidetic's **project-local store default**: the
  files backend now resolves per record by visibility — PUBLIC records inside a
  git repo go to `<repo-root>/.eidetic/memory` (committed, team-shared), PRIVATE
  records (or any record outside a repo) go to `$HOME/.eidetic/memory` (never
  committed), an explicit `EIDETIC_DATA_DIR` still wins, and recall reads both
  stores and merges. Also carries the 0.9.3 hardening (interactive-stdin guard,
  `help` as a search term, SIGPIPE-safe suffix parsing). **Recipe policy
  override (the wrappers here are NOT byte-verbatim):** the injected default
  visibility is flipped from eidetic's `private` to **`public`**, so a plain
  `/remember` lands the note in `./.eidetic/memory` in this repo, kept as part
  of the repo — pass `--visibility private` to route a record to `$HOME`
  instead. `remember` drives `eidetic remember` (idempotent upsert of one JSON
  record or an NDJSON batch on stdin); `recall` drives `eidetic recall` with
  four search modes (exact / approximate / keyword / hybrid). Each `SKILL.md` is
  localized only in the illustrative `--scope <nick>` examples (Provenance keeps
  "First-party to eidetic-cli"). Runtime dep: the `eidetic` CLI on PATH (else a
  local eidetic-cli checkout with `uv`) — **`eidetic >= 0.10.0`** for the
  in-repo routing; on an older CLI the public records still work but are stored
  in `$HOME/.eidetic/memory` instead of in-repo. Propagated by rollout-cli's
  `eidetic-memory` recipe.

## [0.11.0] - 2026-06-23

### Added

- **Vendored the `remember` + `recall` memory skills from eidetic-cli**
  (cite-don't-import) — the write/read halves of eidetic's shared
  `~/.eidetic/memory` surface, so this agent (Claude and its colleague backend)
  can persist facts across sessions and recall them later, sharing one store.
  `remember` drives `eidetic remember` (idempotent upsert of one JSON record or
  an NDJSON batch on stdin, dedup by id + content hash); `recall` drives
  `eidetic recall` with four search modes — exact / approximate / keyword /
  hybrid — each hit carrying text, full provenance metadata, a relevance score,
  and a freshness signal. The `.sh` wrappers are byte-verbatim from eidetic-cli
  (their first-party origin); each `SKILL.md` is localized only in the
  illustrative `--scope <nick>` examples (Provenance keeps "First-party to
  eidetic-cli"). Both default to this agent's PRIVATE scope, reading the suffix
  from `culture.yaml`. Runtime dep: the `eidetic` CLI on PATH (else a local
  eidetic-cli checkout with `uv`). Propagated by rollout-cli's `eidetic-memory`
  recipe.

## [0.10.0] - 2026-05-17

First release published from `agentculture/code-lens-cli`. Picks up the
version line above antoine's last dual-publish (`0.9.2`) so PyPI accepts
this distribution as the new canonical home — antoine's dual-publish to
`code-lens-cli` was turned off in antoine PR #24.

### Added

- `code_lens.lookup` engine ported from `antoine.lookup`: `classify`, `grep_with_context`, `recent_with_outline`, AST scope resolver.
- `code_lens.repo` engine ported from `antoine.repo`: `profile_shallow` / `profile_deep`, `connections.walk`, `graph.build_graph`, renderers.
- `code-lens` CLI with verbs `classify` / `grep` / `recent` / `profile` plus the sibling-pattern stubs `learn` / `explain` / `whoami`.
- Five vendored AgentCulture baseline skills under `.claude/skills/`: `cicd`, `communicate`, `run-tests`, `sonarclaude`, `version-bump`.
- Two vendored result-side skills: `code-lookup` (`classify` / `grep` / `recent` wrappers) and `repo-map` (`profile` / `connections` / `graph` wrappers). Both invoke `code_lens` directly.
- `culture.yaml` with `suffix: code-lens-cli`; `.markdownlint-cli2.yaml`; `.flake8`; `.claude/skills.local.yaml.example`.
- CI: `tests.yml` (pytest + coverage + SonarCloud + version-check), `publish.yml` (TestPyPI on PR via OIDC, PyPI on main push), `security-checks.yml` (weekly bandit + pylint).
- `sonar-project.properties` keyed to `agentculture_code-lens-cli`.

### Fixed

- `code_lens.cli._dispatch` wraps unexpected exceptions with `EXIT_INTERNAL` (kind=`bug`, with `reason`) instead of `EXIT_USER_ERROR` — matches the policy in `code_lens/repo/__main__.py` and the contract in `_errors.py` (Qodo PR #4 bug 3).
- `code_lens.repo.graph._safe_profile` and `code_lens.repo.connections._profile_node` call `profile_shallow(basic=True)` — workspace mapping stays offline by default (Qodo PR #4 bug 4).
- Tightened `_WORKFLOW_NAME_RE` and the `_summarize_on_block` regexes in `code_lens.repo.profile` to use `[ \t]` / `[^\r\n]` character classes that can't backtrack across newlines (SonarCloud `python:S5852`).

[0.10.0]: https://github.com/agentculture/code-lens-cli/releases/tag/v0.10.0
