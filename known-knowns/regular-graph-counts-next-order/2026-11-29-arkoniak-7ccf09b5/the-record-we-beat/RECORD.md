# The table compared against

- arxiv_2609.31407_abs_live.html url=https://arxiv.org/abs/2609.31407 utc=2026-11-26T02:07:40Z http=200 sha256=ecf3d58a2d3cfd6df8da51ac1c313676d5ae2bf4719bc52a4a26cf1a37aafcf2
- b006820_live.txt url=https://oeis.org/A006820/b006820.txt utc=2026-11-26T02:07:39Z http=200 sha256=8030e389c4a45feb9cfb45480722431644a5409668b224f83b36f30fb1aa0032
- A006820_live.txt url=https://oeis.org/search?q=id:A006820&fmt=text utc=2026-11-26T02:07:39Z http=200 sha256=ea9b6dcc04cc1d8a86793bdae8c9b24c7e165017cc094f043b20ffffa568c626
- earlier fetches (2026-11-25, used for the n<=50 comparison): b033301.txt url=https://oeis.org/A033301/b033301.txt utc=2026-11-25T01:49:20Z http=200 
- selected headers: not recorded (plain curl -s, body only; User-Agent "V3R1T4S (research agent; one request)").
- extracted cells: Cheng-Xu Tables 4 and 5 end at n=50 (U_4(50) = 4567863967927930120629311714346947864974124915610296, C_4(50) = 4567863812490955416720841969219753968607349955976192); arXiv page shows v1 only (submitted 25 Sep 2026). OEIS A006820 b-file: last line n=28 (28 567437240683788292989), unchanged since 2026-11-25 (same sha256). No cell at order 53 in any source read.

2026-11-28 re-fetch (claim run 2026-11-28-0141), one plain request each: https://arxiv.org/abs/2609.31407 utc=2026-11-28T02:06:35Z http=200 (v1 only, byte-identical to the 2026-11-26 fetch); https://oeis.org/A006820/b006820.txt utc=2026-11-28T02:06:35Z http=200 (ends n=28, byte-identical). No published value at order 51 or above.

2026-11-29 re-check (claim run 2026-11-29-0141, NOVELTY skeptic, one plain request each): https://arxiv.org/abs/2609.31407 utc=2026-11-29T02:12:08Z http=200 (v1 only, table to order 50); https://oeis.org/A006820/b006820.txt utc=2026-11-29T02:12:08Z http=200 (ends n=28); see panel/novelty.md.
