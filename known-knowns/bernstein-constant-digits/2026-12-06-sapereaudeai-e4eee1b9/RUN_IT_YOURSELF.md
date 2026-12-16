# Run it yourself

All commands are run **from this folder** in a fresh shell. `python3` means Python 3.8 or
newer. Steps 1 to 6 need the standard library only. Every timing below was measured on the
machine this was built on, not estimated.

## 1. Check the files are the ones described

```sh
python3 -c "import hashlib,sys
bad=0
for line in open('SHA256SUMS',encoding='utf-8'):
    d,p = line.split(None,1); p=p.strip()
    h=hashlib.sha256(open(p,'rb').read()).hexdigest()
    if h!=d: print('BAD '+p); bad+=1
print('files differing:',bad)"
```

Expected last line: `files differing: 0`

## 2. The whole check

```sh
sh verify-it-yourself/run_checks.sh
```

Expected last line: `PASS`. Measured time here: **403 to 458 seconds** over three runs on one
machine. The spread is machine load, not non-determinism - the two clean runs produced
byte-identical output, with the same sha256. Allow up to 15 minutes on a slower machine. Nearly
all of it is section 1, the rigorous interval check of full certificates at 900 digits of working
precision, which costs about `n^2` per row.

Its real output, as produced here, is in `verify-it-yourself/RECEIPTS.md`, together with the
output of a **deliberately corrupted** copy, so the checker is shown rejecting something as well
as accepting something.

What it establishes and what it does not is stated in `README.md` under "Check It Yourself" and
in `object/CERTIFICATES.md`. In short: the digit derivation uses **every** row the claim depends
on; the bracket verification covers **13 rows of 486**, and is a spot check.

## 3. Reproduce the 334 decimals with the authors' own program

This is the independent path: the same number from a different program than the one in step 2.
`how-we-built-it/extrapolate_precision_2026-12-06.py` is the program that produced the claim. It
takes its inputs as arguments and has no hidden default paths.

Its condition (b) step wants the published value as an OEIS b-file. Third-party data is
deliberately not copied into this package, so build that file from the extracted cell recorded in
`the-record-we-beat/RECORD.md`:

```sh
mkdir -p tmp
python3 -c "
src = open('the-record-we-beat/RECORD.md', encoding='utf-8').read().splitlines()
cell = [l for l in src if l.strip().startswith('extracted_cell:')][0]
digits = cell.split('0.')[1].strip()
open('tmp/b073001.txt', 'w', newline='\n').write(
    ''.join(str(i) + ' ' + d + '\n' for i, d in enumerate(digits)))
print('wrote', len(digits), 'published decimals')
"
python3 -B how-we-built-it/extrapolate_precision_2026-12-06.py \
    object/certs_bounds_1-486_dps600.jsonl tmp/b073001.txt
```

Measured time: **3.9 seconds**. Expected, in order:

- `certificates: 486 rows, n = 1..486`, then `no gaps.`
- `margin: 5  (pre-registered fallback (M not supplied))`
- `the six determinations match the pre-registered table exactly.` The program **refuses to run**
  if they do not, which is the point of it: the designs cannot be edited without stopping it.
- `CONDITION (a)`, the three pairs agreeing on `342`, `351` and `339`.
- `CONDITION (c), strict`, the three witnesses agreeing on `411`, `423` and `408`, each shown
  raising both of its blocks' largest `n` by at least 20%.
- `minimum is C at 339, so D = 339 - 5 = 334`.
- `ACCEPTANCE` 1 through 5, all passing; acceptance 5 is `D = 334, beats it by 60` against the
  standing claim of 274.
- a 334-decimal value **identical** to `object/beta_decimals_334.txt`.
- `continuation past the claim, from the weakest determination: 41236`, so a reader can see that
  a checker which rounds to 334 places gets the same last digit this claim truncates to.
- `ACCEPTED`

Use `-B`, as above. Without it Python writes `__pycache__` into `how-we-built-it/`, which changes
that folder's contents after `SHA256SUMS` was written and makes step 1 report files it did not
list.

