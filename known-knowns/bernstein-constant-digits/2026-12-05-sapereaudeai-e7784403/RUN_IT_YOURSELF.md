# Run it yourself

All commands are run **from this folder** in a fresh shell. `python3` means Python 3.8 or
newer. Steps 1 and 2 need the standard library only.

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

Expected last line: `PASS`. Measured time on the machine this was built on: **138 seconds**.
Allow up to 15 minutes on a slower one. Most of it is the exact-integer bracket checks on the
larger sample rows and the exact-rational extrapolations in sections 4 to 9.

Its real output, as produced here, is in `verify-it-yourself/RECEIPTS.md`.

What it establishes, and what it does not, is stated in `README.md` under
"Check it yourself" and in `object/CERTIFICATES.md`. In short: the digit derivation uses
**every** row the claim depends on; the bracket verification covers **12 rows of 400**, which
is the target bank's prescribed sample plus two exact anchors, and is a spot check.

## 3. Reproduce the 274 decimals with the authors' own code instead

This is the independent path: the same numbers from a different program.
`how-we-built-it/extrapolate_disjoint_2026-12-03c.py` is the program that produced the claim.
It takes both its inputs as arguments and has no hidden default paths.

Five files of that program ship here and only the last is the claim. Their **code** is the same
throughout except for one constant: remove the module docstring from any two of them and the
12-01, 12-02, 12-03b and 12-03c files all parse to the same tree, and the 12-03 file differs from
the 12-02 file only in `CLAIM_D`. Everything else that changed between them is prose, in each
case because a reviewer found a false statement in the docstring of the file before it. The next
subsection is the check that proves it, and it is worth running rather than believing.

Its condition (b) step wants the published value as an OEIS b-file. Third-party data is
deliberately not copied into the package, so build that file from the extracted cell recorded
in `the-record-we-beat/RECORD.md`:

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
python3 how-we-built-it/extrapolate_disjoint_2026-12-03c.py \
    object/certs_bounds_1-400_dps450.jsonl tmp/b073001.txt
```

Running the 12-03 and 12-03b files on the same two arguments prints the same output byte for
byte, which is a weaker check than the AST comparison below and worth doing anyway, because it
tests the files as they will actually be run.

Expected, in order:

- `CONDITION (a)`: the three pairs of disjoint ranges, agreeing on `281`, `285` and `279`
  decimals, then `the three pairs agree with each other on all 279 decimals of the weakest`.
- `THE CLAIM: 274 decimals`, with `the weakest of the three pairs licenses 279, so the claim is
  5 below it`. (An earlier version of this page said `3 below it`, from when the margin was 3.
  The program prints 5.)
- `CONDITION (c)`, strict form: three witnesses raising **every** block's own largest `n` by at
  least 20% and licensing `326`, `328` and `334`, each `holds, all 274 claimed decimals
  reproduced`, then `condition (c), strict reading: HOLDS`.
- `CONDITION (b)`: `first 50: match`.
- `THE PARITY ROUTE`, printed for comparison and explicitly not used for condition (a).
- a 274-decimal value identical to `object/beta_decimals_274.txt`.
- the next determined decimals, `98567872`, so a reader can see why a checker that rounds
  to 274 places gets a last digit of `7` where this claim truncates to `6`.

### Verifying the claims this package makes about its own programs

The claim rests on a program whose docstring was corrected twice after its results were seen, and
on a measurement program that gained eleven entries after a panel found them, so do not take the
"only prose moved" and "one constant" statements on trust. Under the standing rule for this run
such a change becomes a new timestamped file rather than an edit to the file that ran, and every
earlier file ships unchanged. This check needs only the standard library and covers both
lineages:

```sh
python3 -c "
import ast, pathlib
def strip(text):
    t = ast.parse(text)
    if (t.body and isinstance(t.body[0], ast.Expr)
            and isinstance(t.body[0].value, ast.Constant)
            and isinstance(t.body[0].value.value, str)):
        t.body = t.body[1:]
    return ast.dump(t)
def read(p):
    return pathlib.Path('how-we-built-it/' + p).read_text(encoding='utf-8')
s01 = read('extrapolate_disjoint_2026-12-01.py')
s02 = read('extrapolate_disjoint_2026-12-02.py')
s03 = read('extrapolate_disjoint_2026-12-03.py')
s03b = read('extrapolate_disjoint_2026-12-03b.py')
s03c = read('extrapolate_disjoint_2026-12-03c.py')
m03 = read('measure_overclaims_2026-12-03.py')
m03b = read('measure_overclaims_2026-12-03b.py')
m03c = read('measure_overclaims_2026-12-03c.py')
ADDED = ['36-209 | 210-312', '44-211 | 212-314', '48-212 | 213-315',
         '65-217 | 218-319', '67-218 | 219-320', '80-223 | 224-324',
         '118-244 | 245-342', '129-251 | 252-348', '142-260 | 261-356',
         '152-267 | 268-362', '164-276 | 277-370']
