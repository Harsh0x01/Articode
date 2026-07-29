#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"

echo "=== Articode Setup ==="

echo "[1/3] Setting up Python sidecar..."
VENV="${HOME}/.articode/venv"
python3 -m venv "${VENV}"
"${VENV}/bin/pip" install -r "${ROOT}/articode-server/requirements.txt"
echo "  Python deps installed."

echo "[2/3] Setting up VS Code extension..."
cd "${ROOT}/articode-extension"
npm install
npm run compile
echo "  Extension built."

echo "[3/3] Ready!"
echo ""
echo "To start developing:"
echo "  1. Start sidecar: cd articode-server && ${VENV}/bin/python -m uvicorn src.main:app --reload --port 9124"
echo "  2. Press F5 in VS Code to launch extension dev host"
