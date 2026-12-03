# Table record for row (3,98)

Status source of the target: https://spherical-codes.org/ (index page) and https://spherical-codes.org/plain.
The commands that fetched the files are in data/how_fetched.txt. Lines of data/fetch_record.txt (UTC time, URL,
HTTP status, bytes, sha256, file in data/):

```
2026-11-26T11:25:10Z https://spherical-codes.org/plain 200 368603 ba7137dea4299e64ab25b28da78829f0085706dfb10e468458f8e39540fbd056 plain.txt
2026-11-26T11:25:10Z https://spherical-codes.org/ 200 2858243 a4caf746844ab3df254c7d655043a424abb69c75e29771aee0e239b34ba0b494 index.html
2026-11-26T11:25:12Z https://spherical-codes.org/coordinates/3/98 200 5834 aaeab238a3fe31dd75df367c119757f32c3ccdf205ab1cb1f9219b6fe9d3c92c coordinates_3_98.txt
2026-11-26T11:25:12Z https://spherical-codes.org/coordinates/3/19 200 1126 85d431e74781ed82cae83f07bb19d841de082beacf9f6c90441846d1f78d0fb8 coordinates_3_19.txt
2026-11-26T11:25:12Z https://spherical-codes.org/coordinates/3/25 200 1483 11ce8f317f7a8eb317e02a83fbe26eaec1c852e7336851aff9905e1b3d5998b6 coordinates_3_25.txt
2026-11-26T11:25:13Z https://spherical-codes.org/coordinates/3/26 200 1538 0a9abf33d8b5789b27548db4d6661b31cafdbe49c30091d0bb92ade9bcf303b8 coordinates_3_26.txt
2026-11-26T11:25:13Z https://spherical-codes.org/code/3/98 200 801 859191c4d4f72d06343222e16fc280b87f50eede0d8cd066bc175098de68f00b code_3_98.html
```

Output of `python3 code/table_record.py 3 98` (saved as out/table_record.txt):

```
fetch record (time, URL, HTTP status, bytes, sha256, file) and sha256 recomputed now:
  2026-11-26T11:25:10Z https://spherical-codes.org/plain 200 368603 ba7137dea4299e64ab25b28da78829f0085706dfb10e468458f8e39540fbd056 plain.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-26T11:25:10Z https://spherical-codes.org/ 200 2858243 a4caf746844ab3df254c7d655043a424abb69c75e29771aee0e239b34ba0b494 index.html
    recomputed sha256 equal to the recorded one: True
  2026-11-26T11:25:12Z https://spherical-codes.org/coordinates/3/98 200 5834 aaeab238a3fe31dd75df367c119757f32c3ccdf205ab1cb1f9219b6fe9d3c92c coordinates_3_98.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-26T11:25:12Z https://spherical-codes.org/coordinates/3/19 200 1126 85d431e74781ed82cae83f07bb19d841de082beacf9f6c90441846d1f78d0fb8 coordinates_3_19.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-26T11:25:12Z https://spherical-codes.org/coordinates/3/25 200 1483 11ce8f317f7a8eb317e02a83fbe26eaec1c852e7336851aff9905e1b3d5998b6 coordinates_3_25.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-26T11:25:13Z https://spherical-codes.org/coordinates/3/26 200 1538 0a9abf33d8b5789b27548db4d6661b31cafdbe49c30091d0bb92ade9bcf303b8 coordinates_3_26.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-26T11:25:13Z https://spherical-codes.org/code/3/98 200 801 859191c4d4f72d06343222e16fc280b87f50eede0d8cd066bc175098de68f00b code_3_98.html
    recomputed sha256 equal to the recorded one: True
line(s) of data/plain.txt starting with "3,98,": ['3,98,0.931239991046']
row of data/index.html with id "3-98":
  <tr id="3-98"><td>3</td><td><a href="/coordinates/3/98">98</a></td><td><a href="/code/3/98">0.931239991046</a></td><td>N. J. A. Sloane, with the collaboration of R. H. Hardin, W. D. Smith, and others, <cite>Tables of spherical codes</cite>, 1994–1996.</td></tr>
occurrences of "needs more optimization" in data/index.html: 0
occurrences of "&ast;" in data/index.html: 33; inside the row above: 0
occurrences of "<math" inside the row above: 0
occurrences of "Minimal polynomial" inside the row above: 0; in data/index.html: 94
```

The three files coordinates_3_19.txt, coordinates_3_25.txt and coordinates_3_26.txt are the posted codes of the
calibration rows; their polynomials are in data/plain.txt.
