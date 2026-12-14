# RepoMind Status

## Goal
Build a local-first repository intelligence Skill compatible with Codex and Claude Code.

## Checklist
- [x] Define v0.1 scope and architecture
- [x] Add Python package and CLI
- [x] Implement bounded repository scanner
- [x] Detect common languages and stack markers
- [x] Extract Python imports using AST
- [x] Extract heuristic JS/TS imports
- [x] Resolve simple relative JS/TS imports
- [x] Generate JSON and Markdown reports
- [x] Add Codex Skill manifest
- [x] Add Claude Code Skill manifest
- [x] Add README, plan, MIT license, and SVG banner
- [x] Add unit and CLI integration tests
- [ ] Run tests from a clean Python 3.10+ install
- [ ] Validate actual Skill discovery in Codex
- [ ] Validate actual Skill discovery in Claude Code
- [ ] Add dependency graph export
- [ ] Publish a tagged v0.1 release

## Known limitations
- Python imports are extracted but not resolved to local files.
- JS/TS extraction is regex-based, not a full parser.
- Dynamic imports, aliases, TS path mappings, and monorepo boundaries may be missed.
- No vulnerability detection or secret scanning is implemented.
- GitHub publication does not prove platform-specific Skill discovery.

## Verification
The local package test results must be recorded only after running the test suite against the current commit. GitHub-side file presence and runtime installation are separate checks.

## Next step
Run tests on the pushed commit, inspect all uploaded files, and verify Skill loading in both target agents.
