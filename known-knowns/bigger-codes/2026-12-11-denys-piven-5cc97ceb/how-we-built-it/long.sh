#!/bin/sh
# Quiet search over the long cells. sh long.sh start | stop | status
cd "$(dirname "$0")"
case "$1" in
  start)
    if [ -f long/pid ] && kill -0 "$(cat long/pid)" 2>/dev/null; then echo "already running"; exit 0; fi
    mkdir -p long
    nohup caffeinate -i taskpolicy -b python3 long_hunt.py > long/run.out 2>&1 &
    echo $! > long/pid; sleep 1; echo "started";;
  stop)
    [ -f long/pid ] && pkill -P "$(cat long/pid)" 2>/dev/null; [ -f long/pid ] && kill "$(cat long/pid)" 2>/dev/null
    pkill -f "long_hunt.py" 2>/dev/null; pkill -f "hunt/hunt3 " 2>/dev/null; rm -f long/pid; echo stopped;;
  status)
    pgrep -f "long_hunt.py" >/dev/null && echo running || echo "not running"; tail -5 long/records.log 2>/dev/null;;
esac