def without(src, labels):
    keep = [l for l in src.split(chr(10))
            if not any(('\"' + x + '\"') in l for x in labels)]
    return strip(chr(10).join(keep))
print('12-01 vs 12-02, docstrings removed, identical  :', strip(s01) == strip(s02))
print('12-03 holds exactly one CLAIM_D = 274         :', s03.count('CLAIM_D = 274') == 1)
print('reverting it reproduces the 12-02 AST         :',
      strip(s03.replace('CLAIM_D = 274', 'CLAIM_D = 276')) == strip(s02))
print('and the 12-03 AST does differ from 12-02      :', strip(s03) != strip(s02))
print('12-03b vs 12-03, docstrings removed, identical:', strip(s03b) == strip(s03))
print('12-03c vs 12-03, docstrings removed, identical:', strip(s03c) == strip(s03))
print('measure 12-03b minus its 2 added rows  = 12-03:', without(m03b, ADDED[:2]) == strip(m03))
print('measure 12-03c minus its 11 added rows = 12-03:', without(m03c, ADDED) == strip(m03))
print('and measure 12-03c does differ from 12-03     :', strip(m03c) != strip(m03))
"
```

All nine lines must print `True`. The first shows that the prose corrections between the 12-01
and 12-02 files changed no code at all; the next three that the margin constant is the only code
difference the 12-03 file introduces; the fifth and sixth that **neither** 12-03b nor 12-03c -
and 12-03c is the claim - changed any code whatever, only prose; and the last three that the only
code change in the measurement program is the eleven named designs added for the eleven adjacent
pairs that license exactly 274 and contradict the claim, two of which 12-03b had already added.

**Each of the three prose corrections was prompted by a reviewer finding a false statement, not
by the authors re-reading their own text.** That is worth knowing when judging how much weight to
put on the prose that is left.

### The two superseded programs

Both are kept byte-identical to the versions that ran, so their wrong output lines are
documented here rather than corrected.

`how-we-built-it/extrapolate_parity_2026-12-01.py` uses the parity split of `[96,333]`, which
is where the figure 276 came from and which is no longer offered for condition (a).
**Two wrong lines in it, both about decimal 277.** Its docstring says "decimal 277 of the claim
is 5" - true of the `n_max = 400` determinations, but not of this program's own blocks, which
give `4` and `0` there and part company at exactly that decimal. And its closing note cites
that `409...` continuation as showing that rounding would alter decimal 276, which does not
follow from a leading `4`. The claimed string *is* a truncation, and `README.md` gives the
correct basis: the condition (a) pairs themselves reach 279 and continue `5, 6, 7`.

`how-we-built-it/extrapolate_v2_certified.py` produced this target's earlier 247-decimal
result - but **not from the certificates in this package**, and an earlier version of this
paragraph said otherwise. It does not use a fixed node design at all: it sweeps block sizes and
offers whichever pair of equal-length disjoint blocks agrees furthest, so what it offers depends
on which certificate set it is given. The 247 came from its own default certificate file, named
in its docstring, which stops at `n = 200` and is not shipped. Run it here:

```sh
python3 how-we-built-it/extrapolate_v2_certified.py object/certs_bounds_1-400_dps450.jsonl
```

and it reports `condition (a): best agreement at m = 151`, blocks `97..248` and `249..400`,
`the two blocks AGREE on 298 decimals`, amplification of the high block `1.013e+118`. Those 298
decimals are the independent reference this claim cites elsewhere, and they do agree with the
claim. The earlier version of this paragraph gave `247 at m = 118 over 96..214 and 215..333 with
amplification 3.355e+95`; none of those four figures is what the program prints on the shipped
file.

Two known defects remain, both left uncorrected because the program is kept as it ran: its
`condition (b)` step reads `data/b073001.txt` relative to the folder above the script, which
does not exist in this package, so it raises `FileNotFoundError` **after** printing conditions
(a) and (c) - that is the expected end of the run here, not a failure of the claim; and its
closing `worst relative width ... 0.000e+00` is a double-precision underflow, not an exact
bracket - the true worst width is `1e-440.4`.

## 3b. Re-measure the overclaims and the margin

The five-decimal margin is `1 + M` with `M = 4` the worst overclaim measured. This program
re-derives that from the certificates, and it is the source of every overclaim figure in
`DESIGN_PROVENANCE.md` section 2:

```sh
python3 how-we-built-it/measure_overclaims_2026-12-03c.py \
    object/certs_bounds_1-400_dps450.jsonl object/beta_decimals_274.txt
