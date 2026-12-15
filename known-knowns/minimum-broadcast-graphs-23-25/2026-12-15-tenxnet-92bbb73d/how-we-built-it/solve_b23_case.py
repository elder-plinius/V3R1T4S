#!/usr/bin/env python3
"""Run a bounded B(23) case and preserve the exact inputs and outcomes."""
import argparse
import hashlib
import json
import subprocess
import tempfile
import time
from pathlib import Path

from check_bcast import can_broadcast
from tree_sat import build


HERE = Path(__file__).resolve().parent


def checker_verified(exit_code, lines):
    markers = {line.strip() for line in lines}
    if "s VERIFIED" not in markers:
        return False
    # This drat-trim version reports a contradiction caught during input
    # parsing through these markers but leaves its status variable unset.
    return exit_code == 0 or (exit_code == 1 and "c trivial UNSAT" in markers)


def degree_condition(value):
    try:
        vertex, spec = value.split(":")
        at_least = spec.endswith("+")
        pair = (int(vertex), int(spec.rstrip("+")), at_least)
        if 0 <= pair[0] < 23 and 2 <= pair[1] <= 22:
            return pair
    except ValueError:
        pass
    raise argparse.ArgumentTypeError("use V:D or V:D+ with a valid vertex and degree")


def run():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("tree", type=int)
    parser.add_argument("--edges", type=int, choices=(33, 34), default=33)
    parser.add_argument("--second-degree", type=int, choices=range(2, 23))
    parser.add_argument("--degree", type=degree_condition, action="append", default=[])
    parser.add_argument("--solve-seconds", type=int, default=120)
    parser.add_argument("--check-seconds", type=int, default=120)
    parser.add_argument("--discard-incomplete-proof", action="store_true",
                        help="discard this run's partial proof after a solver timeout")
    parser.add_argument("--cadical", type=Path, required=True)
    parser.add_argument("--drat-trim", type=Path, required=True)
    parser.add_argument("--base", action="store_true", help="omit optional busy and degree clauses")
    parser.add_argument("--distinct", action="store_true", help="use a matching in each round")
    parser.add_argument("--degree2-schedule", action="store_true")
    parser.add_argument("--degree-structure", action="store_true")
    parser.add_argument("--root-neighborhood", action="store_true")
    parser.add_argument("--symmetry", action="store_true")
    parser.add_argument("--low-round4", action="store_true")
    parser.add_argument("--tight-edges", action="store_true")
    parser.add_argument("--more-cuts", action="store_true")
    parser.add_argument("--canonical-root", action="store_true")
    parser.add_argument("--root-max", type=int, choices=range(4, 9))
    parser.add_argument("--no-low-to-three", action="store_true")
    parser.add_argument("--origins", type=int, nargs="*", choices=range(1, 23))
    args = parser.parse_args()
    if min(args.solve_seconds, args.check_seconds) <= 0:
        parser.error("time limits must be positive")
    if args.base and (args.degree2_schedule or args.degree_structure):
        parser.error("additional degree constraints require the degree clauses")
    if args.root_neighborhood and not args.degree_structure:
        parser.error("--root-neighborhood requires --degree-structure")
    if args.low_round4 and not (args.degree2_schedule and args.degree_structure and args.distinct):
        parser.error("--low-round4 requires --degree2-schedule, --degree-structure and --distinct")
    if args.more_cuts and not args.degree_structure:
        parser.error("--more-cuts requires --degree-structure")
    if args.canonical_root and (not args.degree_structure or args.tight_edges):
        parser.error("--canonical-root requires degree structure and the normal edge bound")
    if args.root_max is not None and not args.canonical_root:
        parser.error("--root-max requires --canonical-root")
    if args.no_low_to_three and (not args.degree_structure or args.edges != 33 or args.tight_edges):
        parser.error("--no-low-to-three requires degree structure and the normal 33-edge bound")
    reps = json.loads((HERE / "tree_reps_23.json").read_text())
    if args.tree not in reps:
        parser.error("use a representative ID from tree_reps_23.json")
    trees = json.loads((HERE / "trees_23.json").read_text())
    cadical = args.cadical.resolve(strict=True)
    checker = args.drat_trim.resolve(strict=True)
    runs = HERE / "runs"
    runs.mkdir(exist_ok=True)
    work = Path(tempfile.mkdtemp(prefix=f"e{args.edges}-t{args.tree}-", dir=runs))
    print(work, flush=True)

    cube = list(args.degree)
    if args.second_degree is not None:
        cube.append((2, args.second_degree, False))
    cnf, pool = build(23, args.edges, trees[args.tree], busy=not args.base,
                      lemmas=not args.base, cube=cube, distinct=args.distinct,
                      degree2_schedule=args.degree2_schedule, degree_structure=args.degree_structure,
                      root_neighborhood=args.root_neighborhood, origins=args.origins,
                      symmetry=args.symmetry, low_round4=args.low_round4,
                      tight_edges=args.tight_edges, more_cuts=args.more_cuts,
                      canonical_root=args.canonical_root, root_max=args.root_max,
                      no_low_to_three=args.no_low_to_three)
    formula = work / "instance.cnf"
    proof = work / "proof.drat"
    solver_log = work / "solver.log"
    check_log = work / "checker.log"
    cnf.to_file(str(formula))
    with formula.open("rb") as f:
        digest = hashlib.file_digest(f, "sha256").hexdigest()
    result = {
        "tree": args.tree, "edges_at_most": args.edges, "cube": cube,
        "busy_and_lemmas": not args.base, "distinct": args.distinct,
        "degree2_schedule": args.degree2_schedule, "degree_structure": args.degree_structure,
        "root_neighborhood": args.root_neighborhood, "origins": args.origins,
        "symmetry": args.symmetry, "low_round4": args.low_round4,
        "tight_edges": args.tight_edges, "more_cuts": args.more_cuts,
        "canonical_root": args.canonical_root, "root_max": args.root_max,
        "no_low_to_three": args.no_low_to_three,
        "sha256_cnf": digest,
        "variables": cnf.nv, "clauses": len(cnf.clauses),
    }

    def timed(command, log, seconds):
        start = time.monotonic()
        with log.open("w") as output:
            try:
                code = subprocess.run(command, stdout=output, stderr=subprocess.STDOUT,
                                      timeout=seconds, check=False).returncode
            except subprocess.TimeoutExpired:
                code = None
        return code, round(time.monotonic() - start, 3)

    status, elapsed = timed([cadical, "-q", formula, proof], solver_log, args.solve_seconds)
    result.update(solver_exit=status, solver_seconds=elapsed)
    if status == 20:
        code, elapsed = timed([checker, formula, proof, "-t", str(args.check_seconds)],
                              check_log, args.check_seconds + 2)
        with check_log.open() as lines:
            verified = checker_verified(code, lines)
        result.update(checker_exit=code, checker_seconds=elapsed,
                      status="UNSAT_VERIFIED" if verified else "UNSAT_UNVERIFIED")
    elif status == 10:
        with solver_log.open() as lines:
            positive = {int(lit) for line in lines if line.startswith("v ")
                        for lit in line.split()[1:] if int(lit) > 0}
        edges = [(a, b) for a in range(23) for b in range(a + 1, 23)
                 if pool.id(("x", a, b)) in positive]
        adjacent = [[] for _ in range(23)]
        for a, b in edges:
            adjacent[a].append(b)
            adjacent[b].append(a)
        valid = len(edges) <= args.edges and all(
            can_broadcast(adjacent, 23, s, 5) for s in range(23)
        )
        if valid:
            (work / "witness.json").write_text(json.dumps({"n": 23, "edges": edges}) + "\n")
        status_label = "SAT_UNVERIFIED" if args.origins is None else "RELAXATION_SAT"
        result.update(status="SAT_VERIFIED" if valid else status_label, edge_count=len(edges))
    else:
        result["status"] = "TIMEOUT" if status is None else "SOLVER_ERROR"
    result["proof_bytes"] = proof.stat().st_size if proof.exists() else 0
    if args.discard_incomplete_proof and result["status"] == "TIMEOUT" and proof.exists():
        proof.unlink()
        result["discarded_incomplete_proof"] = True
    report = json.dumps(result, indent=2) + "\n"
    pending = work / "result.json.tmp"
    pending.write_text(report)
    pending.replace(work / "result.json")
    print(report, end="")


if __name__ == "__main__":
    run()
