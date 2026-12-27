#!/bin/sh
# Optional: download the posted record timetables cited in the-record-we-beat/snapshot.md (they are not bundled), check each
# against its pinned sha256, and re-score it with verify_timetable.py. Run from the package folder:
#   sh verify-it-yourself/fetch_records.sh [FOLDER]     (records and instances are kept in FOLDER, default ./records-download)
# POSIX shell, curl, sha256sum, Python 3 standard library. Expected last line: PASS (every record scores its posted value).
set -u
d=${1:-records-download}; mkdir -p "$d"; bad=0; n=0
UA='V3R1T4S-checker (+https://github.com/elder-plinius/V3R1T4S)'
while read inst isha file rsha posted; do
  n=$((n+1))
  [ -f "$d/$inst.xml" ] || curl -fsSL --max-time 60 -A "$UA" -o "$d/$inst.xml" "https://robinxval.ugent.be/validator/Repository/ITC2021/Instances/$inst.xml" || { echo "$inst: instance download failed"; bad=$((bad+1)); continue; }
  [ "$(sha256sum "$d/$inst.xml" | cut -d' ' -f1)" = "$isha" ] || { echo "$inst: instance sha256 mismatch"; bad=$((bad+1)); continue; }
  [ -f "$d/$file" ] || curl -fsSL --max-time 60 -A "$UA" -o "$d/$file" "https://robinxval.ugent.be/validator/Repository/ITC2021/Solutions/$file" || { echo "$inst: record download failed"; bad=$((bad+1)); continue; }
  [ "$(sha256sum "$d/$file" | cut -d' ' -f1)" = "$rsha" ] || { echo "$inst: record $file sha256 mismatch (the posted file has changed)"; bad=$((bad+1)); continue; }
  line=$(python3 -I verify-it-yourself/verify_timetable.py "$d/$inst.xml" "$d/$file" $((posted+1)) | grep '^structure:')
  pen=$(printf '%s' "$line" | sed -n 's/.*hard violations 0; penalty \([0-9]*\) .*/\1/p')
  echo "$inst record $file: $line"
  [ "$pen" = "$posted" ] && echo "$inst: record scores $pen = posted Best UB $posted" || { echo "$inst: record scores ${pen:-?}, posted $posted"; bad=$((bad+1)); }
  sleep 1
done <<EOF
ITC2021_Early_14 e508d01e63a43fec00f82261a3332fee703a22f939d57ebbe2e53b3c4250f9a9 Early_14_comp_best.xml 7244de2e97e74fe76b864e230d0be755506fc7cd8c813f78698e08a1e8916e5a 4
EOF
echo "checked $n, failed $bad"
if [ "$bad" -eq 0 ]; then printf '%s\n' PASS; else printf '%s\n' FAIL; exit 1; fi
