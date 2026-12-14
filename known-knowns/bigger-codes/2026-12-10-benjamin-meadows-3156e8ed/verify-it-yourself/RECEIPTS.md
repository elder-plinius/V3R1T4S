# Receipts

Output of `sh verify-it-yourself/run_checks.sh`, run from the package folder on 2026-12-11 (Python 3 standard library):

```
== exact check of the code against the table cell
file sha256 3156e8eddd55c515469a2bb3b9ad8d7121512b3ab5ad1abe43f1d3cc80bd1df7
n = 26, d = 6, w = 11, words read: 12726
pairs checked: 80969175 (all of them)
distance distribution: 6:986443 8:4583096 10:14693808 12:24434478 14:21980798 16:11126108 18:2805886 20:344860 22:13698
minimum distance: 6
table lower bound 12724, upper bound 42017, size 12726: margin over the lower bound 2
PASS
== planted bugs (each must be rejected)
planted bug: pair moved too close (word 1: 1 moved from position 1 to 3) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: changed weight (word 1, position 3, 0 -> 1) -> checker exit 1, last line FAIL (rejected, as required)
planted bug: duplicated word (word 1 written over the last word) -> checker exit 1, last line FAIL (rejected, as required)
PASS
PASS
```

Output of the rebuild of stage 3 (how-we-built-it/logs/rebuild-run.log, made on 2026-12-09 and 2026-12-10 by how-we-built-it/logs/replay-script.sh, which runs the same commands as how-we-built-it/rebuild.sh without its sha256 check of the start file; Linux x86-64, g++ 14.2.0):

