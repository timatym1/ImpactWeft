# RepoMind v0.3.0

RepoMind v0.3.0 adds package-aware Python dependency resolution and makes change-impact results traceable to exact import statements.

## Highlights

- Resolve Python imports to local modules in scanned regular packages using the standard-library AST.
- Record source line, import reference, resolver, and resolved target for supported dependency edges.
- Include shortest discovered import chains for direct and transitive impact results.
- Discover staged, unstaged, deleted, and untracked Git changes without running project code or hooks.
- Compare the worktree with a base ref using --git-diff --base.
- Export resolved dependency edges to Graphviz DOT with --graph-dot.
- Add CLI version reporting with --version.
- Update Codex and Claude Code Skill instructions.

## Example

~~~bash
repomind ./my-project \
  --git-diff \
  --base origin/main \
  --graph-dot ./repomind-output/dependencies.dot \
  --output ./repomind-output
~~~

## Compatibility

- Python 3.10+
- No runtime third-party dependencies.
- Git is needed only for --git-diff.
- Graphviz is optional and needed only to render DOT output.

## Known limitations

- Python namespace packages and runtime path changes may be missed.
- JavaScript/TypeScript import extraction remains regex-based.
- Dynamic imports, aliases, TypeScript path mappings, and framework-specific resolution may be missed.
- Impact results are static-import review evidence, not proof of runtime behavior.
- RepoMind is not a security scanner and does not calculate a calibrated risk score.
