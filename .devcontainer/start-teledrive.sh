#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/.."
if pgrep -f "tdx_sup.sh|tdx_driver.py" > /dev/null 2>&1; then echo "teledrive already running, nothing to do"; exit 0; fi
if ! python -c "import teledrive" > /dev/null 2>&1; then pip install -q ./python-package > /tmp/teledrive-install.log 2>&1 || true; fi
nohup bash tdx_sup.sh >> /tmp/teledrive.log 2>&1 &
echo "started, log at /tmp/teledrive.log"
