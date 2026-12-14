# Competitive Analysis and Positioning

**Research snapshot:** 2026-12-14. Public repository descriptions and READMEs were reviewed. Features can change; this is a point-in-time positioning note, not an exhaustive market census.

## What the name collision means

"RepoMind" is already used by multiple unrelated GitHub projects. This creates search and identity friction. The repository should keep a distinctive one-line description and a clear feature identity now; consider a rename before a public release. Any replacement name must be checked for GitHub, package-registry, domain, and trademark conflicts before adoption.

## Representative projects

| Project | Publicly described focus | Positioning implication |
|---|---|---|
| [403errors/repomind](https://github.com/403errors/repomind) | Hosted/browser-first AI analysis of public GitHub repositories, chat, architecture maps, and security scanning | Do not compete on "chat with any repo" or broad dashboard claims |
| [Nei-Xin/repomind](https://github.com/Nei-Xin/repomind) | Evidence-backed repository memory across agent sessions, with module narratives and reusable knowledge | Do not position this project as another persistent agent-memory store |
| [gynnash/RepoMind](https://github.com/gynnash/RepoMind) | Research and extraction of reusable implementation and architecture patterns from public repositories | Do not make cross-repository pattern search the core promise |
| [lilibbz/repomind](https://github.com/lilibbz/repomind) | Task-specific context-load plans that rank files and modules for an AI coding task | Go beyond "which files should I read" by tracing reverse dependencies from changed files |

## Our product wedge

**RepoMind answers: "What else could this change affect, and what should I verify next?"**

The first differentiator is not an LLM response. It is a reproducible graph traversal over supported static import edges:

1. User supplies one or more changed repository-relative paths.
2. RepoMind validates those paths against the bounded local inventory.
3. The engine follows reverse dependency edges.
4. The report separates direct from transitive dependents.
5. The report labels its evidence scope and lists what static analysis cannot see.

This makes the output useful before code review and test selection, while remaining local-first and model-independent.

## What we must not claim yet

- Complete architecture understanding.
- Full dependency resolution across languages.
- Runtime call-graph or data-flow analysis.
- Security audit or vulnerability detection.
- A reliable numeric change-risk score.
- Automatic test selection until test-to-code mapping is implemented and evaluated.

## Roadmap that strengthens the wedge

### Near term
- Resolve Python imports to local modules.
- Export the graph as JSON and Graphviz DOT.
- Read changed paths from a Git diff.
- Show dependency paths explaining why each file is affected.

### Medium term
- Add a CI / pull-request mode that posts affected files and suggested verification targets.
- Map tests to source modules using explicit imports and conservative naming evidence.
- Add language adapters behind a stable edge schema.

### Later, only with evaluation
- Historical change co-occurrence and ownership signals.
- Calibrated change-risk estimates with a published evaluation set.
- Optional LLM summaries that explain evidence but never replace the deterministic graph.

## Success metrics

- Precision of direct/transitive dependency edges on curated fixtures.
- Recall against known imports in supported languages.
- False-positive and false-negative rates for change-impact sets.
- Time from changed-file list to actionable review checklist.
- CI runtime and memory use on small, medium, and large repositories.

## Research sources

- https://github.com/403errors/repomind
- https://github.com/Nei-Xin/repomind
- https://github.com/gynnash/RepoMind
- https://github.com/lilibbz/repomind
