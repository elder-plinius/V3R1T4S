#!/bin/sh
# Quiet bandit search over all open cells. sh smart.sh start | stop | status
cd "$(dirname "$0")"
case "$1" in
  start)
    if [ -f smart/pid ] && kill -0 "$(cat smart/pid)" 2>/dev/null; then echo "already running"; exit 0; fi
    mkdir -p smart
    nohup caffeinate -i taskpolicy -b python3 smart_hunt.py > smart/run.out 2>&1 &
    echo $! > smart/pid; sleep 1; echo "started";;
  stop)
    [ -f smart/pid ] && pkill -P "$(cat smart/pid)" 2>/dev/null; [ -f smart/pid ] && kill "$(cat smart/pid)" 2>/dev/null
    pkill -f "smart_hunt.py" 2>/dev/null; pkill -f "hunt/hunt3 " 2>/dev/null; rm -f smart/pid; echo stopped;;
  status)
    pgrep -f "smart_hunt.py" >/dev/null && echo running || echo "not running"; tail -5 smart/records.log 2>/dev/null;;
esac
