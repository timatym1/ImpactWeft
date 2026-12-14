# GitHub Repository Audit

**Audit date:** 2026-12-14  
**Repository:** https://github.com/timatym1/ImpactWeft

## Snapshot

| Area | Observed state | Recommendation |
|---|---|---|
| Visibility | Private | Keep private until public-launch checks and owner intent are clear. |
| Default branch | main | Keep main as the release source. |
| Branch protection | Not enabled at last audit | Require the test workflow before merging to main. |
| Description | Configured | Describes static dependency analysis and change-impact mapping for Python, JavaScript, and TypeScript. |
| Topics | Configured | Covers change-impact, dependency-graph, static-analysis, code intelligence, Python, JavaScript, TypeScript, CLI, Git, and Graphviz. |
| License | MIT | Present. |
| CI | Python 3.10, 3.11, 3.12 | Main CI passed tests, package build, wheel namespace assertion, wheel installation, and CLI smoke test. |
| Latest GitHub release | v0.5.0 | Published after the main CI matrix passed. |
| Package registry | Not published | PyPI publication requires owner-side Trusted Publisher setup and name availability check. |
| Dependency updates | Dependabot configured | Weekly checks cover pip and GitHub Actions. |

## Code and architecture review

The package is separated by responsibility: scanner, language-specific import discovery, impact traversal, Git integration, graph export, report serialization, and CLI orchestration. Runtime code uses the Python standard library.

Resolved dependency edges retain source file, import expression, line, target, and resolver identity. Impact reports expose the evidence chain behind each affected file.

## v0.5.0 changes released

- Rename the Python package namespace to `impactweft` and remove the old `repomind/` tree and CLI alias.
- Replace JS/TS regex extraction with a lightweight token scanner.
- Resolve relative imports, tsconfig/jsconfig `paths`, `baseUrl`, extension variants, and `index.*` barrels.
- Add regression tests for comments, static imports, re-exports, dynamic imports, aliases, and barrels.
- Add a manual PyPI Trusted Publishing workflow using OIDC.
- Add an explicitly illustrative README demo SVG.

## Risks and limitations

- The JS/TS scanner is not a complete ECMAScript/TypeScript parser.
- Computed imports, template-literal imports, inherited tsconfig chains, project references, package exports maps, and bundler-specific resolution may be missed.
- Python namespace packages and runtime path mutation are not resolved.
- Static impact paths do not prove runtime execution.
- No vulnerability detection, secret scanning, call graph, test mapping, or calibrated risk score is implemented.
- Actual Codex and Claude Code Skill discovery has not been validated.
- Branch protection and the GitHub About Website field still need owner-side configuration.
- PyPI project-name availability and Trusted Publisher setup remain unverified.

## Verification evidence

- PR #2: https://github.com/timatym1/ImpactWeft/pull/2
- PR CI, Python 3.10/3.11/3.12: https://github.com/timatym1/ImpactWeft/actions/runs/49273442562
- Main CI: https://github.com/timatym1/ImpactWeft/actions/runs/49273587400
- Release workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49273660404
- v0.5.0 release: https://github.com/timatym1/ImpactWeft/releases/tag/v0.5.0
