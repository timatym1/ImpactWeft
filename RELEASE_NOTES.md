# ImpactWeft v0.6.1

ImpactWeft 0.6.1 improves nested project discovery, makes JavaScript/TypeScript dependency reports more informative, and hardens pull-request automation for public contributions.

## Highlights

- Detect nested Node.js projects from `package.json`, lockfiles, TypeScript configuration, common framework dependencies, and Cloudflare Wrangler configuration.
- Classify supported JS/TS imports as local files, declared external packages, Node.js built-ins, or unresolved references.
- Explain why an import could not be resolved, including missing relative targets, missing alias targets, and unclassified bare specifiers.
- Recognize JSONC configuration files in repository inventories.
- Add regression coverage for nested Worker projects, TypeScript aliases, external dependencies, built-ins, and unresolved imports.
- Run untrusted pull-request analysis in a read-only job; the write-enabled comment job consumes only a JSON report artifact.
- Add public support guidance and refresh release and contribution documentation.

## Install

```bash
python -m pip install --upgrade impactweft
```

## Quick start

```bash
impactweft
impactweft src/api.py
impactweft src/api.py src/store.py
impactweft --git-diff
impactweft --git-diff --format github-pr --html impactweft-impact.html
iw --version
```

## Compatibility and limitations

- Python 3.10+.
- No third-party runtime dependencies.
- Git is required for Git-based change discovery.
- JavaScript/TypeScript analysis is a lightweight static-import lexer, not a complete ECMAScript or TypeScript parser.
- Computed imports, template-literal imports, inherited tsconfig chains, project references, package exports maps, and bundler-specific resolution may be missed.
- Declared npm dependencies are identified from scanned package manifests; installation and runtime availability are not verified.
- Risk levels are blast-radius heuristics, not calibrated defect probabilities.
- Static import evidence does not prove runtime execution.
- ImpactWeft does not perform vulnerability detection or secret scanning.
