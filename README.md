<p align="center">
  <img src="assets/banner.svg" alt="ImpactWeft: see which files depend on the code you're changing" width="100%">
</p>

<h1 align="center">ImpactWeft</h1>
<p align="center"><strong>Know the blast radius before you or your AI coding agent change a file.</strong></p>
<p align="center">Local dependency impact analysis with source-line evidence.</p>

<p align="center">
  <a href="https://github.com/timatym1/ImpactWeft/actions/workflows/tests.yml"><img src="https://github.com/timatym1/ImpactWeft/actions/workflows/tests.yml/badge.svg?branch=main" alt="CI"></a>
  <a href="https://pypi.org/project/impactweft/"><img src="https://img.shields.io/pypi/v/impactweft" alt="PyPI version"></a>
  <a href="https://github.com/timatym1/ImpactWeft/releases"><img src="https://img.shields.io/github/v/release/timatym1/ImpactWeft?display_name=tag" alt="Latest GitHub release"></a>
  <a href="https://github.com/timatym1/ImpactWeft/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT License"></a>
</p>

<p align="center">
  <a href="https://pypi.org/project/impactweft/"><strong>PyPI</strong></a> ·
  <a href="https://github.com/timatym1/ImpactWeft/releases"><strong>Releases</strong></a> ·
  <a href="CONTRIBUTING.md"><strong>Contribute</strong></a> ·
  <a href="https://github.com/timatym1/ImpactWeft/issues"><strong>Issues</strong></a>
</p>

---

## A one-file change can have a repository-wide blast radius.

AI coding agents can edit quickly. The hard part is knowing what else depends on the file they touched.

ImpactWeft scans your repository and traces supported import dependencies from changed files to their direct and transitive dependents. Each resolved path includes the importing file and source line, so you can review the evidence instead of trusting a guess.

Use it before accepting an AI-generated refactor, reviewing a pull request, or changing a shared module. The scan runs locally and does not execute project code.

## Why ImpactWeft

- **See downstream impact:** identify files that directly or transitively import changed files.
- **Inspect the evidence:** follow resolved import paths with source file names and line numbers.
- **Stay local:** no API keys, model calls, source uploads, or third-party runtime dependencies.
- **Review Git changes:** discover staged, unstaged, deleted, and untracked paths with `--git-diff`.
- **Work across stacks:** Python AST imports plus token-based JavaScript/TypeScript import discovery.
- **Fit agent workflows:** included Skill instructions for Codex and Claude Code.

## Start in seconds

Install:

```bash
python -m pip install impactweft
```

From your repository, inspect the current Git worktree:

```bash
impactweft . --git-diff
```

Or check a specific changed file:

```bash
impactweft . --changed src/auth.py
```

**No output directory is required.** ImpactWeft prints a concise impact summary in the terminal by default. Add `--output ./impactweft-output` when you also want Markdown and JSON reports written to disk.

## Real-world demo: Pallets Flask

![ImpactWeft analyzing a real Flask source snapshot](assets/demo.gif)

The recording uses the PyPI-installed CLI against [Pallets Flask](https://github.com/pallets/flask), pinned to commit [`49943b5`](https://github.com/pallets/flask/commit/49943b5a94413a530761350f04e896f76e8d620e), and analyzes `flask/ctx.py`.

The CI run captures the CLI output from the pinned source snapshot. Here is the real terminal excerpt:

```text
ImpactWeft · src
Scanned 26 files · Markdown, Python

Change impact
Changed: flask/ctx.py
Affected files: 20

DEPTH  DEPENDENT FILE              IMPORT EVIDENCE
-----  --------------------------  ------------------------
1      flask/__init__.py           flask/__init__.py:5
1      flask/app.py                flask/app.py:32
1      flask/globals.py             flask/globals.py:10
1      flask/templating.py          flask/templating.py:10
...
```

This excerpt is from the actual PyPI-installed CLI run in CI, not a hand-written example. The scan found 20 affected files in total; the table above shows the four direct dependents. Flask is distributed under the BSD-3-Clause license; CI clones the upstream repository and does not modify or redistribute it.

## What the scan does

1. Inventories supported source files within configured scan limits.
2. Extracts Python imports using the Python AST and JavaScript/TypeScript imports using a lightweight token scanner.
3. Resolves supported local paths, including common extensions, barrel files, and configured `tsconfig`/`jsconfig` aliases.
4. Builds a reverse dependency graph and traces direct and transitive dependents of changed files.
5. Prints a terminal summary or writes Markdown and JSON evidence reports.

## Useful commands

Scan a repository:

```bash
impactweft ./my-project
```

Review current Git changes and export reports:

```bash
impactweft ./my-project --git-diff --output ./impactweft-output
```

Compare against a base ref:

```bash
impactweft ./my-project --git-diff --base origin/main
```

Check multiple files:

```bash
impactweft ./my-project \
  --changed src/store.py \
  --changed src/api/client.ts
```

Export a Graphviz dependency graph:

```bash
impactweft ./my-project --graph-dot ./dependencies.dot
```

Use `impactweft --help` for all options. Git is required only for `--git-diff`; Graphviz is optional and only needed to render DOT output.

## Coverage

| Area | Supported behavior |
|---|---|
| Python | AST import extraction and conservative local module/package resolution |
| JavaScript / TypeScript | Literal imports, re-exports, dynamic imports, literal `require()`, relative paths, common extensions, `index.*` barrels, and configured `paths`/`baseUrl` aliases |
| Change discovery | Staged, unstaged, deleted, and untracked Git paths; optional base-ref comparison |
| Impact | Direct and transitive reverse-dependency traversal with source-line evidence |
| Reports | Terminal summary, Markdown, JSON, and Graphviz DOT |
| Agent workflows | Codex and Claude Code Skill instructions |

ImpactWeft analyzes resolved static-import relationships in the scanned snapshot. It is not a runtime call graph: computed imports, full TypeScript compiler semantics, inherited tsconfig chains, project references, package export maps, bundler-specific resolution, Python namespace packages, and runtime path mutation are not currently covered. A listed dependent is a review candidate, not proof that a runtime defect exists.

## Agent Skills

- **Codex:** `.agents/skills/impactweft/`
- **Claude Code:** `.claude/skills/impactweft/`

The root `SKILL.md` is the canonical workflow.

## Development

```bash
python -m unittest discover -s tests -v
python -m compileall -q impactweft
python -m pip install --no-deps .
impactweft --version
```

CI tests Python 3.10, 3.11, and 3.12, builds source and wheel distributions, checks a clean PyPI install, and verifies a real Flask dependency path.

## Project links

- [Install from PyPI](https://pypi.org/project/impactweft/)
- [Latest GitHub releases](https://github.com/timatym1/ImpactWeft/releases)
- [Changelog](CHANGELOG.md)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)

## License

ImpactWeft is released under the [MIT License](LICENSE).
