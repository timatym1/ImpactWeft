#!/usr/bin/env bash
set -euo pipefail

output="${RUNNER_TEMP:-/tmp}/impactweft-demo-report"
rm -rf "$output"
mkdir -p "$output"

if [[ -n "${IMPACTWEFT_DEMO_REPOSITORY:-}" ]]; then
  workspace="$(cd "$IMPACTWEFT_DEMO_REPOSITORY" && pwd)"
  changed_path="${IMPACTWEFT_DEMO_CHANGED_PATH:-src/flask/ctx.py}"
  if [[ ! -f "$workspace/$changed_path" ]]; then
    printf 'Changed file not found: %s\n' "$workspace/$changed_path" >&2
    exit 2
  fi
  revision="${IMPACTWEFT_DEMO_REVISION:-$(git -C "$workspace" rev-parse --short HEAD 2>/dev/null || printf 'working tree')}"
  printf 'ImpactWeft CLI: '
  impactweft --version
  printf 'Project: Pallets Flask (%s)\n' "$revision"
  printf 'Changed file: %s\n\n' "$changed_path"
  printf '$ impactweft <flask-checkout> --changed %s --output <report-dir>\n\n' "$changed_path"
  impactweft "$workspace" --changed "$changed_path" --output "$output"
else
  workspace="${RUNNER_TEMP:-/tmp}/impactweft-demo-workspace"
  rm -rf "$workspace"
  mkdir -p "$workspace/src/services" "$workspace/src/api" "$workspace/src/pages"
  touch "$workspace/src/__init__.py" "$workspace/src/services/__init__.py"
  touch "$workspace/src/api/__init__.py" "$workspace/src/pages/__init__.py"

  cat > "$workspace/src/store.py" <<'PY'
PRODUCTS = [{"id": "book", "name": "Field Notes"}]
PY
  cat > "$workspace/src/services/catalog.py" <<'PY'
from src.store import PRODUCTS

def all_products():
    return PRODUCTS
PY
  cat > "$workspace/src/api/products.py" <<'PY'
from src.services.catalog import all_products

def list_products():
    return all_products()
PY
  cat > "$workspace/src/pages/shop.py" <<'PY'
from src.api.products import list_products

def render_shop():
    return list_products()
PY
  printf '$ impactweft <sample-project> --changed src/store.py\n\n'
  impactweft "$workspace" --changed src/store.py --output "$output"
fi

printf '\n$ report summary\n'
sed -n '1,10p' "$output/impactweft-report.md"
printf '\n$ change impact and evidence paths\n'
awk '/^## Change impact/{show=1} /^## Limitations/{show=0} show {print}' "$output/impactweft-report.md"