```
start M 12717 ball 5941 blocker hash
round 100 M 12717 R 1361 K 6090 best 12717 pattern
round 200 M 12717 R 1044 K 3465 best 12717 pattern
round 300 M 12717 R 792 K 9581 best 12717 ball
round 400 M 12717 R 877 K 8931 best 12717 ball
round 500 M 12717 R 781 K 9462 best 12717 ball
round 600 M 12717 R 785 K 9473 best 12717 ball
round 700 M 12717 R 909 K 9153 best 12717 ball
round 800 M 12717 R 483 K 826 best 12717 pattern
IMPROVE round 836 M 12718
round 900 M 12718 R 1332 K 6437 best 12718 pattern
round 1000 M 12718 R 868 K 8910 best 12718 ball
round 1100 M 12718 R 576 K 1031 best 12718 pattern
round 1200 M 12718 R 809 K 9764 best 12718 ball
round 1300 M 12718 R 856 K 8764 best 12718 ball
round 1400 M 12718 R 809 K 9947 best 12718 ball
round 1500 M 12718 R 847 K 2103 best 12718 pattern
IMPROVE round 1547 M 12719
round 1600 M 12719 R 913 K 8937 best 12719 ball
round 1700 M 12719 R 490 K 815 best 12719 pattern
round 1800 M 12719 R 785 K 9371 best 12719 ball
round 1900 M 12719 R 567 K 1053 best 12719 pattern
round 2000 M 12719 R 580 K 1074 best 12719 pattern
round 2100 M 12719 R 793 K 9695 best 12719 ball
round 2200 M 12719 R 381 K 754 best 12719 pattern
round 2300 M 12719 R 833 K 1981 best 12719 pattern
round 2400 M 12719 R 795 K 10027 best 12719 ball
round 2500 M 12719 R 544 K 988 best 12719 pattern
round 2600 M 12719 R 576 K 1108 best 12719 pattern
round 2700 M 12719 R 872 K 8938 best 12719 ball
round 2800 M 12719 R 897 K 9543 best 12719 ball
round 2900 M 12719 R 910 K 8898 best 12719 ball
round 3000 M 12719 R 1072 K 3850 best 12719 pattern
round 3100 M 12719 R 872 K 8972 best 12719 ball
round 3200 M 12719 R 868 K 8794 best 12719 ball
round 3300 M 12719 R 889 K 8862 best 12719 ball
round 3400 M 12719 R 845 K 2309 best 12719 pattern
round 3500 M 12719 R 481 K 783 best 12719 pattern
IMPROVE round 3541 M 12720
round 3600 M 12720 R 958 K 1496 best 12720 pattern
IMPROVE round 3615 M 12721
round 3700 M 12721 R 936 K 9206 best 12721 ball
round 3800 M 12721 R 935 K 9156 best 12721 ball
round 3900 M 12721 R 836 K 1957 best 12721 pattern
round 4000 M 12721 R 444 K 941 best 12721 pattern
round 4100 M 12721 R 822 K 2026 best 12721 pattern
round 4200 M 12721 R 1045 K 6227 best 12721 pattern
round 4300 M 12721 R 930 K 9075 best 12721 ball
round 4400 M 12721 R 829 K 2020 best 12721 pattern
round 4500 M 12721 R 921 K 9339 best 12721 ball
round 4600 M 12721 R 938 K 9315 best 12721 ball
IMPROVE round 4651 M 12722
round 4700 M 12722 R 926 K 9308 best 12722 ball
round 4800 M 12722 R 928 K 8976 best 12722 ball
round 4900 M 12722 R 783 K 9731 best 12722 ball
round 5000 M 12722 R 832 K 1966 best 12722 pattern
round 5100 M 12722 R 931 K 9137 best 12722 ball
round 5200 M 12722 R 896 K 9372 best 12722 ball
round 5300 M 12722 R 791 K 9394 best 12722 ball
round 5400 M 12722 R 933 K 9141 best 12722 ball
round 5500 M 12722 R 929 K 9061 best 12722 ball
round 5600 M 12722 R 1043 K 6265 best 12722 pattern
round 5700 M 12722 R 589 K 1094 best 12722 pattern
round 5800 M 12722 R 874 K 8774 best 12722 ball
round 5900 M 12722 R 831 K 2246 best 12722 pattern
IMPROVE round 5909 M 12723
round 6000 M 12723 R 821 K 2297 best 12723 pattern
round 6100 M 12723 R 1122 K 3876 best 12723 pattern
round 6200 M 12723 R 578 K 1053 best 12723 pattern
round 6300 M 12723 R 1346 K 6607 best 12723 pattern
round 6400 M 12723 R 831 K 2004 best 12723 pattern
round 6500 M 12723 R 934 K 9130 best 12723 ball
round 6600 M 12723 R 911 K 9085 best 12723 ball
round 6700 M 12723 R 952 K 9486 best 12723 ball
IMPROVE round 6783 M 12724
round 6800 M 12724 R 939 K 9144 best 12724 ball
round 6900 M 12724 R 931 K 9231 best 12724 ball
round 7000 M 12724 R 448 K 1037 best 12724 pattern
round 7100 M 12724 R 931 K 9341 best 12724 ball
round 7200 M 12724 R 933 K 9197 best 12724 ball
round 7300 M 12724 R 920 K 8950 best 12724 ball
round 7400 M 12724 R 829 K 2062 best 12724 pattern
round 7500 M 12724 R 567 K 1075 best 12724 pattern
round 7600 M 12724 R 488 K 776 best 12724 pattern
IMPROVE round 7670 M 12725
round 7700 M 12725 R 476 K 778 best 12725 pattern
round 7800 M 12725 R 1042 K 6236 best 12725 pattern
round 7900 M 12725 R 476 K 736 best 12725 pattern
round 8000 M 12725 R 930 K 1673 best 12725 pattern
round 8100 M 12725 R 823 K 10392 best 12725 ball
round 8200 M 12725 R 1122 K 3963 best 12725 pattern
round 8300 M 12725 R 863 K 8953 best 12725 ball
round 8400 M 12725 R 924 K 9084 best 12725 ball
round 8500 M 12725 R 562 K 975 best 12725 pattern
round 8600 M 12725 R 1036 K 3401 best 12725 pattern
round 8700 M 12725 R 1066 K 3321 best 12725 pattern
round 8800 M 12725 R 1373 K 6249 best 12725 pattern
round 8900 M 12725 R 1125 K 3725 best 12725 pattern
round 9000 M 12725 R 1259 K 2255 best 12725 pattern
round 9100 M 12725 R 941 K 9210 best 12725 ball
round 9200 M 12725 R 563 K 1017 best 12725 pattern
round 9300 M 12725 R 925 K 9135 best 12725 ball
round 9400 M 12725 R 929 K 9004 best 12725 ball
round 9500 M 12725 R 930 K 9152 best 12725 ball
round 9600 M 12725 R 1136 K 3872 best 12725 pattern
round 9700 M 12725 R 928 K 9119 best 12725 ball
IMPROVE round 9751 M 12726
RESULT start 12717 best 12726 rounds 9751
0m0.000000s 0m0.000000s
828m39.010000s 2m31.830000s
equals the object, byte for byte
PASS
```
