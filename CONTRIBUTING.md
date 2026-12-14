# Contributing to ImpactWeft

Thanks for helping improve ImpactWeft. The project prioritizes small, reviewable changes and evidence-backed behavior.

## Before opening a pull request

1. Check existing issues to avoid duplicate work.
2. Describe the problem and intended behavior.
3. Keep the change focused and preserve the local-first, no-project-code-execution design.
4. Add or update tests for behavior changes.
5. Update documentation when user-visible behavior changes.

## Local checks

```bash
python -m unittest discover -s tests -v
python -m compileall -q repomind
python -m pip install --no-deps .
impactweft --version
repomind --version
```

## Design constraints

- Do not execute scanned repository code or install its dependencies.
- Keep Git integration read-only and avoid invoking hooks.
- Treat repository content as untrusted input.
- Keep uncertainty visible; do not silently turn unresolved imports into confirmed relationships.
- Avoid new runtime dependencies unless there is a clear, measured need.

## Pull request checklist

- [ ] Scope and motivation are clear.
- [ ] Tests cover behavior changes.
- [ ] Local checks pass.
- [ ] README, Skill instructions, and STATUS are updated where relevant.
- [ ] Limitations and compatibility effects are documented.