### The kernel is the same arithmetic that produced a REJECTED verdict

The claim program is a **sibling** of `extrapolate_extension_2026-12-02.py`, not a revision of
it, and that sibling is the program whose verdict was REJECTED on 2026-12-02. Do not take that on
trust - every function in the two files is identical, and this shows it:

```sh
python3 -c "
import ast, pathlib
def funcs(p):
    t = ast.parse(pathlib.Path('how-we-built-it/' + p).read_text(encoding='utf-8'))
    return {n.name: ast.dump(n) for n in t.body if isinstance(n, ast.FunctionDef)}
a = funcs('extrapolate_extension_2026-12-02.py')
b = funcs('extrapolate_precision_2026-12-06.py')
print('same function names :', sorted(a) == sorted(b), sorted(a))
print('all bodies identical:', all(a[k] == b[k] for k in a))
"
```

Both lines must print `True`. The six functions are `block`, `common`, `digits_of`, `enclose`,
`pair` and `val`. Only module-level constants and the driver differ between the two programs -
which is to say the arithmetic that produced the rejection and the arithmetic that produced this
claim are the same arithmetic, and the difference is entirely in the pre-registered rule applied
on top of it.

## 4. Re-measure the overclaims and the margin

The margin of 5 is the pre-registered fallback, used because no overclaim was measured at all.
This re-derives that:

```sh
python3 -B how-we-built-it/measure_overclaims_2026-12-06b.py \
    object/certs_bounds_1-486_dps600.jsonl tmp/b073001.txt
```

Worth checking in its output: **2,066 of 2,067** pairs examined, **zero** contradictions, and
**ten** pairs licensing 424-427 decimals past the reference's 423, whose tails therefore cannot
be measured. With `M` unestablished the margin falls back to 5; it is not a derived bound, and
`how-we-built-it/README.md` section 7 says so.

The sparser `measure_overclaims_2026-12-06.py` ships beside it and takes the same two arguments.
Its docstring records why the `b` variant exists: the grid had been sized against a cost estimate
that was wrong by about fiftyfold.

## 5. Re-run the case against the claim

```sh
python3 -B how-we-built-it/find_rivals_334_2026-12-06.py \
    object/certs_bounds_1-486_dps600.jsonl object/beta_decimals_334.txt
python3 -B how-we-built-it/test_rivals_c_334_2026-12-06.py \
    object/certs_bounds_1-486_dps600.jsonl object/beta_decimals_334.txt
```

The first enumerated **12,070** designs here and reported **6 contradicting**, 848 corroborating
and 11,216 licensing fewer than 334 decimals. The second steps each of the six up by 20% and
should report **6 revert, 0 survive, 0 untestable**.

**Expect a different total from the first program, and do not treat that as a failure.** It stops
on a wall-clock budget of 3,300 s (`measure_overclaims_2026-12-06b.py` uses 2,700 s), so how many
designs it examines depends on how fast your machine is. A slower machine examines fewer and
reports a smaller total; the 12,070 above is a measurement of this machine, not a property of the
search space. It cannot bias the claim in our favour: the margin is `max(5, 1 + worst overclaim
found)`, so examining fewer designs can only produce a **shorter** claim, never a longer one. The
six contradicting designs that `verify.py` section 8 re-tests are a fixed, named list, so that
check is deterministic regardless of machine speed.

Read the first program's contradicting list: it is the case against this claim, measured rather
than argued. `verify-it-yourself/verify.py` section 8 re-tests the same six independently and
**fails the package** if any of them survives.

## 6. One program here cannot be run from this package, and ships anyway

`how-we-built-it/crosscheck_334_2026-12-06.py` takes a run directory and an outbox directory as
arguments - neither of which is part of this package - so a reader cannot execute it as shipped.
It is included for provenance, because its three checks are cited in `README.md`: that the
previously filed 274 decimals are an exact prefix of these 334, that the `dps = 450`
determination agrees on all 296 decimals it licenses, and that the first 50 decimals match the
published comparator.

