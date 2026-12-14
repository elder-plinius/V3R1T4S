# Parts needed by fixed_constructions_11.py, h1h2_11.py, edits_11.py and zenodo_11.py

`fixed_constructions_11.py` and `h1h2_11.py` build the constructions of Thurber (2002) of order 11, first with
the matrices of his paper (rebuilt by tlib.py; nothing to supply) and then with the instances published since.
`edits_11.py` restricts and edits published instances; `zenodo_11.py` composes and edits the instances of
Zenodo record 24671970. Those instances are other people's work and are not copied into this
package. To rerun the rows that use them, put these files into this folder, in the format of
object/object.prefs (optional comment lines starting with `#`, then the men's lists, then the women's lists,
numbers from 1, most preferred first):

| file | what | where to get it |
|---|---|---|
| ong_n7_81.prefs, ong_n9_365.prefs, ong_n11_1690.prefs, ong_n13_7123.prefs | the instances of Ong, Ang, Ho, Eilers, Marks and Buzi | https://oeis.org/A357271/a357271_1.txt ; `verify-it-yourself/calibrate.py` converts that file and writes exactly these files (and the order-15 one) into its output folder |
| jo_n7_85.prefs | the order-7 instance with 85 stable matchings of M. Jo | Zenodo record 23329599 (https://doi.org/10.5281/zenodo.23329599): the table of a strict complete profile in the manuscript of the release, people renumbered 1..7 |
| merged_n13_9836.prefs, merged_n13_7698.prefs | the two merged order-13 instances of this repository | ../../../../2026-10-15-r-nikhil-30437fed/object/object.prefs and ../../../../2026-10-14-r-nikhil-ec9b2daf/object/instance_n13.txt when this package sits in the repository |

| atashbar_n9_420.prefs, atashbar_n10_1008.prefs, atashbar_n11_1854.prefs, atashbar_n11_1854_word.txt | the three instances of T. Atashbar and the word of the order-11 one (needed by zenodo_11.py) | Zenodo record 24671970 (https://doi.org/10.5281/zenodo.24671970), files instances/cert_n9_420.txt, cert_n10_1008.txt, cert_n11_1854.txt; `verify-it-yourself/convert_zenodo.py CERT_FILE OUT_PREFS OUT_WORD` converts each (RUN_IT_YOURSELF.md has the loop) |

The instances of the 2025 poster (orders 5 to 19) are not files to fetch: `poster_instances.py OUT_DIR` rebuilds
them from the rule printed on the poster and writes them to OUT_DIR, which is then the first argument of the
two programs.

`candidate_n11_1883.prefs` is a copy of object/object.prefs, and `word.txt` a copy of how-we-built-it/word.txt.
`candidate_n10_1008.prefs` is the order-10 instance with 1008 stable matchings of the same contributor (open
pull request 1288 of this repository, unmerged); it is used for the composition with G(1).

The rows computed with the matrices of the paper, the validation against its Table 3 (`validate_B.py`), the
pseudo-Latin tests, `edits_11.py restrict12` and the searches need none of the files above. The complete output
of the kit run, with all parts present, is in how-we-built-it/records/.
