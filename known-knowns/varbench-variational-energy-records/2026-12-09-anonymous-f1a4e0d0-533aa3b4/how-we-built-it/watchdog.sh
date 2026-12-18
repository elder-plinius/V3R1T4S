#!/bin/bash
# Every 60 s: log workspace size, free disk, RSS of the ladder python (found as the child of the recorded cap1 PID,
# checked by command line). Stops that one python PID if the workspace passes 14.5e9 bytes or free disk < 20e9 bytes.
cd "$(dirname "$0")/.."
W=${V3R1T4S_WORKDIR}
while true; do
  T=$(cat pids/main_time.pid 2>/dev/null); [[ "$T" =~ ^[1-9][0-9]*$ ]] || exit 0
  CAP=$(pgrep -P "$T" | head -1); [[ "$CAP" =~ ^[1-9][0-9]*$ ]] || exit 0
  P=$(pgrep -P "$CAP" | head -1); [[ "$P" =~ ^[1-9][0-9]*$ ]] || exit 0
  ps -p "$P" -o command= | grep -q 'code/ladder.py .*scratch_main' || exit 0
  printf '%s\n' "$P" > pids/main_python.pid
  KB=$(du -sk $W | cut -f1); FREE=$(df -k $W | tail -1 | awk '{print $4}')
  echo "$(date -u +%H:%M:%S) workspace_kb=$KB scratch=$(du -sh scratch_main | cut -f1) free_kb=$FREE rss_kb=$(ps -p $P -o rss=)" >> output/watchdog.log
  if [ "$KB" -gt 14160156 ] || [ "$FREE" -lt 19531250 ]; then echo "$(date -u) limit reached, stopping $P" >> output/watchdog.log; kill -TERM "$P"; exit 0; fi
  sleep 60
done
