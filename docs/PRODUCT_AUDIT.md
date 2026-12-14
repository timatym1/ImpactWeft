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
| CI | Python 3.10, 3.11, 3.12 | Unit tests, package installation, and both CLI smoke checks run in the matrix. |
| Release | v0.4.1 | Complete ImpactWeft brand migration published after CI passed. |
| Package registry | Not published | PyPI publication remains a separate, deliberate release task. |
| Dependency updates | Dependabot configured | Weekly checks cover pip and GitHub Actions. |

## Code and architecture review

The code is split by responsibility: scanner, import resolution, impact traversal, Git integration, graph export, report serialization, and CLI orchestration. Runtime code uses the Python standard library.

The key product differentiator is evidence provenance. Resolved dependency edges carry source file, import expression, line, target, and resolver identity. Impact reports expose the chain behind each affected file.

## Repository hardening changes

- The test workflow now requests only `contents: read`.
- Checkout does not persist credentials into later build steps.
- CI runs have a bounded timeout and cancel superseded runs for the same branch or pull request.
- Python test coverage remains on 3.10, 3.11, and 3.12.
- Dependabot checks Python and GitHub Actions dependencies weekly.
- Package metadata exposes Homepage, Repository, Issues, and Changelog links.

## Risks and limitations

- Python namespace packages and runtime path mutation are not resolved.
- JavaScript/TypeScript import and re-export extraction uses Tree-sitter; configured tsconfig/jsconfig path aliases and index barrels are supported.
- Dynamic imports, aliases, TS path mappings, and framework-specific resolution may be missed.
- Git changes to deleted files can be identified, but dependencies into deleted modules cannot be fully reconstructed.
- No vulnerability detection, secret scanning, call graph, test mapping, or calibrated risk score is implemented.
- Actual Skill discovery has not been validated in Codex or Claude Code.
- Branch protection and the GitHub About Website field still need owner-side configuration.
- PyPI package-name availability and clean installation from a built distribution have not been verified.

## Recommended next actions

1. [x] CI run triggered by the hardening changes passed all three matrix jobs: https://github.com/timatym1/ImpactWeft/actions/runs/49267016782.
2. Enable branch protection or a ruleset for main and require the test workflow.
3. Update the GitHub About Website field to the v0.4.1 release:
   https://github.com/timatym1/ImpactWeft/releases/tag/v0.4.1
4. Validate Codex and Claude Code Skill discovery in their actual host applications.
5. Build and inspect wheel/sdist artifacts, test a clean installation, and check PyPI name availability before publishing.
6. Add test-to-source mapping only after building a measurable evaluation set.

## Verification evidence

- Complete rebrand CI matrix: https://github.com/timatym1/ImpactWeft/actions/runs/49266059015
- Latest documentation CI before hardening: https://github.com/timatym1/ImpactWeft/actions/runs/49266414499
- Repository hardening CI: https://github.com/timatym1/ImpactWeft/actions/runs/49267016782
- v0.4.1 release: https://github.com/timatym1/ImpactWeft/releases/tag/v0.4.1

The latest hardening commit passed the Python 3.10, 3.11, and 3.12 matrix, including unit tests, package installation, and both CLI smoke checks (run 49267016782).
