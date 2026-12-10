# Commands

Machine: Apple M4 Pro laptop (14 cores, 24 GB), Apple clang, Python 3.12. No search was run for this cell.

The object is the table's own record code of the neighbouring cell A(46,8,8) (10002 words, label Hu:
https://aeb.win.tue.nl/codes/cwc/d8/a46.8.8.10002H ), shortened on one coordinate: keep the words that have a zero in that coordinate and delete the
coordinate. Length drops by one, weight and minimum distance are unchanged. Averaging over the 46 coordinates
guarantees at least ceil(10002 * 38 / 46) = 8263 words; the coordinate with the fewest ones gives more.

    curl -s -o start.txt https://aeb.win.tue.nl/codes/cwc/d8/a46.8.8.10002H
    python3 shorten.py start.txt 46 out.txt

Output of the second command on the hosted file (last line): `coordinate 31 has 1731 ones; 8271 of 10002 words kept`.
The chosen coordinate is 31 (bit 31 of the hex words, counted from 0). out.txt is byte for byte the object of this
package (sha256 cc06835f24bcaa77dcf1ae0f404550f7287cb1a6eae31e76d8fb5ffcd2bf7396).

`verify.py file n d w` checks a code over all pairs (hex words, one per line); the object was also checked with it.

## Reproducibility

Deterministic: the two commands above reproduce the object byte for byte, as long as the hosted file is unchanged
(sha256 of the hosted file at the time of packaging: 9d08089a788be4839fbf4fb5dd51415c2891e203b0251a1a9730bc5d8e6b4d96).
