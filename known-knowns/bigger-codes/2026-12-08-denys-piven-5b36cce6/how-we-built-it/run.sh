#!/bin/sh
# Overnight search over the whole table. sh run.sh start | stop | status
cd "$(dirname "$0")"
HERE=$(pwd)
ours() {  # every process of this search: processes whose working directory is this folder
  for p in $(pgrep -f "hunter.py|hunt/hunt |gen/rr.py|gen/mis2|gen/cwc|caffeinate -i python3 hunter"); do
    lsof -a -p "$p" -d cwd -Fn 2>/dev/null | grep -qx "n$HERE" && echo "$p"
  done
}
case "$1" in
  start)
    if [ -n "$(ours)" ]; then echo "already running"; exit 0; fi
    nohup caffeinate -i python3 hunter.py > run.out 2>&1 &
    sleep 1; echo "started";;
  stop)
    for i in 1 2 3; do P=$(ours); [ -z "$P" ] && break; kill $P 2>/dev/null; sleep 1; done
    P=$(ours); [ -n "$P" ] && kill -9 $P 2>/dev/null
    [ -z "$(ours)" ] && echo stopped || echo "still running";;
  status)
    [ -n "$(ours)" ] && echo "running ($(ours | wc -l | tr -d ' ') processes)" || echo "not running"
    [ -f FOUND.md ] && cat FOUND.md || echo "nothing yet";;
esac
