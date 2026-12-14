# ImpactWeft Status

## Product goal

Local-first dependency impact analysis that explains supported change paths with inspectable static-import evidence.

## Current implementation

- [x] Python package namespace, distribution, and CLI use `impactweft`.
- [x] CLI provides concise terminal output and optional Markdown/JSON reports.
- [x] Python AST and token-based JavaScript/TypeScript import discovery.
- [x] Git changed-path discovery, source-line evidence chains, and Graphviz DOT output.
- [x] Nearest Git/project root detection, safe path normalization, positional changed-file paths, basename matching, fuzzy suggestions, and the `iw` alias.
- [x] ANSI/Unicode terminal trees with plain-text fallback for non-TTY output.
- [x] Production/test dependent separation, documented blast-radius heuristics, and suggested pytest commands.
- [x] Standalone HTML/SVG report with interactive node details and keyboard activation.
- [x] GitHub Actions summaries, annotations, downloadable reports, and same-repository PR comments.
- [x] Nested Node.js package and framework stack detection from package manifests.
- [x] JSONC configuration files are inventoried as JSON.
- [x] JavaScript/TypeScript imports distinguish resolved local paths, declared external packages, Node.js built-ins, and unresolved specifiers.
- [x] Markdown and JSON reports include import classification counts and reasoned unresolved-import diagnostics.
- [x] PR analysis runs with read-only permissions; the write-enabled comment job consumes only the generated JSON artifact.
- [x] Checkout credentials are not persisted in the PR analysis job.
- [x] Public support guide, security policy, contribution guide, issue templates, and corrected PR template.
- [x] Python build artifacts ignored by Git: `build/`, `dist/`, and `*.egg-info/`.

## UX 2.0 and release

- [x] PR #15 merged: https://github.com/timatym1/ImpactWeft/pull/15
- [x] PR #16 merged: https://github.com/timatym1/ImpactWeft/pull/16
- [x] PR #17 merged: https://github.com/timatym1/ImpactWeft/pull/17
- [x] PR #18 merged: https://github.com/timatym1/ImpactWeft/pull/18
- [x] Python 3.10, 3.11, and 3.12 CI passed on the release changes.
- [x] Package source/wheel builds, wheel installation, CLI smoke tests, Flask impact assertions, and SVG validation passed on the recorded release runs.
- [x] Browser-tested generated HTML at 390×844, 768×1024, and 1440×900.
- [x] Browser check confirmed graph nodes render, node selection updates details, there are no JavaScript page errors, and there is no horizontal overflow.
- [x] ImpactWeft 0.6.0 published to PyPI and released on GitHub.

## Current architecture

- `impactweft/scanner.py`: bounded local inventory, nested project stack markers, and package-manifest framework detection.
- `impactweft/imports.py`: Python AST import extraction, npm manifest inspection, and dependency-edge orchestration.
- `impactweft/js_ts.py`: token-based JS/TS import discovery, tsconfig/jsconfig alias resolution, and explainable import classification.
- `impactweft/impact.py`: reverse-dependency traversal and evidence chains.
- `impactweft/git_changes.py`: read-only Git change discovery.
- `impactweft/graph.py`: escaped Graphviz DOT output.
- `impactweft/report.py`: JSON and Markdown serialization with dependency diagnostics.
- `impactweft/paths.py`: Git/project root discovery and safe changed-file resolution.
- `impactweft/risk.py`: production/test split and transparent blast-radius heuristic.
- `impactweft/terminal.py`: ANSI/Unicode tree renderer.
- `impactweft/html_report.py`: self-contained interactive SVG/HTML report.
- `impactweft/cli.py`: CLI parsing and orchestration.

## Known limitations

