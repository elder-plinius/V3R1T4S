# The record we beat: A(19,4,7)

| item | value |
|---|---|
| URL | https://aeb.win.tue.nl/codes/Andw.html |
| fetched (UTC) | 2026-12-27T18:28:40Z (one plain curl request, curl's default User-Agent) |
| HTTP status | 200 |
| Date header | Sun, 27 Dec 2026 18:28:41 GMT |
| Last-Modified header | Sun, 27 Dec 2026 17:55:02 GMT |
| ETag header | "20bae-663a141aa0b4f" |
| Content-Length header | 134062 |
| sha256 of the fetched page | 46334a0c8d9c17beb9a6aa587c0fefa4d794090b2bb1becccc5122ca12eeee71 |

An earlier fetch at 2026-12-27T18:21:08Z returned the same page (same Last-Modified, ETag and sha256).

Cell in the page source (section "Bounds on A(n,4,w)", row n = 19, column w = 7):

```
<td><a href="cwc/d4/a19.4.7.3317H">3317</a><sup>Ata</sup></td>
```

Label Ata: "Yair Nik Atala Ríos, email 2026-12-27 with 12 new codes." No upper bound is shown in the cell; the recursive Johnson bound is 3876. The table lists w <= n/2 only, so the complement cell A(19,4,12) has no entry of its own. Hosted code a19.4.7.3317H (fetched 2026-12-27, sha256 2e53b71c198b152be866865c7b54b1c07229a877b993bf4cc49c4ab61629e223): 3317 words of weight 7 at minimum distance 4. It shares 3264 words with Porto's 3312-word code and 3038 with the object.

## The table earlier the same day

Fetch at 2026-12-27T13:22:22Z (Date header), Last-Modified Sat, 26 Dec 2026 23:50:51 GMT, ETag "20b1f-663921c4d3e3a", page sha256 7d6d105e247903445fd9159a2334722439b6cc91fd4cf1198bd30a96f7e4034e:

```
<td><a href="cwc/d4/a19.4.7.3312H">3312</a><sup>Por</sup></td>
```

Label Por: "Rafael Portugal Porto, emails 2026-12 with 2+12+5+27+10+4+12+21 codes." The table of Sat, 26 Dec 2026 11:51:43 GMT showed 3172 (label p) for the cell.

## The start code

https://aeb.win.tue.nl/codes/cwc/d4/a19.4.7.3312H, still served at 2026-12-27T18:30Z (HTTP 200, 19160 bytes, sha256 821776afa9e624e2de08d620caae448c369b32c1ea15f0c2cc29ea2ad454050a), a `$BASE=16` line, then one hexadecimal word per line. Written as 19-digit binary rows (how-we-built-it/hex_to_rows.py, sha256 of the rows file 718b47644cf9a72c1bee71268f9b10f0f4c28b426327acc5e52954643e429c9a) it has 3312 distinct words of length 19 and weight 7 at minimum distance 4. The object shares 3042 of its 3327 words with it.

## Codes derived from neighbouring cells

A shortening of an A(20,4,8) code (the words with a 1 at one coordinate, that coordinate deleted) is an A(19,4,7) code. The table's A(20,4,8) code, https://aeb.win.tue.nl/codes/cwc/d4/a20.4.8.8280H (label Por, fetched 2026-12-27, sha256 64675e5f9c89c2e8cf3db509dba8f7491917fbb17a4ce62c4781c408223e0a43), gives exactly 3312 words this way at each of its 20 coordinates (8280 x 8 / 20 = 3312); at the last coordinate (character 19, counted from 0) the shortening is Porto's 3312-word code itself. The table's A(20,4,7) value 4218 (label Por) has no hosted code, so its shortenings (the words with a 0 at one coordinate) were not checked.

## Other claims

GitHub search of elder-plinius/V3R1T4S at 2026-12-27T18:28:54Z through the API, issues and pull requests: "A(19,4,7)" 0 results, "A(19,4,12)" 0, "19,4,7" 0, "19,4,12" 0, "19.4.7" 0; "19-4-7" 12 results, none about this cell. Titles of all 1554 pull requests: none names A(19,4,7) or A(19,4,12). TROPHY_CASE.md and the INDEX.csv files on the main branch have no entry for either cell.
