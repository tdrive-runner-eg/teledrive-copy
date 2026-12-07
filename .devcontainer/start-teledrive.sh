set -euo pipefail
cd "$(dirname "$0")/.."
if pgrep -f "tdx_sup.sh|tdx_driver.py" > /dev/null 2>&1; then echo teledrive-already-running; exit 0; fi
python3 -c "import teledrive" > /dev/null 2>&1 || pip install -q ./python-package > /tmp/teledrive-install.log 2>&1 || true
nohup bash tdx_sup.sh >> /tmp/teledrive.log 2>&1 &
echo started-teledrive
