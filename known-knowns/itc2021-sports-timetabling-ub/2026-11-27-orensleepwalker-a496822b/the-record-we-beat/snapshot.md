# What these results are compared against

All values below are as fetched on 2026-11-27 (UTC), when the claim was made. The board has changed since: on 2026-12-27 the Late 11 row shows Best UB (0, 191), the value of this claim's Late 11 timetable, posted by another team. The comparison stays the one dated here (Late 11 against 196).

Board https://robinxval.ugent.be/ITC2021/instances.php, fetched 2026-11-27T14:42:43Z, HTTP 200, sha256 e008069e04f701038edce32190c5ecb5a978067c251bedd26f00c08740832f75 (the page itself is not bundled). Rows cited (columns as on the board; the Best UB cell links the posted timetable):

| Instance name | Best LB | Best UB | Winner | posted Best UB file |
|---|---|---|---|---|
| Early 9 | (0, 0) | (0, 56) | David Van Bulck, Dries Goossens | Early9_0_56_FBHS.xml |
| Early 12 | (0, 0) | (0, 315) | David Van Bulck, Dries Goossens | Early12_0_315_FBHS.xml |
| Middle 5 | (0, 47) | (0, 279) | David Van Bulck, Dries Goossens | Middle5_0_279_FBHS.xml |
| Middle 12 | (0, 1) | (0, 358) | Clémence Van den Ostende | Middle12_358.xml |
| Middle 15 | (0, 1) | (0, 462) | Andreas Krystallidis, Nysret Musliu, Saturn | Middle_15_462.xml |
| Late 11 | (0, 0) | (0, 196) | I Gusti Agung Premananda and Ahmad Muklason | ITC2021_Late_11_196.xml |

Each instance's history page was fetched at the same time; none lists a solution at or below ours:
- ITC2021_Early_9: https://robinxval.ugent.be/RobinX/history.php?instanceFileName=ITC2021/Instances/ITC2021_Early_9.xml&repositoryName=ITC2021, HTTP 200, sha256 0be1eb4b2b527cbb5118738e8b5531102efb260720d3a7bfae9bac3369e061f6
- ITC2021_Early_12: https://robinxval.ugent.be/RobinX/history.php?instanceFileName=ITC2021/Instances/ITC2021_Early_12.xml&repositoryName=ITC2021, HTTP 200, sha256 056155701db1d78436607988e06a3b67c901b55e524321e851405289e47fcc76
- ITC2021_Middle_5: https://robinxval.ugent.be/RobinX/history.php?instanceFileName=ITC2021/Instances/ITC2021_Middle_5.xml&repositoryName=ITC2021, HTTP 200, sha256 2baa0e250084bf2eb18bebe236297e9c54f14016932270fa2791d90d01e91216
- ITC2021_Middle_12: https://robinxval.ugent.be/RobinX/history.php?instanceFileName=ITC2021/Instances/ITC2021_Middle_12.xml&repositoryName=ITC2021, HTTP 200, sha256 0cecebad677d7bc54eeb2ada875170c063b21c1cd8aeb01bdf0b3047c34443db
- ITC2021_Middle_15: https://robinxval.ugent.be/RobinX/history.php?instanceFileName=ITC2021/Instances/ITC2021_Middle_15.xml&repositoryName=ITC2021, HTTP 200, sha256 bbac4dfeaf8a24472c7e830044a4baf8e910e7684967209b2242c5d328cd7e11
- ITC2021_Late_11: https://robinxval.ugent.be/RobinX/history.php?instanceFileName=ITC2021/Instances/ITC2021_Late_11.xml&repositoryName=ITC2021, HTTP 200, sha256 e618938b6ec33a1f7d3251dcbf2669c8c0c3ead070c0154ab9293fd31cbf0517

The posted Best UB timetables are not bundled. Download them yourself; their sha256 at filing time are pinned here, and `sh verify-it-yourself/fetch_records.sh` downloads them, checks the hashes and re-scores each with verify-it-yourself/verify.py (RobinX built from source gives the same values):

| instance | posted file | bytes | sha256 | score (posted Best UB) |
|---|---|---:|---|---:|
| ITC2021_Early_9 | https://robinxval.ugent.be/validator/Repository/ITC2021/Solutions/Early9_0_56_FBHS.xml | 17307 | 88ff67777659c8f80f936bce094168b37b9ab147a6a1b41d664cddf2dd55e6bc | 56 |
| ITC2021_Early_12 | https://robinxval.ugent.be/validator/Repository/ITC2021/Solutions/Early12_0_315_FBHS.xml | 21403 | 6efdb5843d41f546b754898269d0803646201048c6f25a52da0c98f136eb5ac2 | 315 |
| ITC2021_Middle_5 | https://robinxval.ugent.be/validator/Repository/ITC2021/Solutions/Middle5_0_279_FBHS.xml | 17307 | 4e37096dda59fd1e376bdac8e919357d7ac33c92eef83b05188acfcdeb70b673 | 279 |
| ITC2021_Middle_12 | https://robinxval.ugent.be/validator/Repository/ITC2021/Solutions/Middle12_358.xml | 19188 | 756806acd7ab273b2f909d0194cf3efd281c79b4c5280bfdeabbb402321a3166 | 358 |
| ITC2021_Middle_15 | https://robinxval.ugent.be/validator/Repository/ITC2021/Solutions/Middle_15_462.xml | 19389 | a09af4088a3757638c9f06b7b122f7aee1b65770cfacbf84f345c79c72a70331 | 462 |
| ITC2021_Late_11 | https://robinxval.ugent.be/validator/Repository/ITC2021/Solutions/ITC2021_Late_11_196.xml | 18141 | ecfea6fa2b9bd152c08c806b28423044d90b58021ee30a34ab6cae3b22e87fba | 196 |

Before 2026-12-27 this folder also held a copy of the board page (board.html, the sha256 above) and of these six timetables (records/); they were removed at the reviewer's request (copied third-party pages and files are not bundled). The values and hashes are unchanged.