```

Five things in its output are worth checking in particular:

- the two references - the 298-decimal `97-248 | 249-400` and the 334-decimal
  `80-276 | 277-400` - **agree with each other on all 298 decimals of the shorter one**, which
  is what makes the longer one usable for scoring designs that license past 298;
- the three condition (a) witnesses overclaim by **0**: each is correct to exactly what it
  licenses;
- the worst overclaim among the named designs is **4**, and `279 - (1 + 4) = 274`;
- its `+20%` self-check reproduces the claim's own three condition (c) witnesses from the step
  rule it uses, which is the evidence that the rule it then applies to the contradicting
  designs is the claim's rule and not one invented for the purpose.

- the **eleven** adjacent designs that license exactly 274 - the claimed length - and
  contradict the claim: six revert under the `+20%` step and five cannot be stepped at all,
  because their stepped versions need certified rows at `n` = 411, 418, 428, 435 and 444 and the
  ladder stops at 400. Those five are untested, not passed. `verify-it-yourself/verify.py`
  section 10 measures the same eleven independently and FAILS the package if any survives.

It also prints the designs that **contradict** the claimed digits, and what happens to them
under the `+20%` step. Read that section: it is the case against the claim, measured.

**One line of this program's own output is wrong, and it ships that way.** Its closing paragraph
says the designs condition (c) cannot be tested on are the ones "already reaching `n = 400`". The
real boundary is a largest `n` above **333**, since `333 * 1.2 = 399.6` rounds up to the
certified row 400 while `334 * 1.2 = 400.8` rounds up to 401, which does not exist here. The
program's own per-pair lines are right - they print the rows each design would need, 411 through
444 - and only the summary sentence is wrong. It is wrong in code rather than in a docstring, so
correcting it would have been a post-results change to the program itself; it is disclosed here
and in the program's docstring instead. The same error was made in three places in an earlier
draft of this package's documents, and corrected there.

## 3c. Re-run the design survey

```sh
python3 how-we-built-it/design_survey_2026-12-01d.py \
    object/certs_bounds_1-400_dps450.jsonl object/beta_decimals_274.txt
```

Both arguments are required; without them it exits with `IndexError`. It is the source of the
table in `DESIGN_PROVENANCE.md` section 3. **Three lines of its output are out of date** and
that document names all three: a stale `<- THE CLAIM` label on the parity row, a superseded
condition (c) block, and a closing paragraph that still prints a withdrawn "0 in 509 pairs"
figure. The program is shipped unedited rather than corrected, for the reason given at the top
of `how-we-built-it/README.md`.

## 4. Rebuild the object from scratch

This regenerates the certificates themselves rather than trusting them. It needs
`python-flint` (for `arb` and `fmpz_poly`) and `mpmath`, which the checker in step 2
deliberately does not.

```sh
python3 how-we-built-it/certify_ladder_v2.py 1-4 120 0 - --solver=remez4 --certs=tmp/recheck.jsonl
```

Expected: exit 0, a four-row table with `verdict PASS` on each and `rel width 0.000e+00` on
row 1, then a brackets block that prints `E_1` as a **zero-width** bracket to 70 decimals:

```
  E_1   in [0.1250000000000000000000000000000000000000000000000000000000000000000000,
          0.1250000000000000000000000000000000000000000000000000000000000000000000]
```

Row 1's `0.000e+00` is a genuinely exact bracket, unlike the same string in the superseded
extrapolator's closing line, which is a double-precision underflow. That exact value is
`E_2(|x|) = 1/8`, the known exact value, and it is the anchor that catches an indexing slip
(a factor-of-two error here shows up immediately). Takes well under a minute.

Brackets produced at a lower working precision are **wider** than the shipped ones and must
*contain* them; that containment is the useful check at low `dps`. Reproducing the shipped
`1e-440` widths needs `dps 450`:

```sh
python3 how-we-built-it/certify_ladder_v2.py 1-400 450 0 - --solver=remez4 --certs=tmp/full.jsonl
```

**Cost, measured:** about **33 hours** single-process, or about **12 hours** split across 7
worker processes on an 8-core laptop. The measured parallel speedup on 7 workers is only
**2.8x**, not 7x: every worker holds 97-98% of a core, so this is memory bandwidth, not CPU
starvation. Splitting the row range across processes and merging the certificate files is how
the shipped set was built.

Compare the rebuilt file's `L_man_exp` / `U_man_exp` per row against
`object/certs_bounds_1-400_dps450.jsonl`. They should match exactly.

## 5. What the panel did, for comparison

`panel/` holds the three skeptics' verdicts and the honesty gate, copied as written.
`panel/reproduce.md` records a reviewer that verified **all 400 rows** - not a sample - with its
own checker written from the definition, using a different upper-bound constant than ours, and
rejected 80 deliberately injected defects. `panel/reproduce_round1_superseded.md` is an earlier
round that failed on the package's documentation; `panel/gate.md` explains that and what was
repaired.
