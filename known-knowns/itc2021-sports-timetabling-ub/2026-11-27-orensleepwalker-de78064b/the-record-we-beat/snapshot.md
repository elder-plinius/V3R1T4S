# What these bounds are compared against

All values below are as fetched on 2026-11-27 (UTC), when the claim was made.

Board https://robinxval.ugent.be/ITC2021/instances.php, fetched 2026-11-27T14:48:34Z, HTTP 200, sha256 e008069e04f701038edce32190c5ecb5a978067c251bedd26f00c08740832f75 (the page itself is not bundled). Rows cited (columns as on the board):

| Instance name | Best LB | Best UB | Winner | posted Best UB file |
|---|---|---|---|---|
| Early 14 | (0, 1) | (0, 4) | Team Gionar | Early_14_comp_best.xml |
| Early 9 | (0, 0) | (0, 56) | David Van Bulck, Dries Goossens | Early9_0_56_FBHS.xml |
| Middle 6 | (0, 24) | (0, 1090) | Andreas Krystallidis, Nysret Musliu, Saturn | Middle_6_1090.xml |
| Middle 9 | (0, 0) | (0, 415) | David Van Bulck, Dries Goossens | Middle9_0_415_FBHS.xml |
| Late 9 | (0, 3) | (0, 498) | David Van Bulck, Dries Goossens | Late9_0_498_FBHS.xml |

Each instance's history page (bounds table) was fetched at the same time; highest posted bounds Early 14 1, Early 9 0, Middle 6 24, Middle 9 0, Late 9 3:
- ITC2021_Early_14: https://robinxval.ugent.be/RobinX/history.php?instanceFileName=ITC2021/Instances/ITC2021_Early_14.xml&repositoryName=ITC2021, HTTP 200, sha256 0b993e9e663e8b4db2b332f6d84a4f3a0959c6a006aa452f9215b897a766237a
- ITC2021_Early_9: https://robinxval.ugent.be/RobinX/history.php?instanceFileName=ITC2021/Instances/ITC2021_Early_9.xml&repositoryName=ITC2021, HTTP 200, sha256 0be1eb4b2b527cbb5118738e8b5531102efb260720d3a7bfae9bac3369e061f6
- ITC2021_Middle_6: https://robinxval.ugent.be/RobinX/history.php?instanceFileName=ITC2021/Instances/ITC2021_Middle_6.xml&repositoryName=ITC2021, HTTP 200, sha256 ec19f942aa447004322e8af3ef88903a4471c5c00ad61ffbb32eee333c046327
- ITC2021_Middle_9: https://robinxval.ugent.be/RobinX/history.php?instanceFileName=ITC2021/Instances/ITC2021_Middle_9.xml&repositoryName=ITC2021, HTTP 200, sha256 0ad1e2358ae62b098168f2969c0a2fdd3a4aede35da957488513aff85c52fbe0
- ITC2021_Late_9: https://robinxval.ugent.be/RobinX/history.php?instanceFileName=ITC2021/Instances/ITC2021_Late_9.xml&repositoryName=ITC2021, HTTP 200, sha256 1cac5c3eeb2fa00c33e0934a0319520b90bc2fa1ae8013ba36a41c7838701ee0

Not posted on the board but published as bound files in the RobinX repository (Team MODAL): Middle 6 39, Late 9 5.

Early 14: the posted Best UB timetable is Team Gionar's, which this claim's bound of 4 shows to be optimal. It is not bundled. Download it yourself; its sha256 at filing time is pinned here, and `sh verify-it-yourself/fetch_records.sh` downloads it, checks the hash and re-scores it with verify-it-yourself/verify_timetable.py:

| instance | posted file | bytes | sha256 | score (posted Best UB) |
|---|---|---:|---|---:|
| ITC2021_Early_14 | https://robinxval.ugent.be/validator/Repository/ITC2021/Solutions/Early_14_comp_best.xml | 22353 | 7244de2e97e74fe76b864e230d0be755506fc7cd8c813f78698e08a1e8916e5a | 4 |

Scores at filing time: RobinX built from source, Objective 0 (hard) and 4 (soft); verify_timetable.py, valid compact double round robin, hard violations 0, penalty 4 (venue 4 + opponent 0; CA1 4).

Before 2026-12-27 this folder also held a copy of the board page (board.html, the sha256 above) and of that timetable with its scores (early14-optimal-timetable/); they were removed at the reviewer's request (copied third-party pages and files are not bundled). The values and hashes are unchanged.
