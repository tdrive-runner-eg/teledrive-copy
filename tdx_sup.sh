cd /workspaces/teledrive-copy
while true; do python3 tdx_driver.py >> tdx_run.log 2>&1; echo wrapper-driver-exited at $(date -u) >> tdx_sup.log; sleep 5; done
