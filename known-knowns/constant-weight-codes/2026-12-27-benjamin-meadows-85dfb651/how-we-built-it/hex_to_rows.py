"""Write a code file of the table (a first line $BASE=16, then one hexadecimal number per line) as one word per line,
n characters 0/1, the number's binary expansion padded on the left to n digits, in the same order.
usage: python3 hex_to_rows.py infile n outfile"""
import sys

src, n, out = sys.argv[1], int(sys.argv[2]), sys.argv[3]
lines = [l.strip() for l in open(src, encoding='ascii') if l.strip()]
if lines[0].replace(' ', '') != '$BASE=16':
    sys.exit('first line is not $BASE=16: %r' % lines[0])
rows = []
for x in lines[1:]:
    v = int(x, 16)
    if v >= 1 << n:
        sys.exit('number %s has more than %d binary digits' % (x, n))
    rows.append(format(v, '0%db' % n))
with open(out, 'w', newline='\n') as f:
    f.write(''.join(r + '\n' for r in rows))
print('%s: %d words of length %d' % (src.split('/')[-1], len(rows), n))
