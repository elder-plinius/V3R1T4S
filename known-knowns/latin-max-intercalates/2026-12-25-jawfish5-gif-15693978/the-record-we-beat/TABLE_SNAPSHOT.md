# Record snapshot: OEIS A092237 and A307164, order n = 22

This package compares only the cell n = 22 of the maximum number of intercalates in a Latin square. The bar is the largest lower bound listed for n = 22 in A092237 (comments and proving lists) and A307164 (comments and proving list).

## Fetches (plain GET requests with curl, one each, no retries)

| when (UTC) | URL | HTTP | sha256 of the bytes fetched |
|---|---|---|---|
| 2026-12-25T12:27:08Z | https://oeis.org/A092237 | 200 | fad71eef6e2f19020e3198cb9a6a41a2d4c7284c2655a37fa035c4f80da0c7e2 |
| 2026-12-25T12:27:10Z | https://oeis.org/history?seq=A092237 | 200 | 5bd0924f771a6f8477aa1170851aba04ca367a5e8ed787c286c664e448ee1756 |
| 2026-12-25T12:27:12Z | https://oeis.org/A307164 | 200 | a49c126d9699cab733acd5f24fc20da730fb6694f49aadd59ec2764ab015acec |
| 2026-12-25T12:27:55Z | https://oeis.org/A092237/a092237_3.txt | 200 | 012160866db1a08a0f4f404e12b37638accf897e57137b5c3fa51e29d70122c5 |
| 2026-12-25T12:27:58Z | https://oeis.org/A307164/a307164_5.txt | 200 | b21fbe9c534737beef61a8cc558699253f1f883221c9ea8c82f70807b51716ff |
| 2026-12-25T12:28:00Z | https://oeis.org/A092237/a092237_2.txt | 200 | 8ba511ee48a02234ce897aa943d57a69cf89be5f97e7d7d498ea9ccedec1818b |

The UTC times are the Date response headers of each fetch.

## Selected response headers

https://oeis.org/A092237

    HTTP/2 200
    date: Fri, 25 Dec 2026 12:27:08 GMT
    content-type: text/html; charset=utf-8
    last-modified: Fri, 25 Dec 2026 04:26:43 GMT

https://oeis.org/A092237/a092237_3.txt

    HTTP/2 200
    date: Fri, 25 Dec 2026 12:27:55 GMT
    content-type: text/plain; charset=utf-8
    content-length: 821593
    last-modified: Fri, 11 Dec 2026 08:00:08 GMT

https://oeis.org/A092237/a092237_2.txt

    HTTP/2 200
    date: Fri, 25 Dec 2026 12:28:00 GMT
    content-type: text/plain; charset=utf-8
    content-length: 23388
    last-modified: Wed, 26 Nov 2025 08:20:53 GMT

https://oeis.org/A307164

    HTTP/2 200
    date: Fri, 25 Dec 2026 12:27:12 GMT
    content-type: text/html; charset=utf-8
    last-modified: Fri, 10 Oct 2025 04:05:02 GMT

https://oeis.org/A307164/a307164_5.txt

    HTTP/2 200
    date: Fri, 25 Dec 2026 12:27:58 GMT
    content-type: text/plain; charset=utf-8
    content-length: 25009
    last-modified: Sun, 05 Oct 2025 07:05:04 GMT

## Extracted cells

- A092237 history: newest entry "#75 by Sean A. Irvine at Thu Dec 24 23:26:43 EST 2026"; no newer revision above it.
- A092237 comment: "a(13) >= 216, ... a(21) >= 1026, a(22) >= 1497, a(23) >= 983, ... - Eduard I. Vatutin, Mar 02 2025, updated Nov 26 2025".
- A092237 links the current proving list for the maximum number of intercalates: "Eduard I. Vatutin, Proving list, maximum number of intercalates (best known examples)", /A092237/a092237_3.txt.
- a092237_3.txt: "n=22, a(22)>=1497", "Announcement: -, Eduard I. Vatutin, Jan 23 2024", "Way of finding: composite squares method 2x11 (M2)", followed by the 22 x 22 square. That square is how-we-built-it/controls/baseline_a092237_n22_1497.txt, and both verifiers count 1497 intercalates in it.
- a092237_2.txt: "n=22, a(22)>=1497".
- A307164 comment: "a(10) >= 109, ... a(22) >= 887, ... - Eduard I. Vatutin, May 31 2021, updated Oct 05 2025"; A307164 states 0 <= A307163(n) <= A307164(n) <= A092237(n).
- a307164_5.txt: "n=22, a(22)>=887".
- Largest listed lower bound for n = 22: 1497. This package: 1551.

Other checks made during the novelty sweep on 2026-12-25 (contributor text, unverified): Vatutin's spectrum file of order-22 Latin squares (1,435 squares) has 1497 as its largest intercalate count; the saved GitHub search of elder-plinius/V3R1T4S for "latin" returned 13 items, of which the only latin-max-intercalates claim is the closed pull request #1253, "order-28 Latin square with 3324 intercalates (published bar 2940)".

The pages themselves are not included (third-party content). Anyone can re-fetch the URLs above.
