# Brouwer table fetch receipt

- URL and final URL https://aeb.win.tue.nl/codes/Andw.html
- Fetch UTC 2026-12-14T13:08:51Z
- HTTP status 200
- Page SHA-256 `0732e366413fd984c2373c35e1cb0a4c98d205b5e319e1845c3d7c24b054d39d`

```http
HTTP/2 200
server: nginx
date: Mon, 14 Dec 2026 13:08:51 GMT
content-type: text/html
content-length: 133358
vary: Accept-Encoding
last-modified: Sun, 13 Dec 2026 21:22:48 GMT
etag: "208ee-6628a86df06be"
accept-ranges: bytes
alt-svc: h3=":443"; ma=86400
```

For `d=6`, row `n=26` and column `w=12` give A(26,6,12) lower bound 15,128 [Sma] and upper bound 50,169.

```html
<td><a href="cwc/d6/a26.6.12.15128H">15128</a><sup>Sma</sup>-50169<sup>S</sup></td>
```

The row ends at weight 13, so the page represents the complementary cell A(26,6,14) with the same entry. Complementation preserves word count and pairwise Hamming distance and maps weight 12 to 14. [Brouwer’s table](https://aeb.win.tue.nl/codes/Andw.html)
