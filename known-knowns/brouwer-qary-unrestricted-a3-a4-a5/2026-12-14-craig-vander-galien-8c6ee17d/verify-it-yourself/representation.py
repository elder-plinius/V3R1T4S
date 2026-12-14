"""Check this one cell without trusting any external index."""
import hashlib, json, lzma, sys
from pathlib import Path
import ternary as engine

cell, upper, method = 'A3(13,6)', 1416, 'centers'
def check(obj):
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    assert obj["cell"] == cell and obj["method"] == method
    proof = obj["proof"]
    assert proof["exclude"] == upper + 1
    assert engine.check(cell, proof) == upper
    assert proof["margin"] > 0

if __name__ == "__main__":
    raw = Path(sys.argv[1]).read_bytes()
    obj = json.loads(lzma.decompress(raw) if False else raw)
    check(obj)
    digest = hashlib.sha256(raw).hexdigest()
    assert digest == "8c6ee17d81e64bbb63304062fee25fe2a04c95b2a7e64749741d83a7d4791292"
    print("representation", cell, "<=", upper, "rows", len(obj["proof"]["terms"]), "margin", obj["proof"]["margin"])
