# Honesty gate: game-of-sloanes-complex-line-packings (4, 29)

gate_by: packaging run, after reading reproduce.md, novelty.md and criterion.md for this claim
gate_time_utc: 2026-11-18T00:33Z

status: CONFIRMED_SOLUTION
panel: reproduce pass: true; novelty pass: true; criterion pass: true
confirmed_scope: 29 unit vectors in C^4 (object/4x29_bmea.txt) with coherence mu = 0.57732982058695676154 (exact integer arithmetic with a 60-digit square root; mpmath at 40 or more digits), lower than the Game of Sloanes leaderboard Best Coherence 0.57733882 for (d, n) = (4, 29) by 9e-06; the row is not marked provably optimal, mu is above the listed lower bound 0.55136195, every coordinate is written with at least 16 significant digits, and mu was also at least 1e-7 below every packing for this cell in the open pull requests to the leaderboard repository other than our own pull request 20 (lowest: 0.5773373993891876 in pull request 18; open pull requests as read 2026-11-18T00:23:11Z).
conditions: the search used random starts and our own earlier packings only, never a posted leaderboard packing (HOW_WE_FOUND_IT.md); the same packing is in packing-records version 1.0.0 (2026-11-02) and in pull request 20 to the leaderboard repository (opened 2026-11-03, open and unmerged); the leaderboard repository has had no commit since 2026-04-28.
open_pull_requests_update: 2026-12-12: after our filing, leaderboard pull request 27 (kelvinfkr, opened 2026-12-06, https://github.com/gnikylime/GameofSloanes/pull/27) posted SubmittedPackings/4x29_kfr.txt (sha256 30e8ea404af52b82...) with coherence 0.57732629778022383594 by our exact recomputation, below mu; the open pull request comparison in confirmed_scope is the reading of 2026-11-18T00:23:11Z; the live leaderboard table, re-read 2026-12-12T15:37:53Z, still lists 0.57733882 for (4, 29), which mu beats.
