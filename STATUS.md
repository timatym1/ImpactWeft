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
- [x] Python build artifacts ignored by Git: `build/`, `dist/`, and `*.egg-info/`.

## UX 2.0 delivery

- [x] PR #15 merged into `main`: https://github.com/timatym1/ImpactWeft/pull/15
- [x] Merge commit: `991852202da77239149c96a2ba82d32a03bcbf82`.
- [x] Python 3.10, 3.11, and 3.12 CI passed on PR #15 and again on the merged `main` commit.
- [x] Package source/wheel builds, wheel installation, CLI smoke tests, clean PyPI installation, Flask impact assertions, SVG validation, and demo workflow passed on merged `main`.
- [x] Browser-tested the generated HTML artifact at 390×844, 768×1024, and 1440×900.
- [x] Browser check confirmed graph nodes render, selecting a node updates details, there are no JavaScript page errors, and the page has no horizontal overflow at those viewports.
- [x] Browser testing exposed an invalid JavaScript string in the original HTML output; PR #16 fixes it.
- [x] PR #16 removes package-install build artifacts from the PR impact scan by running from the checked-out source and adds Python build-artifact ignore rules.
- [ ] Merge PR #16 after its latest CI checks pass.

## Current architecture

- `impactweft/scanner.py`: bounded local inventory and stack markers.
- `impactweft/imports.py`: Python AST import extraction and dependency-edge orchestration.
- `impactweft/js_ts.py`: token-based JS/TS import discovery and tsconfig/jsconfig path resolution.
- `impactweft/impact.py`: reverse-dependency traversal and evidence chains.
- `impactweft/git_changes.py`: read-only Git change discovery.
- `impactweft/graph.py`: escaped Graphviz DOT output.
- `impactweft/report.py`: JSON and Markdown serialization.
- `impactweft/paths.py`: Git/project root discovery and safe changed-file resolution.
- `impactweft/risk.py`: production/test split and transparent blast-radius heuristic.
- `impactweft/terminal.py`: ANSI/Unicode tree renderer.
- `impactweft/html_report.py`: self-contained interactive SVG/HTML report.
- `impactweft/cli.py`: CLI parsing and orchestration.

## Known limitations

- JS/TS scanning is a lightweight lexer, not a complete ECMAScript/TypeScript parser.
- Computed imports, template-literal imports, inherited tsconfig chains, project references, package exports maps, and bundler-specific resolution are not implemented.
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
- PR #15 impact workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49302751800
- Merged `main` tests and real demo: https://github.com/timatym1/ImpactWeft/actions/runs/49303247707
- PR #16 initial tests: https://github.com/timatym1/ImpactWeft/actions/runs/49304021727
- PR #16 initial impact workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49304021695
- PR #16 impact artifact contained four changed paths and no `build/` or `*.egg-info/` paths.
- Browser inspection used Chromium at 390×844, 768×1024, and 1440×900; all three reported zero page errors and zero horizontal overflow.

## Release state

- Version metadata `0.6.0` is merged into `main`.
- `RELEASE_NOTES.md` contains the v0.6.0 release notes consumed by the automatic GitHub Release workflow.
- `.github/workflows/release.yml` creates a GitHub Release after successful `main` tests.
- `.github/workflows/publish-pypi.yml` is a manual Trusted Publishing workflow. After the `v0.6.0` tag exists, dispatch it with input `tag=v0.6.0`; it checks the tag/version match, builds distributions, runs Twine validation, and publishes through PyPI OIDC.
- PyPI publication of `0.6.0` has not been performed or verified.
- No PyPI API token is stored in the repository.
- Repository visibility is private; review commit history for secrets/private data before considering any visibility change.

## Next steps

1. Merge PR #16 after final CI verification.
2. Confirm the automatic `v0.6.0` GitHub Release was created after the `main` CI run.
3. Dispatch `publish-pypi.yml` with `tag=v0.6.0` and verify the published package from a clean environment.
4. Verify Codex and Claude Code Skill discovery in their actual host applications.
5. Add broader JS/TS fixture coverage before expanding supported syntax claims.
6. Add a branch ruleset requiring the Python test matrix.
