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
- [x] GitHub Actions summaries, annotations, idempotent same-repository PR comments, and downloadable reports.
- [x] Nested Node.js package and framework stack detection from package manifests.
- [x] JSONC configuration files are inventoried as JSON.
- [x] JavaScript/TypeScript imports distinguish resolved local paths, declared external packages, Node.js built-ins, and unresolved specifiers.
- [x] Markdown and JSON reports include import classification counts and reasoned unresolved-import diagnostics.
- [x] Python build artifacts ignored by Git: `build/`, `dist/`, and `*.egg-info/`.

## UX 2.0 and release

- [x] PR #15 merged: https://github.com/timatym1/ImpactWeft/pull/15
- [x] PR #16 merged: https://github.com/timatym1/ImpactWeft/pull/16
- [x] PR #17 merged: https://github.com/timatym1/ImpactWeft/pull/17
- [x] PR #18 merged: https://github.com/timatym1/ImpactWeft/pull/18
- [x] Python 3.10, 3.11, and 3.12 CI passed on the release changes.
- [x] Package source/wheel builds, wheel installation, CLI smoke tests, Flask impact assertions, SVG validation, and demo workflow passed on the recorded release runs.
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

## CI and browser verification

- PR #15 tests: https://github.com/timatym1/ImpactWeft/actions/runs/49302751846
- PR #16 tests: https://github.com/timatym1/ImpactWeft/actions/runs/49304958356
- PR #16 impact workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49304958314
- PR #17 tests: https://github.com/timatym1/ImpactWeft/actions/runs/49305728817
- PR #17 impact workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49305728914
- PR #18 Python matrix and exact PyPI 0.6.0 clean-install check: https://github.com/timatym1/ImpactWeft/actions/runs/49307167100
- PR #18 impact workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49307167044
- Release verification is historical; the current diagnostics branch still requires its own CI run.
- Browser inspection used Chromium at 390×844, 768×1024, and 1440×900; all three reported zero page errors and zero horizontal overflow.

## Release state

- Version metadata `0.6.0` is merged into `main`.
- GitHub Release `v0.6.0`: https://github.com/timatym1/ImpactWeft/releases/tag/v0.6.0
- PyPI `0.6.0` was published successfully through Trusted Publishing in workflow run 49306140401.
- Package page: https://pypi.org/project/impactweft/0.6.0/
- Future PyPI publishing is manual-dispatch only to avoid attempts to upload an already-published version.
- No PyPI API token is stored in the repository.

## Current work: nested stack and import diagnostics

- [x] Detect nested `package.json`, lockfiles, TypeScript config, common framework dependencies, and Wrangler markers.
- [x] Classify declared npm packages and Node.js built-ins separately from local imports.
- [x] Explain unresolved relative paths, configured aliases, and unclassified bare specifiers in reports.
- [x] Add regression tests for nested Worker projects and the three import classes.
- [x] Remove stale README text claiming the published UX features are unavailable on PyPI.
- [x] Run the full Python test suite and compile checks in CI for Python 3.10, 3.11, and 3.12.
- [ ] Review the generated OC-Projects report against the user's actual project files; the project itself was not available in this repository session.
- [ ] Confirm whether additional alias rules are needed for the user's Worker project.

## Diagnostics PR verification

- PR #19: https://github.com/timatym1/ImpactWeft/pull/19
- Python test matrix, unit/CLI tests, compile checks, package build, wheel install, demo fixture, and Flask impact assertions passed: https://github.com/timatym1/ImpactWeft/actions/runs/49313308085
- PR impact workflow passed: https://github.com/timatym1/ImpactWeft/actions/runs/49313308089
- The demo-refresh job was skipped because this was a pull-request event.

## Next steps

1. Review and merge diagnostics PR #19.
2. Validate the updated report against a representative nested TypeScript/Cloudflare Worker project.
3. Verify Codex and Claude Code Skill discovery in their actual host applications.
4. Add broader JS/TS fixture coverage before expanding supported syntax claims.
5. Add a branch ruleset requiring the Python test matrix.
