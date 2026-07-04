#!/bin/bash
# Generate client stubs, server handlers, API docs, and serializers from interface.json

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"

cd "$PROJECT_ROOT"

# Activate venv if it exists
if [ -d venv ]; then
    source venv/bin/activate
fi

echo "🔧 Generating code from interface.json..."
cd codegen && python3 example_generate.py

echo ""
echo "✓ Generation complete!"
echo "Generated files:"
echo "  - generated_client.py (RPC client stubs)"
echo "  - handler_stubs.py (RPC handler stubs)"
echo "  - API_DOCS.md (API documentation)"
echo "  - generated_serializers.py (binary serializers)"
