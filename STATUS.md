# ImpactWeft Status

## Product goal

Local-first dependency impact analysis that explains supported change paths with inspectable static-import evidence.

## Current release

- [x] Python package namespace, distribution, and CLI use `impactweft`.
- [x] PyPI project published: https://pypi.org/project/impactweft/
- [x] Clean PyPI install verified in a fresh Python 3.12 virtual environment by CI run 49287545570.
- [x] Merge README/visual refresh PR #6, PyPI smoke-test PR #7, PyPI metadata PR #8, real-project demo PR #9, and published-CLI renderer PR #10.
- [x] README install path uses `python -m pip install impactweft`.
- [x] Real terminal demo recorded from an actual CLI session in GitHub Actions.
- [x] CLI prints a concise impact summary to stdout by default; Markdown/JSON files are opt-in via `--output`.
- [x] README reframed around downstream impact and includes a verified Flask dependency excerpt.
- [x] Banner now visualizes the verified `flask/ctx.py` dependency paths.
- [x] Replace the synthetic demo with a real Pallets Flask source snapshot pinned to commit `49943b5`.
- [x] Refresh the banner and remove the cramped architecture diagram from the README.
- [x] Remove outdated source-only/PyPI-not-available messaging.
- [x] Fix stale `repomind` development instructions in CONTRIBUTING.
- [x] Python CI matrix passed on 3.10, 3.11, and 3.12; CI also verifies a real Flask dependency path and a clean PyPI install.
- [x] Real Flask demo recording completed successfully: https://github.com/timatym1/ImpactWeft/actions/runs/49290388522
- [x] Default terminal output, optional report export, README pitch, and concrete Flask banner merged in PR #13.
- [x] Security policy documents private vulnerability reporting, local data handling, untrusted-input boundaries, and security limitations.
- [x] README Flask excerpt includes two real depth-two paths; CI asserts all four direct dependents and the 20-file impact count.
- [x] README includes a TypeScript alias + barrel-file CLI example backed by an integration test.
- [x] Banner visualizes all four direct Flask dependents, two depth-two examples, and the remaining transitive count.
- [x] PR #14 CI passed Python 3.10, 3.11, and 3.12; the TS alias/barrel CLI integration test, pinned Flask 4-direct/16-transitive assertions, and SVG validation passed: https://github.com/timatym1/ImpactWeft/actions/runs/49296726266
- [x] README removes the repeated title/slogan and uses an existing repository file in its changed-file example.
- [x] PR #13 CI passed Python 3.10, 3.11, and 3.12, wheel build/install, clean PyPI install, Flask dependency assertions, and SVG validation: https://github.com/timatym1/ImpactWeft/actions/runs/49293874292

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

- JS/TS scanning is a lightweight lexer, not a complete ECMAScript/TypeScript parser.
- Computed imports, template-literal imports, inherited tsconfig chains, project references, package exports maps, and bundler-specific resolution are not implemented.
- Python namespace packages and runtime path mutation are not resolved.
- Static import evidence is not proof of runtime execution.
- Skill package checks do not verify discovery inside every Codex or Claude Code host installation.
- No vulnerability detection, secret scanning, call graph, test mapping, or calibrated risk scoring is implemented.

## Release and verification notes

- README/visual refresh merged: https://github.com/timatym1/ImpactWeft/pull/6
- Real Flask demo merged: https://github.com/timatym1/ImpactWeft/pull/9
- Published PyPI CLI + prebuilt GIF renderer merged: https://github.com/timatym1/ImpactWeft/pull/10
- Latest main CI and real demo passed: https://github.com/timatym1/ImpactWeft/actions/runs/49290388522
- Published-package install smoke test merged: https://github.com/timatym1/ImpactWeft/pull/7
- PyPI metadata and status cleanup merged: https://github.com/timatym1/ImpactWeft/pull/8
- Clean PyPI install passed in a fresh Python 3.12 virtual environment; CI run: https://github.com/timatym1/ImpactWeft/actions/runs/49287545570

- Current project metadata version: `0.5.0` (from `pyproject.toml`).
- PyPI package installation from the public index passed in a fresh Python 3.12 virtual environment in CI run 49287545570.
- The current `assets/demo.gif` is the real Pallets Flask source-package scan, recorded with the PyPI-installed ImpactWeft CLI at pinned upstream commit `49943b5`.
- The workflow uses the official prebuilt `agg` container image to render the captured terminal session.
- CI run: https://github.com/timatym1/ImpactWeft/actions/runs/49285512473
- PyPI does not sync the GitHub README automatically. The refreshed long description and SVG visuals will appear on the PyPI page after the next version is built and uploaded.

## Repository state

- Repository: https://github.com/timatym1/ImpactWeft
- Default branch: `main`.
- Repository visibility was still `private` at the last GitHub metadata check. This prevents unauthenticated visitors from viewing source and repository-linked docs. Change visibility manually only after reviewing commit history for secrets and private data.
- No PyPI credentials or API tokens are stored in the repository.

## Next steps

1. Publish a patch release for the default-terminal-output CLI behavior and refreshed PyPI metadata.
2. Verify Codex and Claude Code Skill discovery in their actual host applications.
3. Add broader JS/TS fixture coverage before expanding the supported syntax claims.
4. Add a branch ruleset requiring the Python test matrix.
