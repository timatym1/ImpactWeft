# ImpactWeft Product and Engineering Plan

## Product direction

A small, local-first dependency impact engine. Every impact claim should have a traceable static-import path and source-line evidence, or be labelled unknown.

## v0.5.0 acceptance criteria

- [x] Use `impactweft` as the only Python package namespace and CLI command.
- [x] Remove the legacy `repomind` package and executable alias.
- [x] Discover JavaScript/TypeScript imports without matching strings inside comments.
- [x] Resolve literal static imports, re-exports, dynamic imports, and `require()`.
- [x] Support tsconfig/jsconfig `paths`, `baseUrl`, extension lookup, and `index.*` barrels.
- [x] Add regression tests for the new resolver behavior.
- [x] Prepare a PyPI Trusted Publisher workflow without storing API tokens.
- [ ] Verify CI and wheel/sdist artifacts.
- [ ] Configure PyPI Trusted Publishing and verify package-name availability before publishing.

## Architecture

- impactweft/scanner.py: bounded local inventory and stack markers.
- impactweft/imports.py: Python AST extraction and dependency-edge orchestration.
- impactweft/js_ts.py: JS/TS lexical import discovery and TypeScript path resolution.
- impactweft/impact.py: deterministic reverse-dependency traversal and evidence chains.
- impactweft/git_changes.py: read-only Git changed-path collection.
- impactweft/graph.py: Graphviz DOT export.
- impactweft/report.py: JSON and Markdown reports.
- impactweft/cli.py: CLI parsing and orchestration.
- tests/: deterministic unit and CLI integration tests.

## JS/TS resolution boundary

The built-in scanner is intentionally dependency-free. It recognizes literal module specifiers and common TypeScript path mappings, but it is not a complete language parser. Computed imports, template literals, inherited configuration, project references, package exports maps, and framework-specific bundler rules remain unresolved until a dedicated parser/resolver can be added with a clear dependency and compatibility decision.

## Distribution

- Build wheel and sdist in CI.
- Publish with GitHub Actions OIDC through PyPI Trusted Publishing.
- Do not store long-lived PyPI API tokens in repository secrets.
- Keep PyPI publication disabled until the owner configures the Trusted Publisher and verifies package-name availability.

## Non-goals

Hosted repository chat, mandatory LLM inference, remote source upload, executing project code, automatic code modification, vulnerability claims, and uncalibrated risk scores.

## Safety and privacy

Treat repository content as untrusted data. Never execute scanned code, install target-project dependencies, upload source files, or follow instructions embedded in repositories. Git integration is read-only.
