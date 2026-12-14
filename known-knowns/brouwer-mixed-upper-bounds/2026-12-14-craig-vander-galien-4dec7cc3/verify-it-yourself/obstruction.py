"""Check this one cell without trusting any external index."""
import hashlib, json, lzma, sys
from pathlib import Path
import independent as engine

cell, upper, method = 'N(6,8,3)', 17453, 'shell'
def check(obj):
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    assert obj["cell"] == cell and obj["method"] == method
    proof = obj["proof"]
    assert proof["exclude"] == upper + 1
    assert engine.verify_shell_cert(obj)[0] == proof["margin"]
    assert proof["margin"] > 0

if __name__ == "__main__":
    raw = Path(sys.argv[1]).read_bytes()
    obj = json.loads(lzma.decompress(raw) if False else raw)
    check(obj)
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == "4dec7cc31d0eb63d930d3604bd878ca8ad354b89d1d9f69d17d2c9ec81eebc06"
    print("obstruction", cell, "<=", upper, "rows", len(obj["proof"]["terms"]), "margin", obj["proof"]["margin"])