- JS/TS scanning is a lightweight lexer, not a complete ECMAScript/TypeScript parser.
- Computed imports, template-literal imports, inherited tsconfig chains, project references, package exports maps, and bundler-specific resolution are not implemented.
- Declared npm dependencies are classified from scanned package manifests; installation and runtime availability are not checked.
- A bare import not matched to a configured alias or declared dependency remains unclassified; it may be an undeclared package or an unsupported workspace/bundler alias.
- Python namespace packages and runtime path mutation are not resolved.
- Static import evidence is not proof of runtime execution.
- Skill package checks do not verify discovery inside every Codex or Claude Code host installation.
- No vulnerability detection, secret scanning, or runtime call graph is implemented.
- Test suggestions are path-convention heuristics, not verified test-to-code coverage.
- Risk tiers are blast-radius heuristics based on production dependent counts, not calibrated defect probabilities.
- HTML graph layout is a lightweight dependency view, not a force-directed graph; very large repositories may need layout optimization.
- PR comments are posted only for same-repository pull requests; fork PRs remain read-only.
- A full Git-history secret scan has not yet been performed in this session.

## CI and browser verification

- PR #15 tests: https://github.com/timatym1/ImpactWeft/actions/runs/49302751846
- PR #16 tests: https://github.com/timatym1/ImpactWeft/actions/runs/49304958356
- PR #16 impact workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49304958314
- PR #17 tests: https://github.com/timatym1/ImpactWeft/actions/runs/49305728817
- PR #17 impact workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49305728914
- PR #18 Python matrix and exact PyPI 0.6.0 clean-install check: https://github.com/timatym1/ImpactWeft/actions/runs/49307167100
- PR #18 impact workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49307167044
- Diagnostics PR #19 initial CI matrix and impact workflow passed: https://github.com/timatym1/ImpactWeft/actions/runs/49313308085 and https://github.com/timatym1/ImpactWeft/actions/runs/49313308089.
- Additional public-readiness commits were pushed after that run; their CI result is pending.
- Browser inspection used Chromium at 390×844, 768×1024, and 1440×900; all three reported zero page errors and zero horizontal overflow.

## Release state

- Version metadata `0.6.0` is merged into `main`.
- GitHub Release `v0.6.0`: https://github.com/timatym1/ImpactWeft/releases/tag/v0.6.0
- PyPI `0.6.0` was published successfully through Trusted Publishing in workflow run 49306140401.
- Package page: https://pypi.org/project/impactweft/0.6.0/
- Future PyPI publishing is manual-dispatch only to avoid attempts to upload an already-published version.
- No PyPI API token is stored in the repository.

## Public-readiness work

- [x] Detect nested project stacks and classify JS/TS import outcomes.
- [x] Add regression tests for Worker project detection, aliases, external packages, built-ins, and unresolved imports.
- [x] Split untrusted PR analysis from the write-enabled PR comment job.
- [x] Add a public support guide and correct the pull-request checklist.
- [x] Correct the PyPI release instructions to match the actual release automation.
- [x] Remove internal competitor research, name research, product audit, and maintainer planning documents from the public-facing tree.
- [ ] Wait for CI on the latest PR #19 head.
- [ ] Review full Git history for credentials, private data, and accidentally committed artifacts before changing repository visibility.
- [ ] Enable private vulnerability reporting in repository settings, if available.
- [ ] Set repository visibility to Public from GitHub Settings; the connected GitHub tool used in this session does not expose the visibility mutation.
- [ ] Configure a main-branch ruleset requiring the Python test workflow after visibility is Public.
- [ ] Validate the updated diagnostics against the actual OC-Projects source tree.
- [ ] Verify Codex and Claude Code Skill discovery in their actual host applications.

## Current work

- PR #19: https://github.com/timatym1/ImpactWeft/pull/19
- Diagnostics changes and public-readiness cleanup are grouped in this PR.
- Do not publish a new PyPI version until the PR is merged, version metadata and release notes are updated, and the release tag is verified.

## Next steps

1. Wait for the latest PR #19 CI run and fix any failures.
2. Perform a full Git-history secret/privacy review before public visibility is enabled.
3. Make the repository Public in GitHub Settings.
4. Enable security reporting and branch protection/ruleset controls.
5. Prepare the next version release only after the diagnostics behavior is validated against a representative Worker project.
