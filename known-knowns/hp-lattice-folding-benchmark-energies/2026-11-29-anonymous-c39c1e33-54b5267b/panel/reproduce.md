<!-- packager's note: absolute workspace paths and temporary-folder paths in this verdict were replaced mechanically by run-folder/, workspace/ and tmp/ (kit/SUBMIT.md: panel files never contain absolute paths); nothing else was changed. The verdict as written is in the run folder. -->

# VERDICT — panel skeptic, S1-10 2D-triangular −96 (exhibit_s1_10_v5.txt)

Instruction followed (verbatim): *"Before reading the author's code, write your own checker from the definition (quote it). Verify every property and the claimed value from the saved files; re-derive every proof step. For an exhaustive search, a sample is a spot check and cannot pass. Fail on any mismatch, missing object or non-determinism."*

Definition quoted from INSTRUCTION.md, from which my checker was written **before** I opened any author code:
> a conformation is a self-avoiding walk on the 2D triangular lattice, which is Z^2 with the 6 neighbours (x±1,y), (x,y±1), (x+1,y+1), (x-1,y-1) per site. Energy = -(number of H-H residue pairs with |i-j|>1 that sit on neighbouring lattice sites).

Scratch (checker, expander, raw outputs): `mktemp -d` → `tmp/tmp.jl2D1SpLYd/` (checker source reproduced in the appendix below, since the scratch dir is ephemeral). No network used.

## 1. Object integrity

| item | value |
|---|---|
| file | `object/exhibit_s1_10_v5.txt`, 102 lines, 1400 bytes, pure ASCII, LF, trailing newline |
| sha256 (recomputed) | `54b5267b9c2454cfb2ff67edb9fa5de9dcbe5d7debdaae3a65b00e6f44df469f` |
| sha256 (claimed) | `54b5267b9c2454cfb2ff67edb9fa5de9dcbe5d7debdaae3a65b00e6f44df469f` — **match** |
| structure | line 1 `seq <100-mer>`; lines 2–101 `i x y z` for i = 0..99 in increasing order (100 lines, 4 fields each, no duplicate indices); line 102 `energy -96` |

Note (format, not a mismatch): the file carries a trailing `energy -96` line that the stated format ("seq <S>" plus one "i x y z" line per residue) does not mention. I treated it as a claim to be verified: it equals the recomputed energy (below). Nothing else unrecognised is in the file.

## 2. Sequence — re-derived from the primary text, not from the kit's expansion

* Primary source: `inputs/thachuk_fullTextXML.xml` (sha256 recomputed `52a882759f6799e1f83b44b5325562d24f12077ceddb2a1b7d725d7e18159015`, equal to `inputs/fetch_record_2026-11-29.txt`).
* Table 1 (`<table-wrap id="T1">`), row S1-10, raw XML: `P<sub>3</sub>H<sub>2</sub>P<sub>2</sub>H<sub>4</sub>P<sub>2</sub>H<sub>3</sub>(PH<sub>2</sub>)<sub>2</sub>PH<sub>4</sub>P<sub>8</sub>H<sub>6</sub>P<sub>2</sub>H<sub>6</sub>P<sub>9</sub>HPH<sub>2</sub>PH<sub>11</sub>P<sub>2</sub>H<sub>3</sub>PH<sub>2</sub>PHP<sub>2</sub>HPH<sub>3</sub>P<sub>6</sub>H<sub>3</sub>` | Length 100 | E* −50 (square lattice).
* I wrote my own run-length expander (`my_expand.py`, recursive descent over `LETTER count?` and `(expr) count?`) without reading `inputs/expand_seqs.py`. Validated against the table's own Length column: expands all 21 Table 1 sequences (S1-1..S1-11, S2-1..S2-10) to exactly the printed lengths.
* Expansion of S1-10: `PPPHHPPHHHHPPHHHPHHPHHPHHHHPPPPPPPPHHHHHHPPHHHHHHPPPPPPPPPHPHHPHHHHHHHHHHHPPHHHPHHPHPPHPHHHPPPPPPHHH` — 100 residues, 56 H / 44 P, sha256 `ca534082d678e4a34b1e1353621c2e6e8239a4146ca17a5b3dcdc88e5982ff7a`.
* Equality: exhibit `seq` line ≡ my expansion ≡ `inputs/seqs/s1_10.txt` ≡ `inputs/thachuk_table1.txt` row — **character-for-character identical**.
* Cross-source: Bouroubi-Boumedine 2021 Table 2 row 10 prints a *different* notation, `P^{3}H^{2}P^{2}H^{4}P^{2}H^{3}(PH^{2})^{3}H^{2}P^{8}...`; my expander gives the identical 100-mer (same sha256), so the −87 bar below is for exactly this sequence.

