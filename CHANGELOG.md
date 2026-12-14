# Changelog

All notable ImpactWeft changes are documented here.

## [Unreleased]

- Document private vulnerability reporting and the scanner's security boundaries.
- Show real depth-two Flask impact paths and assert direct/transitive results in CI.
- Add a tested TypeScript path-alias and barrel-file CLI example.
- Update the banner to show the four direct dependents and representative transitive dependents.
- Remove duplicate README hero text and use a repository-local changed-file example.

## [Unreleased]

- Print a concise dependency-impact summary to stdout by default; report files are optional via `--output`.
- Sharpen the README around downstream impact and add a verified Flask dependency excerpt.
- Update the banner with real Flask source/dependent file names.

## [0.5.0] - 2026-12-14

- Rename the Python package namespace to `impactweft` and remove the legacy `repomind` alias.
- Add token-based JavaScript/TypeScript import discovery and common tsconfig/jsconfig alias resolution.
- Add tests for barrel files, aliases, dynamic imports, and comment handling.
- Publish the package to PyPI using the configured publishing workflow.
- Add a CI-recorded real terminal demo and refresh the README visuals.

## [0.4.1] - 2026-12-14

- Complete ImpactWeft brand migration.
- Add the primary `impactweft` CLI and preserve the legacy `repomind` alias.
- Rename generated reports and agent Skill folders.
- Refresh documentation, banner, security policy, and contribution templates.

## [0.4.0] - 2026-12-14

- Interim package metadata rename to `impactweft`.
- Superseded by v0.4.1, which completes the CLI and documentation migration.

## [0.3.0] - 2026-12-14

- Add package-aware Python dependency resolution.
- Add source-line provenance and impact evidence chains.
- Add Git changed-path discovery, base-ref comparison, and Graphviz DOT export.
- Add JSON and Markdown reports and Codex/Claude Code workflows.
