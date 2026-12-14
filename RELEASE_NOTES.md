# ImpactWeft v0.4.1

This is the complete ImpactWeft brand migration release. It supersedes the interim v0.4.0 metadata release.

## Highlights

- Adopt ImpactWeft consistently across the project identity, README, SVG banner, documentation, and release workflow.
- Publish the `impactweft` Python distribution.
- Add `impactweft` as the primary CLI command.
- Preserve `impactweft` as a compatibility command and Python module namespace.
- Rename generated reports to `impactweft-report.md` and `impactweft-report.json`.
- Rename Codex and Claude Code Skill directories and metadata.
- Add issue and pull-request templates.
- Replace the generic security-policy placeholder with project-specific guidance.

## Install

~~~bash
git clone https://github.com/timatym1/ImpactWeft.git
cd ImpactWeft
python -m pip install .
impactweft --version
~~~

## Compatibility

- Python 3.10+
- No runtime third-party dependencies.
- Existing `impactweft` command and `impactweft` Python module namespace remain available.
- Git is needed only for `--git-diff`.
- Graphviz is optional and needed only to render DOT output.

## Known limitations

- Python namespace packages and runtime path changes may be missed.
- JavaScript/TypeScript import extraction uses Tree-sitter syntax trees and supports configured tsconfig/jsconfig aliases and index barrels.
- Dynamic imports, aliases, TypeScript path mappings, and framework-specific resolution may be missed.
- Impact results are static-import review evidence, not proof of runtime behavior.
- ImpactWeft is not a vulnerability scanner and does not calculate a calibrated risk score.
