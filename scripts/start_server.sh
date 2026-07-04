#!/bin/bash
# Start crypto RPC server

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

# Kill any existing server on port 5000
echo "Checking for existing server on port 5000..."
lsof -i :5000 2>/dev/null | grep LISTEN | awk '{print $2}' | xargs kill -9 2>/dev/null || true
sleep 1

# Start server
echo "Starting Crypto RPC server on localhost:5000..."
cd crypto_service
python3 server.py
