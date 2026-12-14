# RepoMind Status

## Goal
Local-first, evidence-backed codebase intelligence for AI coding agents, centered on deterministic change impact.

## Checklist
- [x] Bounded local repository scanner
- [x] Language and common stack detection
- [x] Python import extraction using AST
- [x] Heuristic JS/TS import extraction
- [x] Simple relative JS/TS import resolution
- [x] JSON and Markdown reports
- [x] Codex and Claude Code Skill instruction files
- [x] GitHub Actions matrix for Python 3.10, 3.11, and 3.12
- [x] Deterministic direct/transitive change-impact engine
- [x] CLI `--changed` support with repeated paths
- [x] Reject unknown changed paths
- [x] Report impact evidence scope and limitations
- [ ] Run the complete test suite against the latest commit
- [ ] Verify latest GitHub Actions run
- [ ] Resolve Python imports to local modules
- [ ] Export dependency graph as DOT
- [ ] Add Git diff path discovery
- [ ] Validate real Codex Skill discovery
- [ ] Validate real Claude Code Skill discovery
- [ ] Decide final product name before public launch

## Current limitations
- Python imports are extracted but not resolved to local files.
- JS/TS extraction is regex-based, not a full parser.
- Aliases, TS path mappings, dynamic imports, monorepo boundaries, runtime calls, and reflection may be missed.
- Change impact only traverses resolved static import edges.
- Affected files are review candidates, not confirmed defects.
- No vulnerability detection or secret scanning is implemented.
- Actual Skill discovery in Codex and Claude Code has not been validated.

## Verification
The latest code and documentation changes are committed to GitHub. Fresh local and CI verification is still required before calling this iteration complete.

## Next step
Run the full test suite and verify the GitHub Actions matrix for the latest commit.
