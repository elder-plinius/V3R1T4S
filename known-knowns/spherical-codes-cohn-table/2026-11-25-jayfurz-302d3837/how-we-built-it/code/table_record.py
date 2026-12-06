#!/usr/bin/env python3
"""table_record.py: print what the saved table files say about one row.
Reads data/fetch_record.txt (one line per request: UTC time, URL, HTTP status, bytes, sha256, file name),
data/plain.txt and data/index.html. Prints the fetch lines with the sha256 recomputed from the files, the line of
the row in plain.txt, the table row of the index page (HTML as saved), how many times the words
"needs more optimization" and the star entity "&ast;" occur in the index page, and how many times "<math" and the
words "Minimal polynomial" (the two ways the index shows a polynomial) occur inside the row.
Usage: table_record.py d N     (run from the claim folder)
"""
import sys, re, hashlib
d, N = int(sys.argv[1]), int(sys.argv[2])
print('fetch record (time, URL, HTTP status, bytes, sha256, file) and sha256 recomputed now:')
for line in open('data/fetch_record.txt'):
    p = line.split()
    if len(p) < 6:
        continue
    now = hashlib.sha256(open('data/' + p[5], 'rb').read()).hexdigest()
    print(' ', line.strip())
    print('    recomputed sha256 equal to the recorded one: %s' % (now == p[4]))
rows = [l.rstrip('\n') for l in open('data/plain.txt', encoding='utf-8') if l.startswith('%d,%d,' % (d, N))]
print('line(s) of data/plain.txt starting with "%d,%d,": %r' % (d, N, rows))
src = open('data/index.html', encoding='utf-8').read()
m = re.search(r'<tr id="%d-%d">.*?</tr>' % (d, N), src, flags=re.S)
print('row of data/index.html with id "%d-%d":' % (d, N))
print(' ', m.group(0) if m else None)
print('occurrences of "needs more optimization" in data/index.html: %d' % src.count('needs more optimization'))
print('occurrences of "&ast;" in data/index.html: %d; inside the row above: %d' % (src.count('&ast;'), m.group(0).count('&ast;') if m else -1))
print('occurrences of "<math" inside the row above: %d' % (m.group(0).count('<math') if m else -1))
print('occurrences of "Minimal polynomial" inside the row above: %d; in data/index.html: %d'
      % (m.group(0).count('Minimal polynomial') if m else -1, src.count('Minimal polynomial')))
