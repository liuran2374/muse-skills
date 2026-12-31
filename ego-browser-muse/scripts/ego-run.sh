#!/bin/bash
# Run an ego-browser JS script on the user's Windows PC via SSH + a one-shot
# non-elevated scheduled task (ego rejects elevated/SSH sessions).
# Usage: ego-run.sh <script.mjs> [timeout_seconds]
set -u
SCRIPT="${1:?usage: ego-run.sh <script.mjs> [timeout]}"
TIMEOUT="${2:-120}"
PC_SSH="$HOME/workspace/ssh-setup/pc-ssh.sh"
ssh_retry() { for i in 1 2 3 4 5; do "$PC_SSH" "$1" && return 0; sleep 4; done; return 1; }
ssh_retry_stdin() { local data; data=$(cat); for i in 1 2 3 4 5; do printf '%s' "$data" | "$PC_SSH" "$1" && return 0; sleep 4; done; return 1; }
NAME="muse-ego-$(date +%s)"
WIN_DIR='C:\Users\liuran\ego-muse'
# ensure dir + upload script and bat
ssh_retry "if not exist $WIN_DIR mkdir $WIN_DIR" >/dev/null 2>&1
ssh_retry_stdin "powershell -NoProfile -Command \"\$input | Out-File -Encoding utf8 $WIN_DIR\\$NAME.mjs\"" < "$SCRIPT" >/dev/null || { echo "upload failed" >&2; exit 1; }
printf '@echo off\r\n"C:\\Users\\liuran\\AppData\\Local\\Citro Labs\\ego lite\\Application\\Current\\ego-browser.exe" nodejs < %s\\%s.mjs > %s\\%s.log 2>&1\r\necho EXIT %%ERRORLEVEL%% >> %s\\%s.log\r\n' "$WIN_DIR" "$NAME" "$WIN_DIR" "$NAME" "$WIN_DIR" "$NAME" | \
  ssh_retry_stdin "powershell -NoProfile -Command \"\$input | Out-File -Encoding ascii $WIN_DIR\\$NAME.bat\"" >/dev/null || { echo "bat upload failed" >&2; exit 1; }
ssh_retry "schtasks /create /tn $NAME /tr \"$WIN_DIR\\$NAME.bat\" /sc once /st 23:59 /rl limited /f >nul & schtasks /run /tn $NAME >nul" >/dev/null || { echo "task start failed" >&2; exit 1; }
# poll log for EXIT marker
DEADLINE=$(( $(date +%s) + TIMEOUT ))
while [ "$(date +%s)" -lt "$DEADLINE" ]; do
  sleep 5
  OUT=$("$PC_SSH" "type $WIN_DIR\\$NAME.log" 2>/dev/null) || continue
  case "$OUT" in *"EXIT "*) echo "$OUT"; "$PC_SSH" "schtasks /delete /tn $NAME /f >nul & del $WIN_DIR\\$NAME.mjs $WIN_DIR\\$NAME.bat $WIN_DIR\\$NAME.log" >/dev/null 2>&1; exit 0;; esac
done
echo "timeout after ${TIMEOUT}s; log so far:" >&2
"$PC_SSH" "type $WIN_DIR\\$NAME.log" 2>/dev/null
"$PC_SSH" "schtasks /delete /tn $NAME /f >nul" >/dev/null 2>&1
exit 2
