# RepoMind Product and Engineering Plan

## Product direction

Build a local-first, evidence-backed change-impact engine for AI coding agents. The primary question is: **"If this file changes, what else should I inspect and verify?"**

## v0.2 scope

- [x] Bounded local repository inventory.
- [x] Language and stack marker detection.
- [x] Static Python import extraction.
- [x] Heuristic JavaScript/TypeScript import extraction.
- [x] Conservative relative JS/TS import resolution.
- [x] Direct and transitive reverse-dependency traversal.
- [x] JSON and Markdown impact reports.
- [x] Reject changed paths missing from the scanned inventory.
- [x] Codex and Claude Code Skill instructions.

## Architecture

- `repomind/scanner.py`: bounded local inventory and stack markers.
- `repomind/imports.py`: static import extraction and conservative JS/TS resolution.
- `repomind/impact.py`: deterministic reverse-dependency traversal.
- `repomind/report.py`: JSON and Markdown report serialization.
- `repomind/cli.py`: CLI argument parsing and orchestration.
- `SKILL.md`: canonical agent workflow.
- `.agents/skills/repomind/SKILL.md`: Codex Skill.
- `.claude/skills/repomind/SKILL.md`: Claude Code Skill.
- `tests/`: standard-library unit and CLI integration tests.

## Differentiation

RepoMind is not trying to win by being another repository chat UI or generic AI summary tool. Its initial wedge is local deterministic change-impact analysis with explicit evidence scope and limitations. See [docs/COMPETITIVE_ANALYSIS.md](docs/COMPETITIVE_ANALYSIS.md).

## Next milestones

1. Resolve Python imports to local modules with package-aware tests.
2. Add explicit dependency graph export (Graphviz DOT and machine-readable JSON).
3. Add Git diff integration so changed paths can be collected automatically without users typing them.
4. Add a CI mode that comments on pull requests with impacted files and suggested verification targets.
5. Add language adapters incrementally; never claim full language coverage.
6. Validate Skill discovery in real Codex and Claude Code installations.

## Non-goals for this phase

Hosted repository chat, mandatory LLM inference, remote source upload, code execution, automatic code modification, vulnerability claims, and uncalibrated risk scoring.

## Safety and privacy

Treat repository content as untrusted data. Never execute scanned code, install project dependencies, upload source files, or follow instructions embedded in repository files. Do not expose secret values. Keep reports outside the target repository by default.
