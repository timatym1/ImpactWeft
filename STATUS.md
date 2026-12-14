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

## Merged work and release

- [x] PR #15 merged: https://github.com/timatym1/ImpactWeft/pull/15
- [x] PR #16 merged: https://github.com/timatym1/ImpactWeft/pull/16
- [x] PR #17 merged: https://github.com/timatym1/ImpactWeft/pull/17
- [x] PR #18 merged: https://github.com/timatym1/ImpactWeft/pull/18
- [x] PR #19 merged: https://github.com/timatym1/ImpactWeft/pull/19
- [x] PR #20 merged: https://github.com/timatym1/ImpactWeft/pull/20
- [x] PR #23 merged: https://github.com/timatym1/ImpactWeft/pull/23 (v0.6.1 audit findings recorded)
- [x] ImpactWeft 0.6.0 published to PyPI and released on GitHub.
- [x] Browser-tested generated HTML at 390×844, 768×1024, and 1440×900; graph interaction worked with no page errors or horizontal overflow.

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

## CI and verification

- PR #19 Python 3.10/3.11/3.12 matrix, unit/CLI tests, package build, wheel install, demo fixture, PyPI clean-install check, Flask impact assertions, and SVG validation passed: https://github.com/timatym1/ImpactWeft/actions/runs/49315079703
- PR #20 release-candidate matrix and impact workflow passed: https://github.com/timatym1/ImpactWeft/actions/runs/49316630921 and https://github.com/timatym1/ImpactWeft/actions/runs/49316630937.
- Main run for 0.6.1 commit: Python 3.10/3.11/3.12 tests, source/wheel build, wheel install, CLI smoke test, demo fixture, and Flask impact assertions passed. The PyPI check explicitly reported 0.6.1 was not published; the demo refresh job was cancelled during recording: https://github.com/timatym1/ImpactWeft/actions/runs/49316751740.
- PR #19 isolated impact analysis and artifact-based comment workflow passed: https://github.com/timatym1/ImpactWeft/actions/runs/49315079634
- Merged-main CI run #179: https://github.com/timatym1/ImpactWeft/actions/runs/49315214330
- Merged-main run #179 completed successfully, including all Python matrix jobs and the real Flask demo refresh: https://github.com/timatym1/ImpactWeft/actions/runs/49315214330.
- Follow-up documentation commit CI run #180 also completed successfully, including the demo refresh: https://github.com/timatym1/ImpactWeft/actions/runs/49315554277.
- Historical CI: PR #15 https://github.com/timatym1/ImpactWeft/actions/runs/49302751846; PR #16 https://github.com/timatym1/ImpactWeft/actions/runs/49304958356; PR #17 https://github.com/timatym1/ImpactWeft/actions/runs/49305728817; PR #18 https://github.com/timatym1/ImpactWeft/actions/runs/49307167100.

## Release state

- Version metadata and runtime version `0.6.1` are merged into `main` through PR #20.
- GitHub Release `v0.6.0`: https://github.com/timatym1/ImpactWeft/releases/tag/v0.6.0
- PyPI `0.6.0` was published successfully through Trusted Publishing in workflow run 49306140401.
- GitHub tag `v0.6.1` exists and points to package metadata version `0.6.1`.
- The `publish-pypi.yml` workflow is manual (`workflow_dispatch`), validates that the tag matches `pyproject.toml`, builds and checks distributions, publishes through PyPI Trusted Publishing, then performs a clean install check.
- The connected GitHub actions available in this session do not include workflow dispatch. Therefore the PyPI publish job was not started from this session.
- Workflow run 49316751740 queried the PyPI JSON API and explicitly reported `ImpactWeft 0.6.1 is not published yet`; the clean PyPI install was skipped. This is the latest direct publication check available in this session.
- No PyPI API token is stored in the repository.

## Public-readiness checklist

- [x] Detect nested project stacks and classify JS/TS import outcomes.
- [x] Add regression tests for Worker project detection, aliases, external packages, built-ins, and unresolved imports.
- [x] Separate untrusted PR analysis from the write-enabled PR comment job.
- [x] Add a public support guide and correct the pull-request checklist.
- [x] Correct the PyPI release instructions to match the actual release automation.
- [x] Remove internal competitor, naming, product-audit, and maintainer-planning documents from the current file tree.
- [ ] Review the full Git history for credentials, private data, and accidentally committed artifacts. Deleting files from the current tree does not erase their earlier commits.
- [ ] Decide how to handle personal email metadata found in the inspected commit history before making the repository public. No history rewrite was performed.
- [ ] Change repository visibility to Public in GitHub Settings. The connected GitHub integration used in this session does not expose the visibility mutation.
- [ ] Enable private vulnerability reporting in repository settings, if available.
- [ ] Configure a main-branch ruleset requiring the Python test workflow after visibility is Public.
- [ ] Validate the updated diagnostics against the actual OC-Projects source tree.
- [ ] Verify Codex and Claude Code Skill discovery in their actual host applications.
- [x] Confirm merged-main demo refresh jobs completed successfully.

## Current main

- Diagnostics and public-readiness changes from PR #19 are on `main`.
- Release candidate 0.6.1 from PR #20 is on `main`.
- Repository visibility is still Private.
- The full Git-history secret/privacy audit has not been completed; public launch is not yet cleared.


## README visual refresh

