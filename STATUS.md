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

- [x] PR #15 merged: https://github.com/timatym1/ImpactWeft/pull/15
- [x] PR #16 merged: https://github.com/timatym1/ImpactWeft/pull/16
- [x] PR #17 merged: https://github.com/timatym1/ImpactWeft/pull/17
- [x] Python 3.10, 3.11, and 3.12 CI passed on PR #15, PR #16, PR #17, and merged `main`.
- [x] Package source/wheel builds, wheel installation, CLI smoke tests, Flask impact assertions, SVG validation, and demo workflow passed.
- [x] Browser-tested generated HTML at 390×844, 768×1024, and 1440×900.
- [x] Browser check confirmed graph nodes render, node selection updates details, there are no JavaScript page errors, and there is no horizontal overflow.
- [x] Fixed HTML JavaScript newline handling and removed `build/` and `*.egg-info/` pollution from impact scans.
- [x] Fixed newline escaping in PR bot comments.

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
- PR #16 tests: https://github.com/timatym1/ImpactWeft/actions/runs/49304958356
- PR #16 impact workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49304958314
- PR #17 tests: https://github.com/timatym1/ImpactWeft/actions/runs/49305728817
- PR #17 impact workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49305728914
- PR #18 Python matrix and exact PyPI 0.6.0 clean-install check: https://github.com/timatym1/ImpactWeft/actions/runs/49307167100
- PR #18 impact workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49307167044
- The PR #18 Python 3.12 job confirmed `impactweft==0.6.0` exists on PyPI, installed that exact version in a fresh virtual environment, and printed `impactweft 0.6.0`.
- Browser inspection used Chromium at 390×844, 768×1024, and 1440×900; all three reported zero page errors and zero horizontal overflow.
- PR impact artifacts contained only expected source/config/docs paths; no `build/` or `*.egg-info/` files.

## Release state

- Version metadata `0.6.0` is merged into `main`.
- GitHub Release `v0.6.0`: https://github.com/timatym1/ImpactWeft/releases/tag/v0.6.0
- PyPI `0.6.0` was published successfully through Trusted Publishing in workflow run 49306140401.
- PyPI upload logs confirm both the wheel and source distribution received HTTP 200 responses; attestations were generated.
- Package page: https://pypi.org/project/impactweft/0.6.0/
- The post-publication clean-install check passed against the exact `0.6.0` version in the PR #18 Python 3.12 job.
- PR #18 makes future PyPI publishing manual-dispatch only, preventing later main pushes from attempting to upload an already-published version.
- No PyPI API token is stored in the repository.

## Next steps

1. Merge PR #18 after the latest CI run passes.
2. Verify Codex and Claude Code Skill discovery in their actual host applications.
3. Add broader JS/TS fixture coverage before expanding supported syntax claims.
4. Add a branch ruleset requiring the Python test matrix.
