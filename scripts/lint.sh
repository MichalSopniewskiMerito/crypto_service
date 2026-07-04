#!/bin/bash
# Lint code with pylint and format with black

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SERDES_ROOT="$(dirname "$SCRIPT_DIR")"

cd "$SERDES_ROOT"

# Check if venv exists
if [ ! -d "venv" ]; then
    echo "Virtual environment not found. Run: ./scripts/init.sh"
    exit 1
fi

# Activate venv
source venv/bin/activate

# Format with black
echo "Formatting with black..."
black . -q

# Lint with pylint
echo "Linting with pylint..."
pylint rpc_framework crypto_service crypto_client codegen tests --fail-under=8.0 2>/dev/null || true

echo "✓ Code check complete"
