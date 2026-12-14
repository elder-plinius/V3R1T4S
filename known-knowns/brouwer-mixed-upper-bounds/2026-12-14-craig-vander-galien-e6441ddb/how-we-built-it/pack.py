"""Convert one successful numerical search output into an integer certificate."""
from pathlib import Path
import json, lzma, sys
t, proof = next(iter(json.loads(Path(sys.argv[1]).read_bytes()).items()))
if t != 'N(4,10,4)' or proof['exclude'] != 12826:
    raise ValueError("Unexpected cell or exclusion size")
data = json.dumps(dict(cell=t, method='shell', proof=proof), separators=(',', ':')).encode()+b'\n'
with Path(sys.argv[2]).open('xb') as dest:
    dest.write(data)
