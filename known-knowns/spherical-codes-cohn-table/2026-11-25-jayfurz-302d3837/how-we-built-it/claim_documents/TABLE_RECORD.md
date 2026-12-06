# Table record for row (3,33)

Status source of the target: https://spherical-codes.org/ (index page) and https://spherical-codes.org/plain.
The commands that fetched the files are in data/how_fetched.txt. Lines of data/fetch_record.txt (UTC time, URL,
HTTP status, bytes, sha256, file in data/):

```
2026-11-25T11:24:21Z https://spherical-codes.org/plain 200 370526 95ea63224ad6583b6d67c46ee66a7239313649ee5ba48ecbd87445aed0e0c5fc plain.txt
2026-11-25T11:24:21Z https://spherical-codes.org/ 200 2896712 e4066fed73fcc488894e7a3fc19cdbb42e2dfc5afc70d38fbf31dfe3550fbaf4 index.html
2026-11-25T11:24:22Z https://spherical-codes.org/coordinates/3/33 200 1952 74c948ddff83e7c63311407b0cdf47d95d89ee25cc238679ae05ab8fc2b4ce28 coordinates_3_33.txt
2026-11-25T11:24:23Z https://spherical-codes.org/coordinates/3/19 200 1126 85d431e74781ed82cae83f07bb19d841de082beacf9f6c90441846d1f78d0fb8 coordinates_3_19.txt
2026-11-25T11:24:23Z https://spherical-codes.org/coordinates/3/25 200 1483 11ce8f317f7a8eb317e02a83fbe26eaec1c852e7336851aff9905e1b3d5998b6 coordinates_3_25.txt
2026-11-25T11:24:23Z https://spherical-codes.org/coordinates/3/26 200 1538 0a9abf33d8b5789b27548db4d6661b31cafdbe49c30091d0bb92ade9bcf303b8 coordinates_3_26.txt
2026-11-25T11:24:24Z https://spherical-codes.org/code/3/33 200 881 30e3e0ca1cc83b382a0a59510c063670d6e52102555d21aac3baedb3fe387ae2 code_3_33.html
```

Output of `python3 code/table_record.py 3 33` (saved as out/table_record.txt):

```
fetch record (time, URL, HTTP status, bytes, sha256, file) and sha256 recomputed now:
  2026-11-25T11:24:21Z https://spherical-codes.org/plain 200 370526 95ea63224ad6583b6d67c46ee66a7239313649ee5ba48ecbd87445aed0e0c5fc plain.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-25T11:24:21Z https://spherical-codes.org/ 200 2896712 e4066fed73fcc488894e7a3fc19cdbb42e2dfc5afc70d38fbf31dfe3550fbaf4 index.html
    recomputed sha256 equal to the recorded one: True
  2026-11-25T11:24:22Z https://spherical-codes.org/coordinates/3/33 200 1952 74c948ddff83e7c63311407b0cdf47d95d89ee25cc238679ae05ab8fc2b4ce28 coordinates_3_33.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-25T11:24:23Z https://spherical-codes.org/coordinates/3/19 200 1126 85d431e74781ed82cae83f07bb19d841de082beacf9f6c90441846d1f78d0fb8 coordinates_3_19.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-25T11:24:23Z https://spherical-codes.org/coordinates/3/25 200 1483 11ce8f317f7a8eb317e02a83fbe26eaec1c852e7336851aff9905e1b3d5998b6 coordinates_3_25.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-25T11:24:23Z https://spherical-codes.org/coordinates/3/26 200 1538 0a9abf33d8b5789b27548db4d6661b31cafdbe49c30091d0bb92ade9bcf303b8 coordinates_3_26.txt
    recomputed sha256 equal to the recorded one: True
  2026-11-25T11:24:24Z https://spherical-codes.org/code/3/33 200 881 30e3e0ca1cc83b382a0a59510c063670d6e52102555d21aac3baedb3fe387ae2 code_3_33.html
    recomputed sha256 equal to the recorded one: True
line(s) of data/plain.txt starting with "3,33,": ['3,33,0.806397613648']
row of data/index.html with id "3-33":
  <tr id="3-33"><td>3</td><td><a href="/coordinates/3/33">33</a></td><td><a href="/code/3/33">0.806397613648</a></td><td>D. A. Kottwitz, <cite>The densest packing of equal circles on a sphere</cite>, Acta Cryst. Sect. A <b>47</b> (1991), 158–165, doi:<a href="https://doi.org/10.1107/S0108767390011370">10.1107/S0108767390011370</a>.</td></tr>
occurrences of "needs more optimization" in data/index.html: 0
occurrences of "&ast;" in data/index.html: 33; inside the row above: 0
occurrences of "<math" inside the row above: 0
occurrences of "Minimal polynomial" inside the row above: 0; in data/index.html: 96
```

The three files coordinates_3_19.txt, coordinates_3_25.txt and coordinates_3_26.txt are the posted codes of the
calibration rows; their polynomials are in data/plain.txt.
