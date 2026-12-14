# Changelog

All notable ImpactWeft changes are documented here.

## [0.5.0] - Unreleased

- Rename the Python package from `repomind` to `impactweft` and remove the old CLI/module aliases.
- Replace JavaScript/TypeScript regex extraction with Tree-sitter syntax-tree parsing.
- Resolve configured tsconfig/jsconfig `baseUrl` and `paths` aliases.
- Record static re-exports so impact can flow through `index.ts` barrel files.
- Add a reproducible storefront demo and terminal-style report preview.
- Prepare PyPI Trusted Publishing; publication requires PyPI-side setup.

## [0.4.1] - 2026-12-14

- Complete ImpactWeft brand migration.
- Add the primary `impactweft` CLI and preserve the legacy `impactweft` alias.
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
