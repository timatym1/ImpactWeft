# Competitive Analysis and Product Positioning

Research snapshot: 2026-12-14. This is a point-in-time review of public project descriptions and READMEs, not a complete market census.

## Direct and adjacent competitors

| Project | Publicly described strengths | Implication |
|---|---|---|
| [RepoRipple](https://github.com/adiarora06/RepoRipple) | Local-first deterministic impact analysis for Python, JS, and TS; Git diff, test suggestions, risk areas, CI/PR gating, HTML impact map, optional LLM explanation | Closest direct competitor. Git-diff impact and language count alone are not unique. |
| [CodeGraph](https://github.com/colbymchenry/codegraph) | Local graph engine, symbol/call edges, 30+ languages, framework-aware relationships, affected CLI, broad agent integrations | Do not compete on language breadth or full symbol-level graphs in this lightweight release. |
| [GitNexus](https://github.com/abhigyanpatwari/GitNexus) | Knowledge graph, call chains, impact analysis, Git diff, MCP tools, graph UI, agent integrations | Broad graph and agent workflow platform. |
| [codebase-memory-mcp](https://github.com/DeusData/codebase-memory-mcp) | Persistent code knowledge graph, Tree-sitter, broad language support, hybrid LSP resolution, MCP tools | Stronger persistent graph and language breadth. |
| [codemap](https://github.com/kogriv/codemap) | Python source-only static code graph, architecture/change review, multiple graph renderers, evidence-labelled capability claims | Closest Python-focused adjacent tool; evidence discipline is shared. |
| [BlastScope](https://github.com/rahulbansalcs/BlastScope) | Git impact platform with symbol-level analysis, dashboard, graph, API endpoints, risk concepts | More expansive platform direction with more infrastructure complexity. |

Additional landscape references: [awesome-ai-tools](https://github.com/QAInsights/awesome-ai-tools) and [GitHub repo-map topic index](https://github.com/topics/repo-map).

## What is different about ImpactWeft

ImpactWeft should not pretend it has more language coverage or deeper analysis than mature graph engines. Its product wedge is a deliberately small and auditable workflow:

1. Scan a local repository with bounded file count and size.
2. Resolve only explicitly supported local static imports.
3. Attach source path, line number, import expression, and resolver identity to every resolved edge.
4. Trace the shortest discovered import chain from a changed file to each affected file.
5. Mark deleted, unscanned, and unresolved paths rather than silently dropping uncertainty.
6. Export Markdown, JSON, and a simple DOT graph without a service, model key, or runtime dependency.

The user promise is: show the import evidence behind the impact result, not understand every possible runtime relationship.

## Honest coverage comparison

- ImpactWeft supports Python AST imports and heuristic JS/TS relative imports.
- Python resolution is limited to scanned regular packages/modules; namespace packages and runtime path changes may be missed.
- JS/TS extraction is regex-based and not a full parser.
- ImpactWeft does not yet map tests to production modules, parse call graphs, infer runtime execution, or provide PR comments.
- ImpactWeft does not perform vulnerability detection or produce a calibrated risk score.

## Strategy

Win on low setup cost, transparency, and a clear evidence trail. Avoid adding a dashboard, database, vector store, or mandatory LLM until user feedback and benchmarks justify the complexity.

## Success metrics

- Precision and recall of local dependency edges on curated fixtures.
- Percentage of impact results with a complete line-backed evidence path.
- False-positive rate from external imports accidentally resolved as local.
- Runtime and memory on small, medium, and large repositories.
- Time required to produce a useful review checklist.
- Test-selection precision/recall once test mapping exists.
