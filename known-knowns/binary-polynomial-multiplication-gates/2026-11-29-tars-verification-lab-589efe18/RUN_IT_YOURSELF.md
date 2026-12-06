# Run it yourself

From this folder, with Python 3 (standard library only):

```sh
sh verify-it-yourself/run_checks.sh
```

Expected output (last line `PASS`):

```
object/binpolymult_n18_433.slp: OK
n=18 AND=162 XOR=271 gates=433 OK
and=162 xor=271 gates=433 bad_outputs=0 RESULT OK 
PASS
```

## Rebuild the object

See how-we-built-it/COMMANDS.md. Summary: download BinPolMult.tar.gz from Peralta's CMT page, convert s_18_m_1.opt.rem with
rem2slp.py (renaming only; it recounts to 438), compile rpaar.c (`gcc -O2 -o rpaar rpaar.c`), and run rebuild.py for n = 18
(seed 1, 200 restarts). That keeps the top layer and the 162 AND gates and re-synthesises the bottom XOR layer from 204 to 199 gates.
Several other seeds (31-34, 3000 restarts) also reach 433. The order of gates may differ between runs; the claim is the saved object file.
