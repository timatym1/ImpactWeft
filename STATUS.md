# ImpactWeft Status

## Goal

A local-first dependency impact engine that explains supported change paths with inspectable static-import evidence.

## v0.5.0 implementation

- [x] Move the Python package from `repomind/` to `impactweft/`.
- [x] Remove the legacy Python namespace and CLI alias.
- [x] Rename package imports and module execution tests.
- [x] Replace JavaScript/TypeScript import regex extraction with a lightweight token scanner.
- [x] Detect static imports, re-exports, literal dynamic imports, and literal `require()`.
- [x] Resolve relative imports, tsconfig/jsconfig `paths`, `baseUrl`, common extensions, and `index.*` barrels.
- [x] Add regression tests for comments, aliases, barrel files, and `.mts` targets.
- [x] Prepare the PyPI Trusted Publisher workflow (manual dispatch only).
- [x] Add an illustrative README demo graphic with an explicit disclosure that it is not a captured terminal session.
- [x] Pass Python 3.10, 3.11, and 3.12 CI, including unit tests, wheel/sdist build, wheel installation, and CLI smoke test (run 49273188543).
- [ ] Merge PR #2 after review: https://github.com/timatym1/ImpactWeft/pull/2
- [ ] Configure the `pypi` GitHub environment and Trusted Publisher on PyPI.
- [ ] Verify `impactweft` name availability on PyPI and publish only after owner approval.

## Previous release

- v0.4.1 remains the latest published GitHub release.
- v0.4.1 release: https://github.com/timatym1/ImpactWeft/releases/tag/v0.4.1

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
- PyPI publishing requires a registered project and a PyPI Trusted Publisher configured by the owner.
- The demo SVG is illustrative, not a real captured terminal recording.

## Repository state

- Repository: https://github.com/timatym1/ImpactWeft
- Default branch: main.
- Repository remains private.
- v0.5.0 changes are proposed in PR #2.
- No v0.5.0 release or PyPI publication has been performed.

## Verification

- [x] Unit tests on Python 3.10, 3.11, and 3.12.
- [x] Wheel and source distribution build.
- [x] Clean wheel install and `impactweft --version` smoke test.
- [x] Confirm the `repomind/` package is absent from the proposed tree.
- [ ] Add an explicit wheel-content assertion to CI.
- [ ] Validate README links and SVG rendering in GitHub.

## Next steps

1. Add wheel-content assertion and rerun CI.
2. Merge PR #2 after all checks pass.
3. Configure PyPI Trusted Publishing, then publish only after name availability and release checks.
4. Record a genuine terminal GIF after running the released package in a clean environment.
