#!/usr/bin/env bash
set -euo pipefail

workspace="${RUNNER_TEMP:-/tmp}/impactweft-demo-workspace"
output="${RUNNER_TEMP:-/tmp}/impactweft-demo-report"
rm -rf "$workspace" "$output"
mkdir -p "$workspace/src/services" "$workspace/src/api" "$workspace/src/pages"
touch "$workspace/src/__init__.py" "$workspace/src/services/__init__.py"
touch "$workspace/src/api/__init__.py" "$workspace/src/pages/__init__.py"

cat > "$workspace/src/store.py" <<'PY'
PRODUCTS = [
    {"id": "book", "name": "Field Notes"},
    {"id": "lamp", "name": "Desk Lamp"},
]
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

cd "$workspace"
printf '\n$ impactweft . --changed src/store.py --output <report-dir>\n\n'
impactweft . --changed src/store.py --output "$output"
printf '\n$ sed -n "1,45p" <report-dir>/impactweft-report.md\n\n'
sed -n '1,45p' "$output/impactweft-report.md"
