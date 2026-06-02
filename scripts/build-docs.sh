#!/usr/bin/env bash
# 文档构建：生成配图、校验、同步（修改 docs 后由 Agent 自动执行，无需人工）
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
cd "$ROOT"

echo "==> generate diagrams"
python3 scripts/generate-diagrams.py

echo "==> validate SVG"
failed=0
for f in docs/diagrams/export/*.svg; do
  if ! xmllint --noout "$f" 2>/dev/null; then
    echo "FAIL: $f"
    failed=1
  fi
done
if [ "$failed" -ne 0 ]; then
  echo "SVG validation failed"
  exit 1
fi
echo "    $(ls docs/diagrams/export/*.svg | wc -l) SVGs OK"

echo "==> render PRD (prd.md → prd/index.html)"
DOCS_VENV="$ROOT/.venv-docs"
if [ ! -d "$DOCS_VENV" ]; then
  python3 -m venv "$DOCS_VENV"
fi
"$DOCS_VENV/bin/pip" install -q -r scripts/requirements-docs.txt
"$DOCS_VENV/bin/python" scripts/render-prd.py

echo "==> docs build done"
