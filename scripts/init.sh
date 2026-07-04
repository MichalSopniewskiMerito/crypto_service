#!/bin/bash
# Initialize workspace: create venv, install dependencies

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SERDES_ROOT="$(dirname "$SCRIPT_DIR")"

echo "Initializing workspace..."

cd "$SERDES_ROOT"

# Create venv if not exists
if [ ! -d "venv" ]; then
    echo "Creating virtual environment..."
    python3 -m venv venv
fi

# Activate venv
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -q -r requirements.txt

# Generate code from interface.json (MANDATORY)
echo "Generating code from interface.json..."
cd codegen
python3 example_generate.py
cd ..

echo "✓ Workspace initialized"
echo "Generated files created (required at runtime)"
echo "Activate with: source venv/bin/activate"