## 3. Geometry and energy — my checker, run twice, plus three independent recounts

| property | result |
|---|---|
| z coordinate | identically 0 for all 100 residues (2D) |
| unit triangular steps | 99 steps, **0** outside {(±1,0),(0,±1),(1,1),(−1,−1)} |
| self-avoidance | 100 distinct sites for 100 residues, **0** clashes |
| H-H backbone bonds (\|i−j\|=1, excluded) | 39 |
| contacts, method A (all pairs i<j, j≥i+2, both H, triangular offset) | **96** |
| contacts, method B (occupancy dict, count H-neighbours, halve) | **96** |
| contacts, method C (pure awk, no Python) | **96** |
| contacts, method D (`inputs/check_hp_tri.py`, read only afterwards) | **96** |
| energy = −contacts | **−96** |
| `energy` trailer in file | −96 — equals recomputed |
| claimed value −96 | **match** |
| −96 strictly below the bar −87 | **yes** (margin 9) |
| bounding box / shape | x∈[−44,−28], y∈[−19,−8]; compact H core, P shell; contact degrees {2:9, 3:15, 4:31, 5:1}, the single degree-5 H is residue 99, a chain end (max 5) — physically consistent |

Determinism: my checker run 1 (`PYTHONHASHSEED=0`) and run 2 (`PYTHONHASHSEED=random`) produced byte-identical output (sha256 `04ff0152dec654ec6e78c7efbb292c47b16c458dd5bb0d5bfffd5ef47888f259`); the author's checker also gave the same line twice. The exhibit file is static (hash above).

Negative controls (checker must reject, and does, exit 1 each): swap residue 0 to H → sequence mismatch; move residue 51 off-lattice → non-triangular step + overlap; place residue 99 on residue 0 → bad step + overlap; trailer `energy -95` → trailer ≠ recomputed; claimed −95 → mismatch; bar set to −96 → "NOT strictly below".

## 4. The published bar −87 — verified from the primary text

* Source: `inputs/bouroubi_full.html` (ar5iv arXiv 1907.04190; sha256 recomputed `3337c4b1fd4f5b3011da10ea9a615da0711990fb5a1a32996d4eab282bf945f3`, equal to the fetch record). Section "5. Experimental Results".
* Table 3 (cell ids `S5.T3.*`), row 10: `Seq 10 | Length 100 | SGA NA | HGA NA | TS NA | ERS-GA NA | HHGA NA | IMOQ NA | GALSTS −87 | Fig.7(j)`. Every other algorithm column is NA at length 100. **−87 is the paper's own best (GALSTS).**
* Lattice: "each vertex of the two dimensional triangular lattice has six neighbors"; energy = −(non-consecutive H-H contacts) — same model as the definition.
* Independent confirmation that the paper's lattice is the standard triangular lattice *in practice*: the kit's decode of the paper's own Fig. 7(j) conformation (`inputs/paper_fig9j_s1_10_drawn.txt`) re-checked with my checker: identical S1-10 sequence, valid SAW, 99 unit steps, 100 distinct sites, **87 contacts → −87** on the claim's exact 6-offset lattice, matching the table. (The chain-reversed reading gives −41, as the kit records.)
* Caveat recorded: the paper's *prose* coordinate list of the six directions, `(i+1,j),(i+1,j+1),(i−1,j+1),(i−1,j),(i−1,j−1),(i+1,j−1)`, is a bipartite (triangle-free) set and is inconsistent with its own Fig. 1 names (Right-Up, Up, Left-Up, Left-Down, Down, Right-Down). Judged from the drawing (the ground truth), the lattice is the standard one; the −87 drawing reproduces on the claim's lattice, so the bar stands.

