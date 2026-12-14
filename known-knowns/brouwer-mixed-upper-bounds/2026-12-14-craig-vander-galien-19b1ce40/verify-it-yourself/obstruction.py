"""Check this one cell without trusting any external index."""
import hashlib, json, lzma, sys
from pathlib import Path
import independent as engine

cell, upper, method = 'N(4,10,5)', 2800, 'triple'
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
    assert digest == "19b1ce40ef00fb2a3ce3f47ee8a349afcf24ead44b67683a84eb0addf0056970"
    print("obstruction", cell, "<=", upper, "rows", len(obj["proof"]["terms"]), "margin", obj["proof"]["margin"])
