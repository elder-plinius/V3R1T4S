#!/usr/bin/env python3
"""Convert an instance file of Zenodo record 24671970 (T. Atashbar) into the .prefs layout used here.

  convert_zenodo.py CERT_FILE OUT_PREFS [OUT_WORD]

The Zenodo files number agents from 0 and hold lines "  m0: 0 10 8 ..." under "men's lists (best first):" and
"  w0: ..." under "women's lists (best first):", and a line "swap word: a-b c-d ..." (or "event word: ...").
Output: comment lines, then the men's lists, then the women's lists, numbers from 1, most preferred first.
With OUT_WORD, the word is written as one line in the notation "(a,b) (c,d) ..." (men numbered from 0).
Only the Python standard library; the file is read as data and nothing in it is executed.
"""
import re
import sys

src, out = sys.argv[1], sys.argv[2]
men, women, word, head = {}, {}, None, ""
for line in open(src, encoding="utf-8"):
    m = re.match(r"\s*([mw])(\d+):\s*([\d ]+)$", line)
    if m:
        (men if m.group(1) == "m" else women)[int(m.group(2))] = [int(x) for x in m.group(3).split()]
    m = re.match(r"(?:event|swap) word:\s*(.*)", line)
    if m:
        word = [[int(x) for x in e.split("-")] for e in m.group(1).split()]
    if line.startswith("n = "):
        head = line.strip()
n = len(men)
assert n == len(women) and sorted(men) == list(range(n)) and sorted(women) == list(range(n))
for d in (men, women):
    for i in range(n):
        assert sorted(d[i]) == list(range(n)), "not a permutation"
with open(out, "w", encoding="utf-8", newline="\n") as f:
    f.write("# Converted from an instance file of Zenodo record 24671970 (T. Atashbar, 2026, CC BY 4.0): %s\n" % head)
    f.write("# Lines 1..%d: men's lists; next %d lines: women's lists; numbers from 1, most preferred first.\n" % (n, n))
    for i in range(n):
        f.write(" ".join(str(x + 1) for x in men[i]) + "\n")
    for i in range(n):
        f.write(" ".join(str(x + 1) for x in women[i]) + "\n")
if len(sys.argv) > 3:
    with open(sys.argv[3], "w", encoding="utf-8", newline="\n") as f:
        f.write(" ".join("(" + ",".join(str(x) for x in e) + ")" for e in word) + "\n")
print("%s: order %d, %d events in the word -> %s" % (src.replace("\\", "/").split("/")[-1], n, len(word or []), out.replace("\\", "/").split("/")[-1]))
