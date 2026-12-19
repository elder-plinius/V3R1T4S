# Parts needed by fixed_constructions.py

`fixed_constructions.py 10` builds every construction of Thurber (2002) of order 10, first with the matrices of
his paper (rebuilt by tlib.py; nothing to supply) and then with the instances published since. Those instances
are other people's work and are not copied into this package. To rerun the rows that use them, put these files
into this folder, in the format of object/object.prefs (optional comment lines starting with `#`, then the
men's lists, then the women's lists, numbers from 1, most preferred first):

| file | what | where to get it |
|---|---|---|
| ong_n7_81.prefs, ong_n9_365.prefs (also ong_n11_1690.prefs, ong_n13_7123.prefs, ong_n15_27059.prefs, which the order-10 run reads but does not use in any reported row) | the instances of Ong, Ang, Ho, Eilers, Marks and Buzi | https://oeis.org/A357271/a357271_1.txt ; `verify-it-yourself/calibrate.py` converts that file and writes exactly these five files into its output folder |
| jo_n7_85.prefs | the order-7 instance with 85 stable matchings of M. Jo | Zenodo record 23329599 (https://doi.org/10.5281/zenodo.23329599): the table of a strict complete profile in the manuscript of the release, people renumbered 1..7 |
| jo7_x_K2_n14.prefs | the doubling of that order-7 instance (order 14, 24992; listed for reference in the order-10 run) | `tlib.lexprod(jo, K2)` with K2 = (2, [[1, 2], [2, 1]], [[2, 1], [1, 2]]), written with `tlib.write_prefs` |
| merged_n13_9836.prefs | the merged order-13 instance of this repository (read by the program, not used in a reported order-10 row) | ../../../../2026-10-15-r-nikhil-30437fed/object/object.prefs when this package sits in the repository |

`candidate_n10_1008.prefs` is a copy of object/object.prefs.

The rows computed with the matrices of the paper, the validation against its Table 3 (`validate_B.py`), the
pseudo-Latin tests and the doubling search need none of these files. The complete output of the kit run, with
all parts present, is how-we-built-it/records/fixed10.txt.
