#!/bin/bash
cd /workspaces/teledrive-copy
while :; do python tdx_driver.py >> tdx_sup.log 2>&1; echo "restart $(date -u)" >> tdx_sup.log; sleep 5; done
