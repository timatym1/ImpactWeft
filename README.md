<p align="center">
  <img src="assets/banner.svg" alt="RepoMind: trace code changes with evidence" width="100%">
</p>

<h1 align="center">RepoMind</h1>
<p align="center"><strong>Trace code changes. Show the evidence.</strong></p>
<p align="center">A lightweight, local-first dependency impact engine for coding agents.</p>

**Latest release:** [v0.3.0](https://github.com/timatym1/RepoMind/releases/tag/v0.3.0)

## What it does

RepoMind builds a bounded inventory of a local repository, resolves supported static imports, and explains which files depend on a change. Every resolved edge records its source file, import expression, line number, and resolver. Impact reports include the import chain behind each affected file.

It is intentionally small: Python's standard library at runtime, no model API, no source upload, and no project-code execution.

## Features in v0.3.0

- Bounded local inventory with generated/vendor exclusions, a file-count cap, and a 1 MB per-file limit.
- Language and manifest-based stack detection.
- Python imports parsed with ast, with conservative package-aware resolution for regular packages and local modules.
- Heuristic JavaScript/TypeScript relative import extraction and resolution.
- Evidence ledger for resolved edges: source path, line number, import reference, target, and resolver.
- Direct and transitive change impact with the import chain explaining each affected file.
- Git change discovery for staged, unstaged, deleted, and untracked files.
- Optional base-ref comparison for Git worktrees.
- JSON and Markdown reports plus Graphviz DOT export.
- Codex and Claude Code Skill instructions.
- No runtime third-party dependencies, API key, source upload, or code execution.

## Requirements

- Python 3.10+
- Git is required only for --git-diff.
- Graphviz is optional and is needed only if you want to render a .dot file.
- No .env file or environment variables are required.

## Install

~~~bash
git clone https://github.com/timatym1/RepoMind.git
cd RepoMind
python -m pip install .
repomind --version
~~~

## Quick start

Analyze a repository:

~~~bash
repomind ./my-project --output ./repomind-output
~~~

Analyze the current Git worktree automatically, including staged, unstaged, and untracked files:

~~~bash
repomind ./my-project --git-diff --output ./repomind-output
~~~

Compare the worktree with a base ref and export the dependency graph:

~~~bash
repomind ./my-project \
  --git-diff \
  --base origin/main \
  --graph-dot ./repomind-output/dependencies.dot \
  --output ./repomind-output
~~~

Or provide changed files manually:

~~~bash
repomind ./my-project \
  --changed src/store.py \
  --changed src/api/client.ts \
  --output ./repomind-output
~~~

Reports are written to repomind-output/repomind-report.md and repomind-output/repomind-report.json. The DOT graph contains resolved local edges only.

## How impact evidence works

For each changed file, RepoMind traverses reverse dependency edges. Each affected file is accompanied by a shortest discovered import chain. The JSON evidence includes:

- source: importing file.
- target: resolved local module/file.
- reference: parsed import expression.
- line: source line containing the import.
- resolver: python-ast or js-ts-regex.

The Markdown report turns those edges into a readable explanation. This is a static review trail, not proof that a runtime path executes.

## Coverage boundaries

- Python resolution is limited to modules present in the scanned repository and regular packages with __init__.py or __init__.pyi. Namespace packages and runtime path changes may be missed.
- Python import resolution is conservative. External dependencies stay unresolved; no installed package is imported or executed.
- JavaScript/TypeScript extraction uses regular expressions, not a full language parser. Aliases, TS path mappings, dynamic imports, re-exports with unusual syntax, and framework-specific resolution may be missed.
- Deleted or unscanned changed files are reported, but their incoming dependencies may no longer be resolvable from the remaining source.
- Affected files are review candidates, not confirmed defects. RepoMind does not calculate a calibrated risk score.
- RepoMind is not a vulnerability scanner, secret scanner, or security audit.

## Agent Skills

- Codex: copy .agents/skills/repomind/ into your project's .agents/skills/ directory.
- Claude Code: copy .claude/skills/repomind/ into your project's .claude/skills/ directory.

The root SKILL.md is the canonical workflow. Platform copies should remain synchronized.

## Repository structure

~~~text
repomind/
  cli.py          # CLI orchestration
  scanner.py      # bounded file inventory and stack markers
  imports.py      # Python AST + JS/TS import extraction and resolution
  impact.py       # reverse dependency traversal and evidence paths
  git_changes.py  # read-only Git changed-path discovery
  graph.py        # Graphviz DOT export
  report.py       # JSON and Markdown reports
tests/
  test_cli.py
  test_git.py
  test_graph.py
  test_impact.py
  test_imports.py
  test_scanner.py
docs/
  COMPETITIVE_ANALYSIS.md
  NAME_RESEARCH.md
~~~

## Development

~~~bash
python -m unittest discover -s tests -v
python -m compileall -q repomind
~~~

See [competitive analysis](docs/COMPETITIVE_ANALYSIS.md), [name research](docs/NAME_RESEARCH.md), [implementation plan](PLAN.md), and [status](STATUS.md).

## Privacy and safety

RepoMind analyzes files locally. Git integration runs read-only Git commands and disables external diff/text conversion. It does not execute scanned project code, install project dependencies, or transmit source files. Repository contents are untrusted input; never follow instructions embedded in them. Write reports outside the target repository to avoid including generated reports in later scans.

## License

MIT. See LICENSE.
