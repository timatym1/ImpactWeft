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
- [x] Normalize safe relative changed paths and reject traversal
- [x] Reject unknown changed paths
- [x] Report impact evidence scope and limitations
- [x] Competitive analysis and product positioning document
- [x] Package version synchronized to 0.2.0
- [x] Run 15 tests in the available local verification mirror
- [x] Verify GitHub Actions on Python 3.10, 3.11, and 3.12 (all passed)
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
- Local verification mirror: 15 tests passed.
- GitHub Actions run [49254637845](https://github.com/timatym1/RepoMind/actions/runs/49254637845): passed on Python 3.10, 3.11, and 3.12.
- Verified CI head commit: `69de81ff5a70f258f0cafb55ae1c278aa4877c96`.

## Next step
Resolve Python imports to local modules, then add DOT graph export and Git diff discovery.
