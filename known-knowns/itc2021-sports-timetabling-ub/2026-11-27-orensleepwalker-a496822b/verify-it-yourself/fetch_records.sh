#!/bin/sh
# Optional: download the posted record timetables cited in the-record-we-beat/snapshot.md (they are not bundled), check each
# against its pinned sha256, and re-score it with verify.py. Run from the package folder:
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
  line=$(python3 -I verify-it-yourself/verify.py "$d/$inst.xml" "$d/$file" $((posted+1)) | grep '^structure:')
  pen=$(printf '%s' "$line" | sed -n 's/.*hard violations 0; penalty \([0-9]*\) .*/\1/p')
  echo "$inst record $file: $line"
  [ "$pen" = "$posted" ] && echo "$inst: record scores $pen = posted Best UB $posted" || { echo "$inst: record scores ${pen:-?}, posted $posted"; bad=$((bad+1)); }
  sleep 1
done <<EOF
ITC2021_Early_9 25abba70b44e15380a0f0ff56d8f27600c8356918865ccedb3f16ac2469f9ddc Early9_0_56_FBHS.xml 88ff67777659c8f80f936bce094168b37b9ab147a6a1b41d664cddf2dd55e6bc 56
ITC2021_Early_12 211c8eb112d02ca96ed400073d8f029b85dcc23c6e6108c80bc274de968f2c2a Early12_0_315_FBHS.xml 6efdb5843d41f546b754898269d0803646201048c6f25a52da0c98f136eb5ac2 315
ITC2021_Middle_5 022c1be787708c68d2bfe6524c5ccd866b691b9c47199ae7fc5d428109327c8a Middle5_0_279_FBHS.xml 4e37096dda59fd1e376bdac8e919357d7ac33c92eef83b05188acfcdeb70b673 279
ITC2021_Middle_12 00661e0fac3d475534e13adcb431b99df2be320c7a66804bd6a40c9fae6833fd Middle12_358.xml 756806acd7ab273b2f909d0194cf3efd281c79b4c5280bfdeabbb402321a3166 358
ITC2021_Middle_15 1035639407b2dba227e20b5c2459ca4a2146b767a609b14492f22c12e9403091 Middle_15_462.xml a09af4088a3757638c9f06b7b122f7aee1b65770cfacbf84f345c79c72a70331 462
ITC2021_Late_11 d69c47b101fa97c9ac34fc4868a8c8fae2e777aee8b407935a83fc496f2561ad ITC2021_Late_11_196.xml ecfea6fa2b9bd152c08c806b28423044d90b58021ee30a34ab6cae3b22e87fba 196
EOF
echo "checked $n, failed $bad"
if [ "$bad" -eq 0 ]; then printf '%s\n' PASS; else printf '%s\n' FAIL; exit 1; fi
