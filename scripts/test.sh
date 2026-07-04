#!/bin/bash
# Run unit tests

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

# Run tests
echo "Running tests..."
python3 -m pytest tests/ -v "$@"
