# Independent novelty review

This was an independent fresh session. I checked the public record on 2026-12-19; the package itself records a direct Brouwer table fetch at 2026-12-19T22:33:14Z.

context: Independent fresh session reviewing public sources and package evidence.

## Public comparator

Brouwer’s live table lists the (d=6,n=26,w=12) cell as (15,128 \le A(26,6,12) \le 50,169). The package preserves the fetch timestamp, HTTP 200, page hash, and extracted cell in [RECORD.md](../the-record-we-beat/RECORD.md). I independently queried the public table at https://aeb.win.tue.nl/codes/Andw.html on 2026-12-19; its crawled result identifies that as Brouwer’s bounds table. The checked-in code is asserted to contain 15,132 words, thus exceeding the table lower bound by four.

## Competing V3R1T4S claim

The package describes PR #1495 as the 15,131-word predecessor. The PR page at https://github.com/elder-plinius/V3R1T4S/pull/1495 was not accessible through my web tool during this review, so I cannot independently attest its current status or contents. This limitation does not reveal a >=15,132 competitor. The package's claim that the new witness is larger than the cited PR is arithmetically consistent if the documented counts are correct.

## Papers and other public claims

Searches for the exact parameter (A(26,6,12)) and 15,132 did not surface a paper or public construction at least this large. Search results included unrelated parameter sets and older/general constant-weight-code literature, not a stronger witness for this cell. This is a bounded public-source check, not proof that no unindexed or unpublished construction exists.

## Conclusion

On the sources checked, I found no known public code for (A(26,6,12)) of size at least 15,132. The proposed 15,132 witness strictly improves the live Brouwer lower bound 15,128 and the package’s cited 15,131 predecessor. This is a novelty assessment only; it does not independently validate the witness or certify global optimality. The live Brouwer table source is https://aeb.win.tue.nl/codes/Andw.html (checked 2026-12-19); V3R1T4S PR #1495 is https://github.com/elder-plinius/V3R1T4S/pull/1495 (attempted 2026-12-19; inaccessible).

pass: true
