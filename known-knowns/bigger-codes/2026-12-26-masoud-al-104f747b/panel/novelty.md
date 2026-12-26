context: fresh independent agent (novelty)

On 2026-12-26 at 04:41:51 UTC I fetched https://aeb.win.tue.nl/codes/Andw.html once. The A(26,6,12) cell reads “15754” (Smi) to “50169” (S). The proposed 15,773 exceeds the lower bound by 19. Complementation identifies weight 14 with weight 12.

I searched the preceding 24 months for both parameter triples, binary constant-weight lower bounds and Smith's value, including arXiv and GitHub results. I checked TROPHY_CASE.md, known-knowns/, [open and closed PRs](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+constant+weight), the DenysPiven/constant-weight-codes tree and GitHub releases for that project, masoud-al/constant-weight-codes and elder-plinius/V3R1T4S. I found no matching or larger result. PRs #1495 and #1518 claim 15,131 and 15,132.

I counted the eligible words at each of 27 coordinates of Brouwer's [weight 12](https://aeb.win.tue.nl/codes/cwc/d6/a27.6.12.24921H) and [weight 13](https://aeb.win.tue.nl/codes/cwc/d6/a27.6.13.28134H) codes. The best zero and one shortenings respectively give 13,845 and 13,546. Padding the length-25 codes in PRs #1567 and #1379 gives only 8,867 and 9,915. Deleting a different one from each weight-13 word at length 26 can reduce distance to four, so #1383 does not directly propagate.

I compared the [Smith seed](https://aeb.win.tue.nl/codes/cwc/d6/a26.6.12.15754H) from the run input (SHA-256 15dc6fd2adb2644703372d0497954d74cde5602d77dba7ebba5cd9b9cd9e61db) with object/code.txt. They share 15,077 words. The search removed 677 and added 696. Initial greedy filling left the seed at 15,754 according to the log. The gain requires changing the discrete packing and exceeds what deletion, relabelling or symmetry alone can give.

pass: true
