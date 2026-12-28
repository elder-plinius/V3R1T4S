Real output, 2026-12-28T06:28:00.028507+00:00 UTC start. All commands exited 0.

    $ sh verify-it-yourself/run_checks.sh
    PASS A k=4 r=12 points=41 lines=123 pairs=738 opposites=41 distinct=35
    PASS B n=41 b=123 degree=12 width=4 missing_pairs=82 opposite_lines=35
    PASS

    $ python3 -B how-we-built-it/rebuild.py compact
    MATCH compact bytes 1356 sha256 00692aa37d9c470a8e3a0bd23e1bd8e1c2b021d3dc54db28bcc5c7e8ecf984f2

    $ python3 -B how-we-built-it/rebuild.py cover
    MATCH cover bytes 1356 sha256 00692aa37d9c470a8e3a0bd23e1bd8e1c2b021d3dc54db28bcc5c7e8ecf984f2

    $ python3 -B how-we-built-it/rebuild.py from-seed
    MATCH from-seed bytes 1356 sha256 00692aa37d9c470a8e3a0bd23e1bd8e1c2b021d3dc54db28bcc5c7e8ecf984f2

    $ python3 -B how-we-built-it/orbits.py how-we-built-it/bases.txt object/lines.txt
    i/j   0   1   2   3   4   5   6   7   8   9  10
      0   T TNN NET TTN ENN TNT TTE TNT TNN NTE NTT
      1       T ETT ETT NNT NTN ENT TNT NET TTN NNT
      2           T NTN ETN ETT NNT TNT TNN NNT TNT
      3               T TET NTN NTN TEN TNT TNN ETN
      4                   T NTT TTN NTN TTN ETN TTN
      5                       T NTN NET TTE NTN TEN
      6                           T NTT ENT NNT TET
      7                               T NNT TET NEN
      8                                   T TET TNN
      9                                       T NTT
     10                                           T
    E orbits 22 pairs 66
    N orbits 66 pairs 198
    T orbits 88 pairs 264
    orbits 176 core pairs 528 partitions 8 lines 123
    PASS

