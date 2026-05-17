# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.1.1] - 2026-05-17

### Fixed

- EXIT_INTERNAL exit code in cli/__init__.py unexpected-exception wrapper (was EXIT_USER_ERROR; Qodo PR#4 bug 3).
- code_lens.repo.graph and code_lens.repo.connections now call profile_shallow(basic=True) — workspace mapping stays offline (Qodo PR#4 bug 4).
- Tighten two regexes in code_lens.repo.profile (workflow name + on-block) to remove the lazy/nested-quantifier backtracking patterns Sonar flagged (S5852).

## [0.1.0] - 2026-05-17

Initial release — bootstrap as an AgentCulture sibling and receive the
`code-lookup` + `repo-map` handover from `agentculture/antoine`.

### Added

- `code_lens.lookup` engine ported from `antoine.lookup`: `classify`, `grep_with_context`, `recent_with_outline`, AST scope resolver.
- `code_lens.repo` engine ported from `antoine.repo`: `profile_shallow` / `profile_deep`, `connections.walk`, `graph.build_graph`, renderers.
- `code-lens` CLI with verbs `classify` / `grep` / `recent` / `profile` plus the sibling-pattern stubs `learn` / `explain` / `whoami`.
- Five vendored AgentCulture baseline skills under `.claude/skills/`: `cicd`, `communicate`, `run-tests`, `sonarclaude`, `version-bump`.
- Two vendored result-side skills: `code-lookup` (`classify` / `grep` / `recent` wrappers) and `repo-map` (`profile` / `connections` / `graph` wrappers). Both invoke `code_lens` directly.
- `culture.yaml` with `suffix: code-lens-cli`; `.markdownlint-cli2.yaml`; `.flake8`; `.claude/skills.local.yaml.example`.
- CI: `tests.yml` (pytest + coverage + SonarCloud + version-check), `publish.yml` (TestPyPI on PR via OIDC, PyPI on main push), `security-checks.yml` (weekly bandit + pylint).
- `sonar-project.properties` keyed to `agentculture_code-lens-cli`.

[0.1.0]: https://github.com/agentculture/code-lens-cli/releases/tag/v0.1.0
