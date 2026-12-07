#!/usr/bin/env python3
"""Headless TeleDrive channel-copy driver for a GitHub Codespace.

Runs the same package the Colab notebook runs, but takes the Telegram session,
the API credentials and the copy checkpoint from local files instead of Drive.
"""
import json
import os
import pathlib
import shutil
import sys
import time

WS = pathlib.Path("/workspaces/teledrive-copy")
ROOT = pathlib.Path("/workspaces/tdx")
ROOT.mkdir(parents=True, exist_ok=True)
os.environ["TELEDRIVE_ROOT"] = str(ROOT)
sys.path.insert(0, str(WS / "python-package"))

from teledrive import bootstrap, config  # noqa: E402
from teledrive.channel_copy import COPY_STATE_FILENAME  # noqa: E402

config.SESSION_DIR.mkdir(parents=True, exist_ok=True)
shutil.copy(WS / "tdx_session.bin", config.TELEGRAM_SESSION)
config.CHECKPOINTS_DIR.mkdir(parents=True, exist_ok=True)
if not (config.CHECKPOINTS_DIR / COPY_STATE_FILENAME).exists():
    shutil.copy(WS / "tdx_state_run.json", config.CHECKPOINTS_DIR / COPY_STATE_FILENAME)

creds = json.loads((WS / "tdx_creds.json").read_text())
ctx = bootstrap.run()
auth = ctx.telegram_auth
status = auth.set_credentials(creds["api_id"], creds["api_hash"])
print("auth state:", status.state, flush=True)
if status.state != "AUTHORIZED":
    print("NOT AUTHORIZED - stopping", flush=True)
    sys.exit(1)

res = ctx.channel_copy.auto_resume()
print("resume:", res, flush=True)
try:
    print("start:", ctx.channel_copy.status_line(), flush=True)
except Exception as exc:
    print("start: status error:", type(exc).__name__, flush=True)

last = None
while True:
    time.sleep(120)
    try:
        report = ctx.channel_copy.supervise_once()
        line = report.get("status_line") or ctx.channel_copy.status_line()
    except Exception as exc:  # a watchdog must never kill the run
        line = "watchdog error: %r" % (exc,)
    if line != last:
        print("[copy]", time.strftime("%H:%M:%S"), line, flush=True)
        last = line
