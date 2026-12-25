# Record snapshot: A307163, order n = 18

This package compares only the cell A307163(18), the minimum number of intercalates in a diagonal Latin square of order 18. The bar is the best bound posted for this cell in the live sources: Eduard I. Vatutin's own proving list, the OEIS A307163 comment and the OEIS proving list a307163_4.txt.

## Fetches (plain GET requests with curl, one each, no retries, User-Agent "V3R1T4S-research-agent")

| when (UTC) | URL | HTTP | sha256 of the bytes fetched |
|---|---|---|---|
| 2026-12-25T15:47:08Z | https://oeis.org/A307163 | 200 | 4abaaa15ac4cb2a22f2dd191d2730769fb3e551af694732f9d12fa7acda58a69 |
| 2026-12-25T15:47:09Z | https://oeis.org/search?q=id:A307163&fmt=text | 200 | 2457ffb4bd83912ab90d9d5e0bad16745352b7faf87f8863d5be21c507a0b2ff |
| 2026-12-25T15:47:09Z | https://oeis.org/A307163/a307163_4.txt | 200 | db8760e09ef5e3901db73debf0f1fa859f963f40c5f402384856da68a8c4a9f8 |
| 2026-12-25T15:47:09Z | https://oeis.org/history?seq=A307163 | 200 | 99bbca580fdcd393e2a513676330e7bf6c4b49a808f42387e8cc6d4ea55f9b7c |
| 2026-12-25T15:47:10Z | https://evatutin.narod.ru/A307163_proving_list.txt | 200 | cf278765ce9954397c85ce36930196206b4e961bfe29a51f63a5d1354ee7eacf |

The UTC times are the Date response headers of each fetch. In Mountain Time (UTC-7) they are 2026-12-25 08:47:08-08:47:10 MST. The internal-format text of the OEIS entry (second row) and the OEIS proving list (third row) are byte-identical to the copies fetched earlier the same day at 15:28Z. Vatutin's live proving list has the same sha256 as the copy examined earlier the same day at 15:42Z.

## Selected response headers

https://oeis.org/A307163

    HTTP/2 200
    date: Fri, 25 Dec 2026 15:47:08 GMT
    content-type: text/html; charset=utf-8
    last-modified: Mon, 05 Jan 2026 18:34:42 GMT

https://oeis.org/search?q=id:A307163&fmt=text

    HTTP/2 200
    date: Fri, 25 Dec 2026 15:47:09 GMT
    content-type: text/plain; charset=utf-8
    content-length: 4048

https://oeis.org/A307163/a307163_4.txt

    HTTP/2 200
    date: Fri, 25 Dec 2026 15:47:09 GMT
    content-type: text/plain; charset=utf-8
    content-length: 24281
    last-modified: Sun, 05 Oct 2025 07:01:19 GMT

https://evatutin.narod.ru/A307163_proving_list.txt

    HTTP/2 200
    date: Fri, 25 Dec 2026 15:47:10 GMT
    content-type: text/plain; charset=UTF-8
    content-length: 216030
    last-modified: Sat, 14 Nov 2026 08:33:22 GMT

## Extracted cell

- A307163 internal format: "%I A307163 #77 Jan 05 2026 13:34:42".
- A307163 history: newest entry "#77 by Sean A. Irvine at Mon Jan 05 13:34:42 EST 2026".
- A307163 comment: "a(16) <= 2, a(17) = 0, a(18) <= 9, a(19) = 0, a(20) = 0, a(21) <= 11, a(22) <= 9, a(23) = 0, a(24) <= 2, a(25) = 0, a(26) <= 29, a(27) <= 35, a(28) <= 33. - Eduard I. Vatutin, added Sep 10 2023, updated Oct 05 2025". So OEIS gives a(18) <= 9.
- OEIS A307163/a307163_4.txt posts "n=18, a(18)<=9" for this cell.
- Vatutin's live proving list, line 217: "n=18, a(18)<=6", followed by "Announcement: https://vk.ru/wall162891802_3436, Eduard I. Vatutin, Sep 03 2026" and "Way of finding: neighborhoods of special types of DLS (M2)", then the 18 x 18 square. That square is how-we-built-it/controls/vatutin_proving_list_n18_6.txt (sha256 2e3fbac14678bfa60ecb64ab8dd7f80f8462e8fd2907cac2c695fe044b95ba53). Both verifiers, run with --dls-only, confirm it is a diagonal Latin square with 6 intercalates.
- The OEIS comment and the OEIS proving list still carry the older bound a(18) <= 9; Vatutin's own list, updated later, gives a(18) <= 6.
- Best posted bound for A307163(18): <= 6. This package: 3.

The pages themselves are not included (third-party content). Anyone can re-fetch the URLs above.
