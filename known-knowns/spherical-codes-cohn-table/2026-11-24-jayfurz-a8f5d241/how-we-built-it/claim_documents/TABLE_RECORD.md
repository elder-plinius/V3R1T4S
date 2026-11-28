# Table record for row (3,36)

Status source of the target: https://spherical-codes.org/ (index page) and https://spherical-codes.org/plain.
The commands that fetched the files are in data/how_fetched.txt. Lines of data/fetch_record.txt (UTC time, URL,
HTTP status, bytes, sha256, file in data/):

```
2026-11-24T11:22:12Z https://spherical-codes.org/plain 200 371025 46328e6605129b086ddc2baf72d91cf111e7e9a56a420ec313d0b026d1a77514 plain.txt
2026-11-24T11:22:13Z https://spherical-codes.org/ 200 2911663 1db1a08625547273127221837de13f722cbbc81584d82a3436b548d0ed399b96 index.html
2026-11-24T11:22:14Z https://spherical-codes.org/coordinates/3/36 200 2145 694b244efeebb3302357e8a96f020c5a64db74ff5bec6fc328c377eb864641e2 coordinates_3_36.txt
2026-11-24T11:22:14Z https://spherical-codes.org/code/3/36 200 881 845560d3852e184428f1216fa6a577d729f3c5be230b519a00615271dfdfccef code_3_36.html
2026-11-24T11:22:14Z https://spherical-codes.org/coordinates/3/19 200 1126 85d431e74781ed82cae83f07bb19d841de082beacf9f6c90441846d1f78d0fb8 coordinates_3_19.txt
2026-11-24T11:22:15Z https://spherical-codes.org/coordinates/3/25 200 1483 11ce8f317f7a8eb317e02a83fbe26eaec1c852e7336851aff9905e1b3d5998b6 coordinates_3_25.txt
2026-11-24T11:22:15Z https://spherical-codes.org/coordinates/3/26 200 1538 0a9abf33d8b5789b27548db4d6661b31cafdbe49c30091d0bb92ade9bcf303b8 coordinates_3_26.txt
```

Output of `python3 code/table_record.py 3 36` (saved as out/table_record.txt):

```
fetch record (time, URL, HTTP status, bytes, sha256, file) and sha256 recomputed now:
  2026-11-24T11:22:12Z https://spherical-codes.org/plain 200 371025 46328e6605129b086ddc2baf72d91cf111e7e9a56a420ec313d0b026d1a77514 plain.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-24T11:22:13Z https://spherical-codes.org/ 200 2911663 1db1a08625547273127221837de13f722cbbc81584d82a3436b548d0ed399b96 index.html
    recomputed sha256 equal to the recorded one: True
  2026-11-24T11:22:14Z https://spherical-codes.org/coordinates/3/36 200 2145 694b244efeebb3302357e8a96f020c5a64db74ff5bec6fc328c377eb864641e2 coordinates_3_36.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-24T11:22:14Z https://spherical-codes.org/code/3/36 200 881 845560d3852e184428f1216fa6a577d729f3c5be230b519a00615271dfdfccef code_3_36.html
    recomputed sha256 equal to the recorded one: True
  2026-11-24T11:22:14Z https://spherical-codes.org/coordinates/3/19 200 1126 85d431e74781ed82cae83f07bb19d841de082beacf9f6c90441846d1f78d0fb8 coordinates_3_19.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-24T11:22:15Z https://spherical-codes.org/coordinates/3/25 200 1483 11ce8f317f7a8eb317e02a83fbe26eaec1c852e7336851aff9905e1b3d5998b6 coordinates_3_25.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-24T11:22:15Z https://spherical-codes.org/coordinates/3/26 200 1538 0a9abf33d8b5789b27548db4d6661b31cafdbe49c30091d0bb92ade9bcf303b8 coordinates_3_26.txt
    recomputed sha256 equal to the recorded one: True
line(s) of data/plain.txt starting with "3,36,": ['3,36,0.817248185290']
row of data/index.html with id "3-36":
  <tr id="3-36"><td>3</td><td><a href="/coordinates/3/36">36</a></td><td><a href="/code/3/36">0.817248185290</a></td><td>D. A. Kottwitz, <cite>The densest packing of equal circles on a sphere</cite>, Acta Cryst. Sect. A <b>47</b> (1991), 158–165, doi:<a href="https://doi.org/10.1107/S0108767390011370">10.1107/S0108767390011370</a>.</td></tr>
occurrences of "needs more optimization" in data/index.html: 0
occurrences of "&ast;" in data/index.html: 33; inside the row above: 0
occurrences of "<math" inside the row above: 0
occurrences of "Minimal polynomial" inside the row above: 0; in data/index.html: 96
```

The three files coordinates_3_19.txt, coordinates_3_25.txt and coordinates_3_26.txt are the posted codes of the
calibration rows; their polynomials are in data/plain.txt.
