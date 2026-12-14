# Changelog

All notable ImpactWeft changes are documented here.

## [Unreleased]

- Detect nested Node.js package manifests, lockfiles, TypeScript config files, common framework dependencies, and Wrangler markers.
- Classify declared npm dependencies and Node.js built-ins separately from local imports.
- Explain unresolved relative paths, configured aliases, and unclassified bare specifiers in Markdown and JSON reports.
- Treat JSONC configuration files as JSON in repository inventories.
- Add regression tests for nested project stack detection and import-resolution diagnostics.
- Refresh README installation guidance and keep STATUS.md aligned with the current release and validation state.
- Split PR analysis and PR commenting into separate jobs so untrusted pull-request code never runs in the job with write permissions.
- Disable persisted checkout credentials in the read-only analysis job and retain only a short-lived report artifact.
- Add public support guidance, fix the pull-request template, and correct the documented PyPI release sequence.
- Remove internal competitor, naming, product-audit, and maintainer-planning notes from the public-facing source tree.

## [0.6.0] - 2026-12-14

- Add automatic Git/project root detection, positional changed-file arguments, fuzzy suggestions, and the `iw` alias.
- Add colored Unicode terminal trees, production/test impact grouping, heuristic blast-radius tiers, and suggested pytest commands.
- Add standalone interactive SVG/HTML reports, GitHub Actions summaries/annotations, and an idempotent PR conversation comment.
- Add path, risk, HTML, and concise CLI regression tests.
- Fix HTML JavaScript newline handling and prevent generated build artifacts from polluting repository scans.
- Publish the package to PyPI using Trusted Publishing and verify a clean install of the exact published version.

## [0.5.0] - 2026-12-14

- Rename the Python package namespace to `impactweft` and remove the legacy `repomind` alias.
- Add token-based JavaScript/TypeScript import discovery and common tsconfig/jsconfig alias resolution.
- Add tests for barrel files, aliases, dynamic imports, and comment handling.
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
