<p align="center">
  <img src="assets/banner.svg" alt="ImpactWeft: see which files depend on the code you're changing" width="100%">
</p>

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
  <a href="SUPPORT.md"><strong>Support</strong></a> ·
  <a href="SECURITY.md"><strong>Security</strong></a> ·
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
- **Understand unresolved imports:** distinguish local paths, declared npm dependencies, Node.js built-ins, and imports that still need investigation.
- **Stay local:** no API keys, model calls, source uploads, or third-party runtime dependencies.
- **Review Git changes:** discover staged, unstaged, deleted, and untracked paths with `--git-diff`.
- **Work across stacks:** Python AST imports plus token-based JavaScript/TypeScript import discovery.
- **Fit agent workflows:** included Skill instructions for Codex and Claude Code.

## Start in seconds

Install the published package:

```bash
python -m pip install --upgrade impactweft
```

From anywhere inside a Git checkout, inspect current changes with the short default command:

```bash
impactweft
# or: iw
```

Pass changed files directly. Paths are resolved from the repository root; unique basenames and Windows-style separators are accepted:

```bash
impactweft cli.py
impactweft src/store.py src/api/client.ts
```

The legacy `--changed` and explicit repository-directory forms remain supported.

**No output directory is required.** ImpactWeft prints a concise impact summary in the terminal by default. Add `--output ./impactweft-output` when you also want Markdown and JSON reports written to disk.

## Real-world demo: Pallets Flask

![ImpactWeft analyzing a real Flask source snapshot](assets/demo.gif)

The recording uses the PyPI-installed CLI against [Pallets Flask](https://github.com/pallets/flask), pinned to commit [`49943b5`](https://github.com/pallets/flask/commit/49943b5a94413a530761350f04e896f76e8d620e), and analyzes `flask/ctx.py`.

The CI run captures the CLI output from the pinned source snapshot. Here is the real terminal excerpt, including both direct and transitive evidence:

```text
Change impact
Changed: flask/ctx.py
Affected files: 20

DEPTH  DEPENDENT FILE              IMPORT EVIDENCE
-----  --------------------------  -----------------------------------------------
1      flask/__init__.py           flask/__init__.py:5
1      flask/app.py                flask/app.py:32
1      flask/globals.py            flask/globals.py:10
1      flask/templating.py         flask/templating.py:10
2      flask/__main__.py           flask/__init__.py:5 -> flask/__main__.py:1
2      flask/blueprints.py         flask/__init__.py:5 -> flask/blueprints.py:7
... and 14 more affected file(s)
```

The captured scan found **4 direct** and **16 transitive** dependents (20 affected files total). The excerpt shows two of the transitive paths; the complete terminal report lists all 20. This is output from the PyPI-installed CLI in CI, not a hand-written illustration. Flask is distributed under the BSD-3-Clause license; CI clones the upstream repository and does not modify or redistribute it.

## JavaScript / TypeScript example

The JS/TS resolver is exercised with a TypeScript path alias and an `index.ts` barrel. This small fixture is covered by the CLI integration tests:

```text
src/
  components/
    button.tsx
    index.ts       # export { Button } from './button'
  pages/
    home.tsx       # import { Button } from '@/components'
tsconfig.json      # @/* -> src/*
```

With `src/components/button.tsx` marked as changed, the report follows the barrel to the page:

```text
Changed: src/components/button.tsx
Affected files: 2

DEPTH  DEPENDENT FILE             IMPORT EVIDENCE
1      src/components/index.ts    src/components/index.ts:1
2      src/pages/home.tsx         src/components/index.ts:1 -> src/pages/home.tsx:1
```

This demonstrates the supported alias-and-barrel path, not full TypeScript compiler compatibility. The resolver remains intentionally conservative.

## CLI experience

- Automatically detects the nearest Git or project root when file paths are supplied.
- Suggests close matches for missing paths and reports ambiguous basenames instead of guessing.
- Prints a colored Unicode dependency tree when stdout is an interactive terminal; plain output is used in pipes and CI.
- Separates production and test dependents and reports a transparent LOW / MEDIUM / HIGH blast-radius heuristic. This is not a defect probability or security rating.
- Generates a self-contained SVG-based HTML report with `--html` or opens it with `--view`. No Graphviz, server, or runtime dependency is needed.
- Registers both `impactweft` and the shorter `iw` executable.
- The PR workflow posts or updates one bot comment for same-repository pull requests, in addition to the Actions summary and annotations.

Examples:

```bash
impactweft --html impact.html
impactweft --view
impactweft --git-diff --format github-pr
```

## Visual tour

The diagrams below explain the workflow and the evidence model. They are original, illustrative project graphics rather than screenshots of a particular repository scan.

<p align="center">
  <img src="assets/overview.svg" alt="ImpactWeft workflow: discover changed files, extract imports, resolve dependencies, and report impact" width="100%">
</p>

<p align="center">
  <img src="assets/impact-path.svg" alt="Illustration of direct and transitive dependency paths with source-line evidence" width="100%">
</p>

<p align="center">
  <img src="assets/report-preview.svg" alt="Illustrative ImpactWeft terminal report with affected files and import evidence" width="100%">
</p>

## What the scan does

1. Inventories supported source files within configured scan limits.
2. Extracts Python imports using the Python AST and JavaScript/TypeScript imports using a lightweight token scanner.
3. Resolves supported local paths, including common extensions, barrel files, and configured `tsconfig`/`jsconfig` aliases.
4. Classifies declared npm dependencies and Node.js built-ins separately from local dependency edges; unresolved bare imports include a diagnostic reason.
5. Builds a reverse dependency graph and traces direct and transitive dependents of changed files.
6. Prints a terminal summary or writes Markdown and JSON evidence reports.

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
| JavaScript / TypeScript | Literal imports, re-exports, dynamic imports, literal `require()`, relative paths, common extensions, `index.*` barrels, configured `paths`/`baseUrl` aliases, declared npm dependency and Node.js built-in classification |
| Stack detection | Root and nested `package.json`, lockfiles, TypeScript config files, common framework dependencies, and Wrangler config markers |
| Change discovery | Staged, unstaged, deleted, and untracked Git paths; optional base-ref comparison |
| Impact | Direct and transitive reverse-dependency traversal with source-line evidence |
| Reports | Colored terminal tree, Markdown, JSON, Graphviz DOT, and standalone SVG/HTML |
| Agent workflows | Codex and Claude Code Skill instructions |

ImpactWeft analyzes resolved static-import relationships in the scanned snapshot. It is not a runtime call graph: computed imports, full TypeScript compiler semantics, inherited tsconfig chains, project references, package export maps, bundler-specific resolution, Python namespace packages, and runtime path mutation are not currently covered. Declared package dependencies are identified from scanned manifests; package installation and runtime availability are not verified. A listed dependent is a review candidate, not proof that a runtime defect exists.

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

CI tests Python 3.10, 3.11, and 3.12, builds source and wheel distributions, checks a clean PyPI install, and verifies a real Flask dependency path. The PR workflow adds an ImpactWeft summary to the GitHub Actions run and emits direct-dependent annotations.

## Project links

- [Install from PyPI](https://pypi.org/project/impactweft/)
- [Latest GitHub releases](https://github.com/timatym1/ImpactWeft/releases)
- [Changelog](CHANGELOG.md)
- [Contributing](CONTRIBUTING.md)
- [Security policy](SECURITY.md)

## License

ImpactWeft is released under the [MIT License](LICENSE).
