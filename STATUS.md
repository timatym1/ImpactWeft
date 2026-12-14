# ImpactWeft Status

## Goal

A local-first dependency impact engine that explains supported change paths with inspectable static-import evidence.

## v0.5.0 release

- [x] Move the Python package from `repomind/` to `impactweft/`.
- [x] Remove the legacy Python namespace and CLI alias.
- [x] Replace JavaScript/TypeScript regex extraction with a lightweight token scanner.
- [x] Detect static imports, re-exports, literal dynamic imports, and literal `require()`.
- [x] Resolve relative imports, tsconfig/jsconfig `paths`, `baseUrl`, common extensions, and `index.*` barrels.
- [x] Add regression tests for comments, aliases, barrel files, and `.mts` targets.
- [x] Add a manual PyPI Trusted Publisher workflow using OIDC.
- [x] Harden publishing: validate tag/version match, build wheel and sdist, run `twine check`, use a protected `pypi` environment.
- [x] Document the exact PyPI owner setup in `docs/PYPI_PUBLISHING.md`.
- [x] Add a labelled illustrative README demo graphic.
- [x] Pass CI on Python 3.10, 3.11, and 3.12, including tests, compile check, wheel/sdist build, wheel namespace assertion, wheel install, and CLI smoke test.
- [x] Merge PR #2 into main: https://github.com/timatym1/ImpactWeft/pull/2
- [x] Publish GitHub Release v0.5.0: https://github.com/timatym1/ImpactWeft/releases/tag/v0.5.0
- [x] Owner reports that the PyPI pending publisher has been registered.
- [ ] Confirm the GitHub `pypi` environment and required reviewers are configured.
- [ ] Complete the first trusted upload, then verify clean installs via pipx/uvx.

## Release verification

- Main CI: https://github.com/timatym1/ImpactWeft/actions/runs/49273587400
- Release workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49273660404
- Latest documentation CI before this publishing-preparation commit: https://github.com/timatym1/ImpactWeft/actions/runs/49273807360
- Public-readiness audit CI (Python 3.10/3.11/3.12, unit tests, wheel build/install, CLI smoke test, and both benchmarks): https://github.com/timatym1/ImpactWeft/actions/runs/49282691412
- Release commit: `64623e99f238b5cb781f7e43c35ca98f5cff859d`

## Current architecture

- `impactweft/scanner.py`: bounded local inventory and stack markers.
- `impactweft/imports.py`: Python AST import extraction and dependency-edge orchestration.
- `impactweft/js_ts.py`: token-based JS/TS import discovery and tsconfig/jsconfig path resolution.
- `impactweft/impact.py`: reverse-dependency traversal and evidence chains.
- `impactweft/git_changes.py`: read-only Git change discovery.
- `impactweft/graph.py`: escaped Graphviz DOT output.
- `impactweft/report.py`: JSON and Markdown serialization.
- `impactweft/cli.py`: CLI parsing and orchestration.

## Known limitations

- The JS/TS scanner is a lightweight lexer, not a complete ECMAScript/TypeScript parser.
- Computed dynamic imports, template-literal imports, inherited tsconfig chains, project references, package exports maps, and bundler-specific resolution are not implemented.
- Python namespace packages and runtime path mutation are not resolved.
- Static import evidence is not proof of runtime execution.
- No vulnerability detection, secret scanning, call graph, test mapping, or calibrated risk scoring is implemented.
- A real terminal recording workflow has been added to CI; it has not run on main yet, so `assets/demo.gif` is pending verification.

## Public-readiness audit (2026-12-14)

- [x] Check repository visibility via the GitHub API; current state is private.
- [x] Keep only CI, release, and MIT badges; state Python support and zero runtime dependencies in prose.
- [x] Put the working source installation ahead of the PyPI section in README.
- [x] Add reproducible linear and dense synthetic Python dependency graph benchmarks and support benchmarking an existing repository checkout.
- [x] Add all three benchmark modes to the Python 3.12 CI job.
- [x] Ignore property-method calls such as `obj.require()` and `obj.import()` in JS/TS import extraction.
- [x] Add regression coverage for property methods and non-literal dynamic imports.
- [x] Initial audit CI passed on Python 3.10, 3.11, and 3.12; 31 unit/CLI tests passed.
- [x] Synthetic baseline: 1,000 files, 999 resolved edges, 999 affected files, 0.187 s total on Ubuntu / CPython 3.12.16 (single CI run; not a production claim).
- [x] Self-repository baseline: 34 files, 86 dependency edges (37 resolved), 10 affected files, 0.024 s total on the same runner (single snapshot; not a production claim).
- [x] Re-run CI after adding the repository-snapshot benchmark mode and inspect both outputs.
- [x] Record the single-run CI baselines in README with explicit synthetic/self-repository caveats.
- [x] Clarify JS/TS lexer boundaries in the root, Codex, and Claude Code skills.
- [x] Sharpen the README opening around the AI-agent/PR change-review use case.
- [x] Replace wide benchmark table with compact workload summaries.
- [x] Remove early sponsorship links and GitHub funding configuration.
- [x] Replace the illustrative demo SVG with a CI-generated terminal recording workflow and reproducible fixture script.
- [ ] Confirm the first PyPI upload and clean installation from the package index.
- [ ] Merge the public-facing polish PR, then verify the CI-generated terminal GIF and dense-graph benchmark output.
- [ ] Record a real terminal demo after package installation is verified.

## Repository state

- Repository: https://github.com/timatym1/ImpactWeft
- Default branch: main.
- Repository visibility is currently private (confirmed from GitHub repository metadata at 2026-12-14T17:18+05:00). The GitHub connector available in this session can read repository metadata and edit files, but cannot change repository visibility. Owner must use Settings → General → Danger Zone → Change visibility → Public.
- The former `repomind/` package path is removed; distribution and Python namespace are both `impactweft`.
- GitHub About Website still needs to be updated to v0.5.0.
- The owner reports that the PyPI pending publisher has been registered; the first upload is not yet confirmed. The public PyPI project page could not be verified during this audit. No PyPI credentials or API token are stored in the repository.

## Next steps

1. Confirm the GitHub `pypi` environment and required reviewers are configured.
2. Run the `publish-pypi` workflow with `v0.5.0` after the pending publisher is active.
3. Verify package metadata and clean `pipx install impactweft` / `uvx impactweft` installs.
4. Replace the illustrative SVG with a genuine terminal recording after clean-install verification.
5. Validate Skill discovery in real Codex and Claude Code installations.
6. Enable branch protection or a ruleset for main and require the test matrix.
