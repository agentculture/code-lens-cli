# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.10.1] - 2026-05-31

### Added

### Changed

### Fixed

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
