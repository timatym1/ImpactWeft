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
- [x] Release automation gated on successful tests
- [x] 27 local unit and CLI tests pass
- [x] Local compileall and CLI version smoke checks
- [x] SVG XML validation
- [ ] Verify GitHub Actions matrix on the release commit
- [ ] Verify GitHub Release v0.3.0 was created
- [ ] Verify package installation smoke test on CI
- [ ] Validate actual Codex Skill discovery
- [ ] Validate actual Claude Code Skill discovery
- [ ] Select and clear a final product name before public branding

## Current limitations

- Python resolution covers scanned regular packages and modules; namespace packages and runtime path mutation are not resolved.
- JS/TS import extraction is regex-based, not a full parser.
- Dynamic imports, aliases, TypeScript path mappings, and framework-specific resolution may be missed.
- Deleted or unscanned changed files are shown, but dependencies into deleted modules cannot be fully reconstructed.
- Impact paths represent static imports, not runtime execution proof.
- No vulnerability detection, secret scanning, or calibrated risk scoring is implemented.

## Local verification

- python -m unittest discover -s tests -v: 27 tests passed.
- python -m compileall -q repomind: passed.
- python -m repomind --version: passed.
- assets/banner.svg: valid XML.

## GitHub verification

Release commit CI is pending. Previous run identified a version mismatch because the package version bump was not yet included; v0.3.0 metadata is synchronized in this release commit.

## Next step

Confirm the release commit passes the Python matrix and package smoke test, then verify the automated GitHub Release and record its exact URL.
