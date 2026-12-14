# ImpactWeft Status

## Goal

A local-first dependency impact engine that explains supported change paths with static-import evidence.

## v0.4.1 release

- [x] Adopt ImpactWeft as the public product and repository name.
- [x] Rename Python distribution metadata to impactweft.
- [x] Add the impactweft CLI entry point.
- [x] Preserve repomind command and Python namespace for compatibility.
- [x] Rename generated report files to impactweft-report.md and impactweft-report.json.
- [x] Refresh professional README, SVG banner, and changelog.
- [x] Rename Codex and Claude Code Skill directories and metadata.
- [x] Update competitive research, name research, product audit, plan, and release notes.
- [x] Add issue and pull-request templates.
- [x] Replace generic SECURITY.md placeholder with project-specific guidance.
- [x] Verify release code on Python 3.10, 3.11, and 3.12 CI (run 49266059015).
- [x] Publish GitHub Release v0.4.1 after successful CI: https://github.com/timatym1/ImpactWeft/releases/tag/v0.4.1

## Repository hardening

- [x] Add least-privilege read-only permissions to the test workflow.
- [x] Disable persisted checkout credentials in CI.
- [x] Add CI concurrency cancellation and a job timeout.
- [x] Keep Python 3.10, 3.11, and 3.12 test matrix with CLI smoke checks.
- [x] Build source and wheel distributions in CI, then install the wheel and smoke-test both CLI commands.
- [x] Add weekly Dependabot checks for Python and GitHub Actions dependencies.
- [x] Add Homepage, Repository, Issues, and Changelog metadata to pyproject.toml.
- [x] Confirm the latest hardening commit passes all three CI matrix jobs (run 49267016782).
- [ ] Enable branch protection or a ruleset for main and require the test workflow.
- [ ] Update the GitHub About Website field to the v0.4.1 release.

## Release history

- v0.4.1: complete brand migration; published after CI passed.
- v0.4.0: interim metadata-only package rename, superseded by v0.4.1.
- v0.4.1 release commit: `d3350e8ea776c7aac5d034e6a7c1f367302d00fe`.
- v0.4.1 release workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49265978527
- v0.3.0: https://github.com/timatym1/ImpactWeft/releases/tag/v0.3.0

## Current capabilities

- Bounded local scanner and stack detection.
- Python AST import extraction and conservative regular-package resolution.
- Heuristic JavaScript/TypeScript relative import extraction and resolution.
- Source-line and resolver provenance on dependency edges.
- Direct/transitive impact with evidence chains.
- Git changed-path discovery for staged, unstaged, deleted, and untracked files.
- Optional base-ref comparison.
- Graphviz DOT export and JSON/Markdown reports.
- Codex and Claude Code Skill instructions.

## Current limitations

- Python resolution covers scanned regular packages and modules; namespace packages and runtime path mutation are not resolved.
- JS/TS import extraction is regex-based, not a full parser.
- Dynamic imports, aliases, TypeScript path mappings, and framework-specific resolution may be missed.
- Deleted or unscanned changed files are shown, but dependencies into deleted modules cannot be fully reconstructed.
- Impact paths represent static imports, not runtime execution proof.
- No vulnerability detection, secret scanning, call graph, test mapping, or calibrated risk scoring is implemented.
- Actual Codex Skill discovery and Claude Code Skill discovery have not been validated.
- PyPI publication and package-name availability have not been verified.

## GitHub repository audit

- Repository: https://github.com/timatym1/ImpactWeft
- Visibility: private.
- Default branch: main.
- Repository description and topics are configured.
- GitHub Website still points to the v0.3.0 release; update it to https://github.com/timatym1/ImpactWeft/releases/tag/v0.4.1.
- Branch protection is not enabled at last audit.
- MIT license is present.
- Python distribution name is impactweft; Python module namespace repomind is retained for compatibility.

## Next steps

1. [x] Verify the latest CI run after workflow hardening: https://github.com/timatym1/ImpactWeft/actions/runs/49267016782.
2. Configure branch protection or a ruleset for main with the test workflow required.
3. Update the repository Website field in GitHub About settings.
4. Validate Skill discovery in real Codex and Claude Code installations.
5. Run a clean-install and package metadata review, check PyPI name availability, then decide whether to publish.
6. Add test-to-source mapping only after building a measurable evaluation set.
