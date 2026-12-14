# RepoMind Status

## Goal

A local-first dependency impact engine that explains supported change paths with static-import evidence.

## v0.3.0 checklist

- [x] Bounded local scanner and stack detection
- [x] Python AST import extraction
- [x] Conservative Python module/package resolution
- [x] JS/TS relative import extraction and resolution
- [x] Source-line and resolver provenance on dependency edges
- [x] Direct/transitive impact with evidence chains
- [x] Git changed-path discovery for staged, unstaged, deleted, and untracked files
- [x] Base-ref comparison
- [x] Graphviz DOT export
- [x] JSON and Markdown reports
- [x] Codex and Claude Code Skill updates
- [x] CLI version flag
- [x] Package version synchronized to 0.3.0
- [x] Release automation gated on successful tests
- [x] 27 local unit and CLI tests pass
- [x] Local compileall and CLI version smoke checks
- [x] SVG XML validation
- [x] GitHub Actions Python 3.10, 3.11, and 3.12 matrix passed
- [x] Package installation and installed CLI smoke test passed
- [x] GitHub Release v0.3.0 published

## Release

- Release: https://github.com/timatym1/RepoMind/releases/tag/v0.3.0
- Tag: v0.3.0
- Release commit: `2bf32efe7101e023ef868d90f09045d75204c10c`
- Tests workflow: https://github.com/timatym1/RepoMind/actions/runs/49259671287
- Release workflow: https://github.com/timatym1/RepoMind/actions/runs/49259739106

## Current limitations

- Python resolution covers scanned regular packages and modules; namespace packages and runtime path mutation are not resolved.
- JS/TS import extraction is regex-based, not a full parser.
- Dynamic imports, aliases, TypeScript path mappings, and framework-specific resolution may be missed.
- Deleted or unscanned changed files are shown, but dependencies into deleted modules cannot be fully reconstructed.
- Impact paths represent static imports, not runtime execution proof.
- No vulnerability detection, secret scanning, or calibrated risk scoring is implemented.
- Actual Codex Skill discovery and Claude Code Skill discovery have not been validated.

## GitHub repository audit

- Repository remains private.
- Default branch: main; one branch; branch protection is not enabled.
- Stars: 0; open issues: 0; open pull requests: 0.
- Repository description and GitHub topics are still unset.
- MIT license is present.
- Repository and package name remain RepoMind pending brand approval.

## Next steps

1. Decide whether to adopt ImpactWeft as the public product name.
2. Add GitHub repository description and topics before making the repository public.
3. Validate Skill discovery in real Codex and Claude Code installations.
4. Add test-to-source mapping only after building a measurable evaluation set.
