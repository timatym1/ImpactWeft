# ImpactWeft Status

## v0.5.0 implementation branch

- [x] Create isolated branch feat/impactweft-v0.5.0-cleanup-parser; main and v0.4.1 remain untouched.
- [x] Rename Python package directory and all runtime imports from repomind to impactweft.
- [x] Remove the repomind CLI entry point and Python namespace.
- [x] Replace JS/TS regex extraction with Tree-sitter syntax-tree parsing.
- [x] Extract static imports, re-exports, and literal require/import calls.
- [x] Resolve configured tsconfig/jsconfig baseUrl and paths aliases.
- [x] Resolve extensionless modules and index barrel files.
- [x] Add an example storefront with @/* alias and barrel re-export.
- [x] Add a terminal-style SVG demo preview and README instructions.
- [x] Add wheel installation, CLI smoke tests, old-namespace absence, SVG parsing, and demo impact assertions to CI.
- [x] Add a manual PyPI Trusted Publishing workflow; PyPI-side publisher setup is still required.
- [x] PR CI passed on Python 3.10, 3.11, and 3.12, including wheel/sdist build, installed-wheel unit tests, legacy namespace absence, SVG parsing, and alias/barrel demo (run 49270681796).
- [x] Verify the installed environment has no repomind import namespace; wheel contents still need a separate artifact-level inspection.
- [ ] Verify impactweft package-name availability through PyPI's official project/index endpoint; search results were inconclusive.
- [ ] Configure PyPI Trusted Publisher for this repository and the pypi environment.
- [ ] Publish 0.5.0 only after package-name availability, CI, artifact inspection, and owner approval.
- [ ] Capture a real terminal GIF/screenshot after a verified run; current SVG is a designed preview, not a captured screenshot.
- [ ] Review and merge PR #1; do not push directly to main.
- [x] Open draft PR: https://github.com/timatym1/ImpactWeft/pull/1.

## Parser boundaries

- Config discovery uses the nearest tsconfig.json/jsconfig.json; inherited extends configuration and project references are not merged yet.
- Alias resolution supports configured paths patterns and baseUrl. Vite/Webpack-only aliases are not inferred.
- Non-literal dynamic imports, package exports maps, and runtime module resolution remain out of scope.
- Tree-sitter parsing is syntax-aware but does not perform TypeScript type checking or full compiler module resolution.
- Tree-sitter runtime dependencies are pinned to mutually compatible 0.23.x grammar/core releases.

## Release baseline

- Previous stable release: v0.4.1.
- v0.4.1 remains published and unchanged: https://github.com/timatym1/ImpactWeft/releases/tag/v0.4.1
- 0.5.0 is a breaking rename of the Python import namespace and CLI alias surface.
