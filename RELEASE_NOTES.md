# ImpactWeft v0.4.0

ImpactWeft v0.4.0 adopts the new product identity and introduces a first-class `impactweft` command while preserving the previous CLI and Python namespace for compatibility.

## Highlights

- Rename the Python distribution from `repomind` to `impactweft`.
- Add the `impactweft` executable as the primary CLI entry point.
- Keep `repomind` as a compatibility command for existing scripts.
- Refresh the project README, SVG banner, documentation, and agent Skill names.
- Standardize generated report names as `impactweft-report.md` and `impactweft-report.json`.
- Replace the generic security-policy placeholder with project-specific reporting guidance.
- Keep the product scope unchanged: local static-import analysis with evidence-backed impact paths.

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
- Existing `repomind` command and `repomind` Python module namespace remain available.
- Git is needed only for `--git-diff`.
- Graphviz is optional and needed only to render DOT output.

## Known limitations

- Python namespace packages and runtime path changes may be missed.
- JavaScript/TypeScript import extraction remains regex-based.
- Dynamic imports, aliases, TypeScript path mappings, and framework-specific resolution may be missed.
- Impact results are static-import review evidence, not proof of runtime behavior.
- ImpactWeft is not a vulnerability scanner and does not calculate a calibrated risk score.
