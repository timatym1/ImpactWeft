# ImpactWeft v0.6.0

ImpactWeft 0.6.0 improves the command-line workflow, impact visibility, and GitHub pull-request integration.

## Highlights

- Detect the nearest Git/project root automatically.
- Accept changed file paths directly, including unique basename matching and fuzzy suggestions for unresolved paths.
- Default an argument-free invocation to Git worktree changes.
- Add the `iw` command alias.
- Render colored Unicode dependency trees, with plain-text output for non-TTY terminals and `NO_COLOR` support.
- Separate production and test dependents, report transparent blast-radius heuristic tiers, and suggest pytest commands.
- Generate standalone interactive HTML/SVG impact reports with selectable dependency nodes.
- Add GitHub Actions summaries, annotations, downloadable artifacts, and an idempotent same-repository PR comment.
- Add regression coverage for path resolution, CLI behavior, risk grouping, and HTML reports.

## Install

```bash
python -m pip install --upgrade impactweft
```

## Quick start

```bash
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
- JavaScript/TypeScript analysis is a lightweight static-import lexer, not a complete language parser.
- Risk levels are blast-radius heuristics, not calibrated defect probabilities.
- Static import evidence does not prove runtime execution.
