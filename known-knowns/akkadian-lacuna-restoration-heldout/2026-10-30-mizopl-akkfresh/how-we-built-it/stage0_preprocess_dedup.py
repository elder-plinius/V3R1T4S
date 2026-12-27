#!/usr/bin/env python3
"""
Stage 0: Deterministic Preprocessing & First-Occurrence `id_text` Deduplication
from the pinned upstream `SLAB-NLP/Akk` raw corpus (`data/akk_from_jsons.jsonl`).

Reads `AKK_REPO_DIR/data/akk_from_jsons.jsonl` (default: `$AKK_WORK_DIR/akk_repo/data/akk_from_jsons.jsonl`),
verifies its exact SHA-256 digest (`b970895b8be1ff6dfe8b569110b311d9d6f3b213e60d1a61e6b963da783623a3`,
23,211 raw rows), keeps the first occurrence of each `id_text` (`14,430` unique texts), runs upstream
`preprocessing.main_preprocess.preprocess_text_akkadian` (`remove_hyphens=False, freq_dist=None,
remove_missing=False, remove_subs=True, remove_supers=True`), and writes
`$AKK_WORK_DIR/dedup_14430_preprocessed.jsonl`.
Contains zero absolute paths; operates relative to `AKK_WORK_DIR` (or its own directory).
"""
import hashlib
import importlib.machinery
import json
import os
import sys
import time
import types
from collections import Counter

# Resolve WORK_DIR and REPO_DIR to absolute paths before importing upstream `preprocessing.main_preprocess`,
# because `akk_repo/preprocessing/scraping.py:18` calls `os.chdir(parent_dir)` at import time.
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
WORK_DIR = os.path.abspath(os.environ.get("AKK_WORK_DIR", SCRIPT_DIR))
REPO_DIR = os.path.abspath(os.environ.get("AKK_REPO_DIR", os.path.join(WORK_DIR, "akk_repo")))

EXPECTED_RAW_SHA256 = "b970895b8be1ff6dfe8b569110b311d9d6f3b213e60d1a61e6b963da783623a3"
EXPECTED_RAW_ROWS = 23211
EXPECTED_DEDUP_ROWS = 14430
EXPECTED_DEDUP_BYTES = 122919509
EXPECTED_DEDUP_SHA256 = "01f8d9c7b25d2ca0c606eec1b8c032f8bf0282d6ff2b8aaf71f83927397eca53"


def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        while True:
            b = f.read(1 << 20)
            if not b:
                break
            h.update(b)
    return h.hexdigest()


def main() -> None:
    t0 = time.time()

    # Upstream `preprocessing/main_preprocess.py` imports `nltk.FreqDist` at module load;
    # provide a lightweight Counter-backed shim so preprocessing requires no external NLTK data.
    nltk_mod = types.ModuleType("nltk")
    nltk_mod.__spec__ = importlib.machinery.ModuleSpec("nltk", None)
    nltk_mod.FreqDist = Counter
    sys.modules["nltk"] = nltk_mod

    sys.path.insert(0, REPO_DIR)
    from preprocessing.main_preprocess import preprocess_text_akkadian

    in_path = os.path.join(REPO_DIR, "data/akk_from_jsons.jsonl")
    raw_sha = sha256_file(in_path)
    assert raw_sha == EXPECTED_RAW_SHA256, f"Raw corpus SHA-256 mismatch: {raw_sha} != {EXPECTED_RAW_SHA256}"

    os.makedirs(WORK_DIR, exist_ok=True)
    out_path = os.path.join(WORK_DIR, "dedup_14430_preprocessed.jsonl")

    seen = set()
    n_total = 0
    n_dedup = 0
    with open(in_path, "r", encoding="utf-8") as fin, open(out_path, "w", encoding="utf-8") as fout:
        for line in fin:
            n_total += 1
            r = json.loads(line)
            if r["id_text"] in seen:
                continue
            seen.add(r["id_text"])
            n_dedup += 1
            triplets = preprocess_text_akkadian(
                r["raw_text"],
                remove_hyphens=False,
                freq_dist=None,
                remove_missing=False,
                remove_subs=True,
                remove_supers=True,
            )
            r["preprocessed_words"] = triplets
            r["bert_input"] = " ".join([w["preprocessed"] for w in triplets])
            fout.write(json.dumps(r, ensure_ascii=False) + "\n")

    assert n_total == EXPECTED_RAW_ROWS, f"Expected {EXPECTED_RAW_ROWS} raw rows, got {n_total}"
    assert n_dedup == EXPECTED_DEDUP_ROWS, f"Expected {EXPECTED_DEDUP_ROWS} unique id_text rows, got {n_dedup}"
    out_sha = sha256_file(out_path)
    out_bytes = os.path.getsize(out_path)
    assert out_bytes == EXPECTED_DEDUP_BYTES, (
        f"Intermediate dedup byte size mismatch: {out_bytes} != {EXPECTED_DEDUP_BYTES}"
    )
    assert out_sha == EXPECTED_DEDUP_SHA256, (
        f"Intermediate dedup SHA-256 mismatch: {out_sha} != {EXPECTED_DEDUP_SHA256}"
    )
    print(
        f"Done in {time.time() - t0:.2f}s: {n_total} raw -> {n_dedup} unique id_text "
        f"written to {out_path} ({out_bytes} bytes, sha256: {out_sha})"
    )


if __name__ == "__main__":
    main()