- [x] Replaced `assets/banner.svg` with a refreshed ImpactWeft hero graphic.
- [x] Added `assets/overview.svg`, `assets/impact-path.svg`, and `assets/report-preview.svg`.
- [x] Added a README visual-tour section with descriptive alt text and explicit labels identifying the graphics as illustrative.
- [x] Kept the repository name, package name, and project links unchanged.
- [ ] Verify the published `impactweft==0.6.1` release directly against PyPI; the PyPI project/API endpoints were not readable through the available web lookup in this session.


## 0.6.1 static audit (2026-12-14)

- [x] Reviewed `README.md`, `pyproject.toml`, `CHANGELOG.md`, `RELEASE_NOTES.md`, `STATUS.md`, and the test, release, and PyPI publishing workflows.
- [x] Reviewed CLI, scanner, Python/JS import extraction, JS/TS resolver, path handling, Git change discovery, impact traversal, risk scoring, and Markdown/JSON/HTML report code.
- [x] Reviewed available CLI, scanner, import, path, Git, HTML, risk, and graph regression test files.
- [x] Inspected the Python 3.12 job logs for run 49316751740 and confirmed the 0.6.1 PyPI check reported the version was not published.
- [x] Opened Issue #21: https://github.com/timatym1/ImpactWeft/issues/21 (monorepo package dependency declarations are incorrectly merged across package boundaries).
- [x] Opened Issue #22: https://github.com/timatym1/ImpactWeft/issues/22 (`max_files` does not bound traversal or prune ignored directories).
- [x] Opened Issue #24: https://github.com/timatym1/ImpactWeft/issues/24 (common JavaScript/JSX test suffixes are misclassified as production dependents).
- [x] GitHub Actions run #190 passed the Python 3.10/3.11/3.12 test matrix, build, wheel install, CLI smoke test, demo fixture, Flask impact assertions, and SVG validation: https://github.com/timatym1/ImpactWeft/actions/runs/49324854344
- [ ] Verify the live PyPI release and install `impactweft==0.6.1`.
- [ ] Start the manual `publish-pypi.yml` workflow with tag `v0.6.1` and approve the protected `pypi` environment if required. GitHub Actions run #190 independently confirmed `0.6.1` is still absent from PyPI; its PyPI check skipped the clean install.
- [ ] Recheck the full Git history for secrets and personal metadata before any public-visibility change.

## Audit scope and caveat

This was a static source/configuration review of the files listed above, not a complete dynamic security audit. Issues #21, #22, and #24 are supported by direct code paths, but none has been fixed or regression-tested in this audit.


## PyPI README compatibility

- [x] Replaced repository-relative image references with absolute HTTPS URLs to the repository's raw asset files.
- [x] Replaced repository-relative documentation links with absolute GitHub URLs so they resolve from the PyPI project page.
- [x] Converted the README hero, badges, and visual tour to standard Markdown instead of relying on centered raw HTML.
- [x] Kept the distribution name `impactweft`, repository name `ImpactWeft`, and project URLs unchanged.
- [ ] Build the distribution and run `twine check dist/*` plus a hosted-link/image reachability check in CI.
- [ ] Confirm the rendered result on the live PyPI description after the README change is included in a new release.

The PyPI project description is generated from the README embedded in the published distribution. Updating the GitHub README alone does not retroactively change the description of an already-uploaded release; a new package release is required for the new long description to appear on PyPI.


## README badge cleanup

- [x] Removed the clickable GitHub Actions `tests.yml` badge/link from the README header.
- [x] Replaced the GitHub Release badge with a GitHub Stars badge.
- [x] Added a Python-version compatibility badge sourced from PyPI metadata.
- [x] Kept the canonical PyPI project URL unchanged; the live PyPI description still requires a new package release to pick up README changes.

## Follow-up repository audit (2026-12-14)

- [x] Removed the GitHub Stars badge from the README header.
- [x] Re-reviewed the current source tree, Python/JS/TS resolvers, scanner, CLI, report generation, tests, and GitHub Actions workflows.
- [x] Confirmed the previously reported issues remain open: #21 (monorepo npm dependency scope), #22 (unbounded traversal despite max_files), and #24 (JavaScript test suffix classification).
- [x] Opened #28: TypeScript .js specifiers are not mapped to matching .ts/.tsx source files under NodeNext-style resolution.
- [x] Opened #29: suggested test commands are hard-coded to pytest even for JS/TS projects.
- [x] Opened #30: Markdown reports do not escape repository-controlled paths and import references.
- [x] Opened #31: PyPI publishing validates tag/version text but does not verify tested-commit provenance.
- [x] Opened #32: the demo job installs the latest PyPI package instead of the tested checkout.
- [ ] Implement fixes and add regression tests for #21, #22, #24, and #28–#32.
- [ ] Run the complete Python 3.10/3.11/3.12 CI matrix after fixes.
- [ ] Validate release workflow behavior with safe negative cases before changing publishing permissions or release policy.

### Audit scope and confidence

This was a static review of the repository's current source, tests, packaging metadata, and workflow definitions. Findings are actionable code/configuration observations, not proof of exploitation. No repository code was executed in this review, no local test suite was run, and no dynamic security scan or live PyPI publishing test was performed. Issues #28–#32 are newly filed for triage; severity should be assigned during implementation planning.