## 5. Other published numbers for this cell — judged from primary text

* **Dubey, Balaji, Kini, Sathish Kumar 2018** (Adv. Bioinformatics, PMC6031167; the kit's folder/label says "Thukral" — `AUTHOR_ATTRIBUTION_CORRECTION.md` is accurate: the fetched XML's contrib-group is Dubey/Balaji/Kini/Sathish Kumar and the string "Thukral" occurs 0 times). Table 5 caption: "...on the 2D triangular lattice model." But Section 3 of the same XML defines the lattice with **eight** Cartesian moves `(1,0),(−1,0),(0,1),(0,−1),(1,1),(−1,1),(−1,−1),(1,−1)` — the 8-neighbour king's graph, not this claim's 6-neighbour lattice. Furthermore its row B11 (printed length "100b") `P3H2P2H4P2H3(PH2)2PH4P8H6P2H6P9HPH2P11H2P3HPH2PHP2HPH3P6H3` expands (my expander) to 100 residues that **differ from Thachuk S1-10 at 13 positions (63–77)** — it is not the same sequence. Its −72 is therefore for a different sequence on a different lattice (and is above −96 anyway). Not a bar for this cell.
* Thachuk's own −50 for S1-10 is on the 2D **square** lattice (different lattice).
* `inputs/published_values.md`: Fefelova et al. 2021 covers sequences 1–8 only; Bockenhauer et al. 2008 is tabulated NA at length 100 by Bouroubi-Boumedine; the kit's earlier −94 (`inputs/our_previous_unpublished_s1_10_v4_minus94.txt`, re-checked by my checker: 94 contacts, valid) is unpublished. No other saved 6-neighbour 2D-triangular value for length 100.
* Scope limit: I did not fetch the network (NOVELTY skeptic's job); "best published" is asserted only with respect to the saved sources.

## 6. Every instruction item

| item | status |
|---|---|
| own checker written from the quoted definition before reading author code | done (`skeptic_check_hp_tri.py`, appendix) |
| sequence equality (char-for-char, re-derived from the fetched XML) | pass |
| unit triangular steps | pass (99/99) |
| self-avoidance | pass (100 distinct sites) |
| z ≡ 0 (2D) | pass |
| contact count 96 / energy −96 | pass (4 independent counts) |
| `energy -96` trailer | pass (equals recomputed) |
| strictly below −87 (Bouroubi-Boumedine 2021, Table 3 row 10, GALSTS; others NA) | pass, bar verified from the primary HTML |
| Thukral/Dubey 2018 judged from primary text | 8-move lattice, different sequence → not applicable |
| sha256 of the exhibit | pass |
| local files only, no network | pass |
| run twice (determinism) | pass, byte-identical |
| mismatches / missing objects / non-determinism | none found |

Minor observations that do not change the verdict: (a) the unstated `energy` trailer line in the exhibit; (b) the author's `check_hp_tri.py` does not check z ≡ 0 and silently skips unrecognised lines — my checker covers both for this exhibit; (c) the mislabel "Thukral" in the kit's file names, already corrected in `AUTHOR_ATTRIBUTION_CORRECTION.md`.

## Appendix — my checker (written from the definition, before reading `inputs/check_hp_tri.py`)

```python
#!/usr/bin/env python3
"""
Skeptic checker for the 2D triangular-lattice HP model, written from the definition
quoted in INSTRUCTION.md (before reading any author code):

  "a conformation is a self-avoiding walk on the 2D triangular lattice, which is Z^2
   with the 6 neighbours (x±1,y), (x,y±1), (x+1,y+1), (x-1,y-1) per site.
   Energy = -(number of H-H residue pairs with |i-j|>1 that sit on neighbouring lattice
   sites)."

Exhibit format (from the claim): a line "seq <S>" followed by one "i x y z" line per
residue.  The sequence must equal the published Thachuk 2007 Table 1 sequence S1-10
character-for-character.  Claimed energy -96 (96 non-consecutive H-H contacts), which
must be strictly below the published 6-neighbour 2D-triangular bar of -87.

Usage: skeptic_check_hp_tri.py EXHIBIT SEQFILE EXPECTED_ENERGY PUBLISHED_BAR
Exit status 0 iff every check passes.
"""
import hashlib
import sys

# The 6 neighbour offsets of the triangular lattice exactly as defined above.
NEIGHBOURS = frozenset({(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1)})


def fail(msg, errors):
    errors.append(msg)
    print("FAIL " + msg)


def main(argv):
    if len(argv) != 5:
        print(__doc__)
        return 2
    exhibit_path, seq_path = argv[1], argv[2]
    expected_energy = int(argv[3])
    published_bar = int(argv[4])
    errors = []

    # ---- 0. raw bytes / hash -------------------------------------------------------------
    with open(exhibit_path, "rb") as fh:
        raw = fh.read()
    digest = hashlib.sha256(raw).hexdigest()
    print("exhibit sha256      : %s" % digest)
    try:
        text = raw.decode("ascii")
    except UnicodeDecodeError as exc:
        fail("exhibit is not plain ASCII: %s" % exc, errors)
        return 1
    if "\r" in text:
        fail("exhibit contains carriage returns", errors)
    lines = text.split("\n")
    if lines and lines[-1] == "":
        lines = lines[:-1]
    blank_idxs = [k for k, ln in enumerate(lines) if ln.strip() == ""]
    if blank_idxs:
        fail("exhibit has blank lines at %s" % blank_idxs, errors)
    nonblank = [ln for ln in lines if ln.strip() != ""]
    if not nonblank:
        fail("exhibit is empty", errors)
        return 1

    # ---- 1. "seq <S>" header --------------------------------------------------------------
    header = nonblank[0].split()
    if len(header) != 2 or header[0] != "seq":
        fail("first line is not 'seq <S>': %r" % nonblank[0][:80], errors)
        return 1
    seq = header[1]
    n = len(seq)
    bad_chars = sorted(set(seq) - {"H", "P"})
    if bad_chars:
        fail("sequence has characters other than H/P: %s" % bad_chars, errors)
    print("sequence length     : %d" % n)
    print("H count / P count   : %d / %d" % (seq.count("H"), seq.count("P")))

    # ---- 2. sequence equality with the published S1-10 ------------------------------------
    with open(seq_path, "rb") as fh:
        ref_raw = fh.read()
    ref_text = ref_raw.decode("ascii")
    ref_lines = [ln.strip() for ln in ref_text.replace("\r", "").split("\n") if ln.strip()]
    if len(ref_lines) != 1:
        fail("reference sequence file should hold exactly one non-empty line, has %d"
             % len(ref_lines), errors)
        return 1
    ref = ref_lines[0]
    print("reference sha256    : %s" % hashlib.sha256(ref_raw).hexdigest())
    print("reference length    : %d" % len(ref))
    if seq == ref:
        print("sequence equality   : IDENTICAL to %s (character-for-character)" % seq_path)
    else:
        fail("sequence differs from reference", errors)
        if len(seq) != len(ref):
            fail("length differs: exhibit %d vs reference %d" % (len(seq), len(ref)), errors)
        for k, (a, b) in enumerate(zip(seq, ref)):
            if a != b:
                fail("first mismatch at index %d (0-based): exhibit %s vs reference %s"
                     % (k, a, b), errors)
                break

    # ---- 3. coordinate lines "i x y z" ------------------------------------------------------
    coords = {}
    extra = []
    claimed_in_file = None  # value of an optional trailing 'energy <E>' line
    for ln in nonblank[1:]:
        parts = ln.split()
        if len(parts) == 2 and parts[0] == "energy":
            try:
                claimed_in_file = int(parts[1])
            except ValueError:
                fail("'energy' trailer is not an integer: %r" % ln, errors)
            continue
        if len(parts) != 4:
            fail("coordinate line does not have exactly 4 fields: %r" % ln[:80], errors)
            continue
        try:
            i, x, y, z = (int(p) for p in parts)
        except ValueError:
            fail("coordinate line has non-integer fields: %r" % ln[:80], errors)
            continue
        if i in coords:
            fail("duplicate residue index %d" % i, errors)
            continue
        coords[i] = (x, y, z)
    print("coordinate lines    : %d" % (len(nonblank) - 1))
    if not coords:
        return 1
    idxs = sorted(coords)
    # accept 0-based or 1-based numbering, but it must be contiguous and match len(seq)
    base = idxs[0]
    if base not in (0, 1):
        fail("residue indices start at %d, expected 0 or 1" % base, errors)
    expected_idxs = list(range(base, base + n))
    if idxs != expected_idxs:
        fail("residue index set is not contiguous 0..n-1 (or 1..n): min=%d max=%d count=%d"
             % (idxs[0], idxs[-1], len(idxs)), errors)
    if len(coords) != n:
        fail("number of coordinate lines (%d) != sequence length (%d)" % (len(coords), n), errors)
    print("energy trailer       : %s" % ("absent" if claimed_in_file is None else claimed_in_file))
    if len(nonblank) - 1 != len(coords) + (1 if claimed_in_file is not None else 0):
        fail("unrecognised lines present (coordinate lines %d, trailers %d, total after header %d)"
             % (len(coords), 1 if claimed_in_file is not None else 0, len(nonblank) - 1), errors)
    if extra:
        fail("extra content: %s" % extra, errors)
    if errors:
        return 1
    pos = [coords[i] for i in expected_idxs]  # ordered by residue number
    order_ok = True
    # the file order should also be in residue order (i increasing) -- not required by the
    # definition, but record it
    file_order = [int(ln.split()[0]) for ln in nonblank[1:] if len(ln.split()) == 4]
    print("file order by i     : %s" % ("increasing" if file_order == expected_idxs else "NOT increasing (ordered by index before checking)"))

    # ---- 4. 2D: z must be 0 -----------------------------------------------------------------
    zs = sorted({p[2] for p in pos})
    print("z values            : %s" % zs)
    if zs != [0]:
        fail("z is not identically 0 (not a 2D conformation)", errors)

    # ---- 5. unit triangular steps -----------------------------------------------------------
    bad_steps = []
    for k in range(n - 1):
        d = (pos[k + 1][0] - pos[k][0], pos[k + 1][1] - pos[k][1])
        if d not in NEIGHBOURS:
            bad_steps.append((k, k + 1, d))
    print("unit-step check     : %d steps, %d bad" % (n - 1, len(bad_steps)))
    if bad_steps:
        fail("non-triangular steps: %s" % bad_steps[:10], errors)

    # ---- 6. self-avoidance -------------------------------------------------------------------
    occ = {}
    clashes = []
    for k, (x, y, z) in enumerate(pos):
        key = (x, y, z)
        if key in occ:
            clashes.append((occ[key], k, key))
        else:
            occ[key] = k
    print("self-avoidance      : %d distinct sites for %d residues" % (len(occ), n))
    if clashes:
        fail("self-intersections: %s" % clashes[:10], errors)

    # ---- 7. contact count, two independent methods ---------------------------------------------
    # method A: O(n^2) over all pairs i<j with j-i>1
    contacts_A = []
    for i in range(n):
        if seq[i] != "H":
            continue
        for j in range(i + 2, n):
            if seq[j] != "H":
                continue
            d = (pos[j][0] - pos[i][0], pos[j][1] - pos[i][1])
            if d in NEIGHBOURS:
                contacts_A.append((i, j))
    # method B: occupancy dictionary, count H neighbours of each H and halve
    count_B = 0
    for i in range(n):
        if seq[i] != "H":
            continue
        x, y, _ = pos[i]
        for dx, dy in sorted(NEIGHBOURS):
            k = occ.get((x + dx, y + dy, 0))
            if k is not None and k != i and abs(k - i) > 1 and seq[k] == "H":
                count_B += 1
    count_B //= 2
    # method B sanity: each pair counted twice
    contacts_A_sorted = sorted(contacts_A)
    print("contacts (method A) : %d" % len(contacts_A_sorted))
    print("contacts (method B) : %d" % count_B)
    if len(contacts_A_sorted) != count_B:
        fail("contact-count methods disagree: A=%d B=%d" % (len(contacts_A_sorted), count_B), errors)
    # consecutive residues (|i-j|==1) are excluded by definition; report how many H-H
    # consecutive pairs exist for transparency (they are bonds, not contacts)
    hh_bonds = sum(1 for k in range(n - 1) if seq[k] == "H" and seq[k + 1] == "H")
    print("H-H backbone bonds  : %d (excluded from contacts by |i-j|>1)" % hh_bonds)
    # any neighbouring H-H pair with |i-j|==1 must be a backbone bond (always true for SAW)
    contacts = len(contacts_A_sorted)
    energy = -contacts
    print("energy              : %d" % energy)

    # ---- 8. claimed value and published bar ------------------------------------------------------
    print("claimed energy      : %d" % expected_energy)
    if claimed_in_file is not None and claimed_in_file != energy:
        fail("'energy' trailer in file (%d) != recomputed energy (%d)"
             % (claimed_in_file, energy), errors)
    if energy != expected_energy:
        fail("energy %d != claimed %d" % (energy, expected_energy), errors)
    print("published bar       : %d" % published_bar)
    if not (energy < published_bar):
        fail("energy %d is NOT strictly below the published bar %d" % (energy, published_bar), errors)
    else:
        print("strictly below bar  : yes (%d < %d)" % (energy, published_bar))

    # ---- summary ---------------------------------------------------------------------------------
    status = "PASS" if not errors else "FAIL"
    print("contact pairs (sorted, for the record): %s" % contacts_A_sorted)
    print("RESULT: %s (%d error%s)" % (status, len(errors), "" if len(errors) == 1 else "s"))
    return 0 if not errors else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
```

## Appendix — raw checker output (run 1; run 2 byte-identical)

```
exhibit sha256      : 54b5267b9c2454cfb2ff67edb9fa5de9dcbe5d7debdaae3a65b00e6f44df469f
sequence length     : 100
H count / P count   : 56 / 44
reference sha256    : ca534082d678e4a34b1e1353621c2e6e8239a4146ca17a5b3dcdc88e5982ff7a
reference length    : 100
sequence equality   : IDENTICAL to tmp/tmp.jl2D1SpLYd/my_s1_10_nonl.txt (character-for-character)
coordinate lines    : 101
energy trailer       : -96
file order by i     : increasing
z values            : [0]
unit-step check     : 99 steps, 0 bad
self-avoidance      : 100 distinct sites for 100 residues
contacts (method A) : 96
contacts (method B) : 96
H-H backbone bonds  : 39 (excluded from contacts by |i-j|>1)
energy              : -96
claimed energy      : -96
published bar       : -87
strictly below bar  : yes (-96 < -87)
RESULT: PASS (0 errors)
contact pairs: (96 pairs listed in run output; omitted here)
RESULT: PASS (0 errors)
```

context: headless pi -p
pass: true
