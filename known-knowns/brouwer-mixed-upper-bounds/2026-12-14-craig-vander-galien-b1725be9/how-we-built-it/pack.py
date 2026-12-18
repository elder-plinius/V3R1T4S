"""Convert one successful numerical search output into an integer certificate."""
from pathlib import Path
import json, lzma, sys
t, proof = next(iter(json.loads(Path(sys.argv[1]).read_bytes()).items()))
if t != 'N(3,11,4)' or proof['exclude'] != 18039:
    raise ValueError("Unexpected cell or exclusion size")
data = json.dumps(dict(cell=t, method='triple', proof=proof), separators=(',', ':')).encode()+b'\n'
data = lzma.compress(data, preset=3)
with Path(sys.argv[2]).open('xb') as dest:
    dest.write(data)
