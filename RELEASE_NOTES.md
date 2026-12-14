# ImpactWeft v0.5.0

## Highlights

- Move the Python package namespace to `impactweft`; remove the former `repomind` package and CLI alias.
- Replace regex-based JavaScript/TypeScript import matching with a lightweight token scanner.
- Detect static imports, re-exports, literal dynamic imports, and literal `require()` calls while ignoring comments.
- Resolve relative paths, common extensions, `index.*` barrels, and literal aliases configured through tsconfig/jsconfig `paths` and `baseUrl`.
- Add regression coverage for aliases, barrel files, comments, dynamic imports, and `.mts` modules.
- Prepare manual PyPI Trusted Publishing through GitHub Actions OIDC.
- Add a clearly labelled illustrative README demo graphic.

## Install

After the package is published to PyPI:

```bash
pipx install impactweft
# or
uv tool install impactweft
# one-shot
uvx impactweft --version
```

## Compatibility

- Python 3.10+
- No third-party runtime dependencies.
- Git is required only for `--git-diff`.
- Graphviz is optional and required only to render DOT output.

## Known limitations

- The JS/TS scanner is a lightweight lexer, not a complete ECMAScript/TypeScript parser.
- Computed dynamic imports, template-literal imports, inherited tsconfig chains, project references, package exports maps, and bundler-specific resolution are not implemented.
- Python namespace packages and runtime path mutation are not resolved.
- Static import evidence is not proof of runtime execution.
- ImpactWeft is not a vulnerability scanner and does not calculate a calibrated risk score.
- The demo SVG is an illustration, not a captured terminal recording.
