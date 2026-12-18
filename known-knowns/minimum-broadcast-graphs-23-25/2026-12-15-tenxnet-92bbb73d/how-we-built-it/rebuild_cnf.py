"""Rebuild the CNF of the successful run and print its sha256 (expected in logs/result.json)."""
import hashlib
import json
from pathlib import Path
import sys

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
from tree_sat import build

run = json.loads((here / "logs" / "result.json").read_text())
trees = json.loads((here / "trees_23.json").read_text())
flags = ("distinct", "degree2_schedule", "degree_structure", "root_neighborhood", "origins", "symmetry",
         "low_round4", "tight_edges", "more_cuts", "canonical_root", "root_max", "no_low_to_three")
cnf, _ = build(23, run["edges_at_most"], trees[run["tree"]], busy=run["busy_and_lemmas"],
               lemmas=run["busy_and_lemmas"], cube=run["cube"], **{key: run[key] for key in flags})
out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("instance.cnf")
cnf.to_file(str(out))
digest = hashlib.sha256(out.read_bytes()).hexdigest()
print("sha256", digest, "expected", run["sha256_cnf"], "MATCH" if digest == run["sha256_cnf"] else "MISMATCH")
