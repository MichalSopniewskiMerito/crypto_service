#!/bin/bash
# Run full workflow: test, lint, regenerate docs

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SERDES_ROOT="$(dirname "$SCRIPT_DIR")"

cd "$SERDES_ROOT"

echo "=== Running Tests ==="
bash scripts/test.sh

echo ""
echo "=== Linting & Formatting ==="
bash scripts/lint.sh

echo ""
echo "=== Regenerating Documentation ==="
source venv/bin/activate
cd codegen
python3 example_generate.py
cd "$SERDES_ROOT"

echo ""
echo "✓ All checks passed!"
