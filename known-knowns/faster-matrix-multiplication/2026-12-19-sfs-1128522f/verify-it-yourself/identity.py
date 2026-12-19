"""Bind the preceding arithmetic checks to the one selected file."""
from pathlib import Path
from hashlib import sha256
import sys

EXPECTED = '1128522fada7b83b394f511a6121a696499b2773a6082893ab9e9a5059241ea8'

if __name__ == '__main__':
    if len(sys.argv) != 2 or sha256(Path(sys.argv[1]).read_bytes()).hexdigest() != EXPECTED:
        sys.exit('The file is not byte-identical to the selected circuit.')
    print('Selected object matches', EXPECTED)
