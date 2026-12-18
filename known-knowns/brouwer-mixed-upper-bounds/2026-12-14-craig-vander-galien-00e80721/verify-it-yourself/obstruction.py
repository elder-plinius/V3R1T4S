"""Check this one cell without trusting any external index."""
import hashlib, json, lzma, sys
from pathlib import Path
import independent as engine

cell, upper, method = 'N(3,11,6)', 1413, 'triple'
def check(obj):
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    assert obj["cell"] == cell and obj["method"] == method
    proof = obj["proof"]
    assert proof["exclude"] == upper + 1
    assert engine.verify_triple_or_centers_cert(obj)[0] == proof["margin"]
    assert proof["margin"] > 0

if __name__ == "__main__":
    raw = Path(sys.argv[1]).read_bytes()
    obj = json.loads(lzma.decompress(raw) if True else raw)
    check(obj)
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == "00e807211202d7ef49fd53a0f484abd97b21aedc25740f0a40cbecfba58dd075"
    print("obstruction", cell, "<=", upper, "rows", len(obj["proof"]["terms"]), "margin", obj["proof"]["margin"])
