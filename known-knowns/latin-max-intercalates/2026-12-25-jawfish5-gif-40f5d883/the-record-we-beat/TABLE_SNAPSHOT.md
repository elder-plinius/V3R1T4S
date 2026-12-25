# Record snapshot: OEIS A307164, order n = 22

This package compares only the cell n = 22 of the maximum number of intercalates in a diagonal Latin square (partial win p1).

## Fetches (plain GET requests with curl, one each, no retries)

| when (UTC) | URL | HTTP | sha256 of the bytes fetched |
|---|---|---|---|
| 2026-12-25T12:27:12Z | https://oeis.org/A307164 | 200 | a49c126d9699cab733acd5f24fc20da730fb6694f49aadd59ec2764ab015acec |
| 2026-12-25T12:27:15Z | https://oeis.org/history?seq=A307164 | 200 | 4707422268bc5b81926048794a7ada472d712026feb80c1d913f883d1d6bca72 |
| 2026-12-25T12:27:58Z | https://oeis.org/A307164/a307164_5.txt | 200 | b21fbe9c534737beef61a8cc558699253f1f883221c9ea8c82f70807b51716ff |

The UTC times are the Date response headers of each fetch.

## Selected response headers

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

- A307164 history: newest entry "#74 by Sean A. Irvine at Fri Oct 10 00:05:02 EDT 2025"; no newer revision above it.
- A307164 comment: "a(10) >= 109, a(11) >= 172, a(12) >= 324, a(13) >= 216, a(14) >= 391, a(15) >= 630, a(16) >= 960, a(17) >= 736, a(18) >= 547, a(19) >= 457, a(20) >= 1500, a(21) >= 785, a(22) >= 887, a(23) >= 899, ... - Eduard I. Vatutin, May 31 2021, updated Oct 05 2025".
- a307164_5.txt: "n=22, a(22)>=887", "Announcement: https://vk.com/wall162891802_2953, Eduard I. Vatutin, Feb 26 2025", "Way of finding: neighborhoods of special types of DLS", followed by the 22 x 22 square. That square is how-we-built-it/controls/baseline_a307164_n22_887.txt, and both verifiers confirm it is a diagonal Latin square with 887 intercalates.
- Listed lower bound for n = 22: 887. This package: 1069.

Other check made during the novelty sweep on 2026-12-25 (contributor text, unverified): Vatutin's spectrum file of order-22 diagonal Latin squares (872 squares) has 887 as its largest intercalate count.

The pages themselves are not included (third-party content). Anyone can re-fetch the URLs above.
