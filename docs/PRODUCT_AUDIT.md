# GitHub Repository Audit

**Audit date:** 2026-12-14  
**Repository:** https://github.com/timatym1/ImpactWeft

## Snapshot

| Area | Observed state | Recommendation |
|---|---|---|
| Visibility | Private | Keep private while validating the product; publish only when ready. |
| Default branch | main | Keep main as the release source. |
| Branch protection | Not enabled at last audit | Require CI checks and pull-request review before public launch. |
| Stars | 0 at last audit | Not a quality signal for a private project. |
| Open issues / PRs | 0 / 0 at last audit | Add issue templates before inviting contributors. |
| Description | Configured | Describes static dependency analysis and change-impact mapping for Python, JavaScript, and TypeScript. |
| Topics | Configured | Includes change-impact, dependency-graph, static-analysis, code-intelligence, Python, JavaScript, TypeScript, CLI, Git, and Graphviz topics. |
| License | MIT | Present. |
| CI | Python 3.10, 3.11, 3.12 | Rebrand commit must pass the matrix before v0.4.1 publication. |
| Release | v0.4.0 interim | Metadata rename only; v0.4.1 contains the complete brand migration. |
| Package registry | Not published | PyPI publication remains a separate release task. |

## Code and architecture review

The code is split by responsibility: scanner, import resolution, impact traversal, Git integration, graph export, report serialization, and CLI orchestration. Runtime code uses the Python standard library.

The key product differentiator is evidence provenance. Resolved dependency edges carry source file, import expression, line, target, and resolver identity. Impact reports expose the chain behind each affected file.

## Risks and limitations

- Python namespace packages and runtime path mutation are not resolved.
- JavaScript/TypeScript import extraction is regex-based.
- Dynamic imports, aliases, TS path mappings, and framework-specific resolution may be missed.
- Git changes to deleted files can be identified, but dependencies into deleted modules cannot be fully reconstructed.
- No vulnerability detection, secret scanning, call graph, test mapping, or calibrated risk score is implemented.
- Actual Skill discovery has not been validated in Codex or Claude Code.
- Repository settings still need manual hardening.

## Recommended GitHub hardening

1. Set repository description and focused topics.
2. Enable branch protection for main with required CI checks.
3. Add issue and pull-request templates.
4. Add Dependabot configuration if workflow dependencies expand.
5. Validate Codex and Claude Code Skill install paths.
6. Verify clean installation from the published package before PyPI release.

## Verification evidence

- Previous v0.3.0 tests: https://github.com/timatym1/ImpactWeft/actions/runs/49259671287
- Previous release workflow: https://github.com/timatym1/ImpactWeft/actions/runs/49259739106
- Previous release: https://github.com/timatym1/ImpactWeft/releases/tag/v0.3.0

Repository description and topics are configured. The Website field still points to the v0.3.0 release and should be updated to v0.4.1. Branch protection remains disabled.