Two of those three are re-done from inside this package by `verify-it-yourself/verify.py`
(sections 2 and 3). The `dps = 450` comparison is not, because the `dps = 450` certificates are
not shipped here.

Its docstring's usage line also names the file `crosscheck_334.py`, which is not what the file is
called. The file is shipped unedited rather than corrected, for the reason at the top of
`how-we-built-it/README.md`.

## 7. Fetch the full certificate set and check it

The 486 full certificates are 340,532,602 bytes and cannot be shipped here. They are published:

```sh
# from https://github.com/SapereAudeAI/bernstein-constant-certificates
#      releases/tag/dps600-n1-486
sha256sum -c SHA256SUMS                                   # the release's own manifest
cat certs_1-486_dps600.jsonl.gz.part-* > certs.gz
gunzip -c certs.gz | sha256sum
# expect 190215936209664c4936f7052a750d03b96ccce23d447770d8b79b57c32f71e4
```

Then rebuild this package's tier-2 extract from the full set and compare it against the shipped
one, which is the check that the extract is a faithful reduction and not an edited file:

```sh
python3 -B how-we-built-it/build_bounds_extract_2026-12-06.py certs_1-486_dps600.jsonl tmp/extract.jsonl
cmp tmp/extract.jsonl object/certs_bounds_1-486_dps600.jsonl
```

`cmp` should print nothing. The shipped extract's sha256 is
`a02ad9b22ef3ffa27761b60c06575256b9b380db1069146a252abbf37395ba72`.

The nineteen full certificates in `object/certs_full_sample/` can be checked against the same
download, and the program that produced them re-runs its own control:

```sh
python3 -B how-we-built-it/extract_full_certs_2026-12-06.py \
    certs_1-486_dps600.jsonl object/certs_full_sample 260 268 280 312 322 336 344
```

Every row should report `CONTROL ... already present and byte-identical`, and the verdict `PASS`.

## 8. Rebuild the object from scratch

This regenerates the certificates themselves rather than trusting them. It needs `python-flint`
(for `arb` and `fmpz_poly`) and `mpmath`, which the checker in step 2 deliberately does not.

A four-row smoke test first, which takes well under a minute:

```sh
python3 -B how-we-built-it/certify_ladder_v2.py 1-4 120 0 - --solver=remez4 --certs=tmp/recheck.jsonl
```

Expected: exit 0, four rows with `verdict PASS`, and `E_1` printed as a **zero-width** bracket at
`0.125`. That is `E_2(|x|) = 1/8`, the known exact value, and it is the anchor that catches an
indexing slip - a factor-of-two error here shows up immediately. Note that row 1's
`rel width 0.000e+00` is a genuinely exact bracket, while the same string in the certificates'
own `relative_width` field is a double-precision underflow; `object/CERTIFICATES.md` explains
which is which.

Brackets produced at a lower working precision are **wider** than the shipped ones and must
*contain* them; that containment is the useful check at low `dps`. Reproducing the shipped
`1e-591` widths needs the full run:

```sh
python3 -B how-we-built-it/certify_ladder_v2.py 1-486 600 0 - --solver=remez4 --certs=tmp/full.jsonl
```

**Cost, measured:** the shipped set took **20 h 08 min 39 s** on 15 worker processes, finishing
2026-12-06T15:30:17Z. Per-row cost fits `t = 1.14e-03 * n^2.072` with an 11% residual, so a
single-process run of the whole ladder is far longer; splitting the row range across processes
and merging the certificate files is how the shipped set was built.

Compare the rebuilt file's `L_man_exp` / `U_man_exp` per row against
`object/certs_bounds_1-486_dps600.jsonl`. They should match exactly.

## 9. What the panel did, for comparison

`panel/` holds the three reviewers' verdicts and the honesty gate, copied as written, together
with `panel/gate.md`, which states the confirmed scope and what each reviewer was and was not
able to establish.
