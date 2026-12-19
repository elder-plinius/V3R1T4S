# A389690, public status evidence

One plain curl request for each independent URL. The response type came from Content-Type. These are the UTC start time, final URL, HTTP status, byte count, content type, client exit and SHA-256 digest from the local receipts. Paths identify the raw captures retained locally.

```
2026-12-19T00:39:42Z
URL https://oeis.org/A389690 HTTP 200 bytes 18119 type text/html; charset=utf-8
client_exit=0
c30e184ffbf2c295371fb26b2b1866fb9efbab6903d654ca959258f9bceb648e  inputs/A389690.html
2026-12-19T00:40:03Z
URL https://oeis.org/A389690/b389690.txt HTTP 200 bytes 183 type text/plain
client_exit=0
a0fc3d77b3ef73421b37232cc8d9071031a7eddaf9f5d6f3ce5b0c6fa418a2b8  inputs/b389690.txt
2026-12-19T00:40:11Z
URL https://oeis.org/history?seq=A389690 HTTP 200 bytes 21440 type text/html; charset=utf-8
client_exit=0
89d7ac5c1a643ba952fd9ee93ac61deb20c3e5bd0073f2d1b961a20a91afa21e  inputs/history.html
2026-12-19T00:40:31Z
URL https://oeis.org/history?seq=A389690&start=10 HTTP 200 bytes 25304 type text/html; charset=utf-8
client_exit=0
9a3c021ba7707c3951d615852767d5222921855748128471770e9a2bee089e95  inputs/history10.html
2026-12-19T00:40:37Z
URL https://oeis.org/history?seq=A389690&start=20 HTTP 200 bytes 33258 type text/html; charset=utf-8
client_exit=0
9199f191607444143c5581219b74a1c326f062c69b1a9831337c3663ed1c081b  inputs/history20.html
2026-12-19T00:40:45Z
URL https://oeis.org/history?seq=A389690&start=30 HTTP 200 bytes 33306 type text/html; charset=utf-8
client_exit=0
6379fdbca6682092fc67ee3910ad1736b16b3ba9750de2d7f97edef02989c841  inputs/history30.html
2026-12-19T00:40:55Z
URL https://oeis.org/A389690/a389690_2.txt HTTP 200 bytes 2795 type text/plain; charset=utf-8
client_exit=0
9fe51a4caa7f2d3f381c44fcb39b43c270c7bab12204e9cbf7e6e2c59999b61f  inputs/a389690_2.txt
```

Rui Yao’s entry and b-file end at n=22 with 4464. All 36 history revisions were examined via the four pages, with one DATA edit containing those 22 values. No a(26) occurs. The table and history bodies were fully returned. A passive script reference in their page footer was not fetched or executed.
