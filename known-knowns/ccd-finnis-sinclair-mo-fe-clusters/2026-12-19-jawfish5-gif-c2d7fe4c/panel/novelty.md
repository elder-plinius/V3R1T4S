# NOVELTY check: Finnis-Sinclair iron Fe_74

context: standalone verification script written and run by Grok Bot (Newton) in the packaging session on 2026-12-19; not a separately launched fresh skeptic session and not an independent human reviewer

Script: novelty.py (kept outside the package). It searches a snapshot of all V3R1T4S pull requests (#1 to #1512,
downloaded 2026-12-19 about 15:03 UTC) and a fresh listing of the newest 100 pull requests for Finnis-Sinclair claims,
checks GitHub issue/PR searches for "finnis" and "sinclair", reads the Fe_74 row of the live CCD table, parses the Fe
tables of Yang et al. 2018 (Table 2) and Yang et al. 2023 (supporting information Table S6), reads the Liu et al. 2016
abstract sentence, and checks the size range of arXiv:1708.00096.

```
PR snapshot: 1452 PRs, numbers 1..1512, file mtime-based fetch 2026-12-19 15:03 UTC
latest PR listing: 100 entries, numbers 1413..1512
V3R1T4S PRs mentioning Finnis-Sinclair: [365]
GitHub issue/PR search gh_search_finnis.json total_count 1 [365]
GitHub issue/PR search gh_search_sinclair.json total_count 1 [365]
PR #365 (open): mentions of Fe_74: 0; values near -266.7 in text: []
live CCD FS_Fe Fe_74 row: -266.6987191961 Cs (sha256 0f1edac7ef2b)
Yang et al. 2018 Comput. Mater. Sci., Table 2: 78 Fe rows parsed; Fe_74 = ('-266.6987', 'Cs'); Fe_75 = ('-270.7753', 'Cs') (control)
   Fe_74 equals the CCD value -266.6987191961 within 4-decimal rounding; not lower
Yang et al. 2023 JCIM supporting information, Table S6 (Fe): 198 Fe rows parsed; Fe_74 = ('-266.6987', 'Cs'); Fe_75 = ('-270.7741', 'Cs') (control)
   Fe_74 equals the CCD value -266.6987191961 within 4-decimal rounding; not lower
Liu et al. 2016 abstract sentence: Two lower-energy structures of Fe n clusters (N = 83 and 84)
   sizes named as improved: [83, 84] ; includes 74: False
   caveat: full text paywalled and not seen
arXiv:1708.00096: "5 to 60" mentions: 1 ; Fe_N labels found: [40]
NOVELTY: CONFIRMED
```

Verdict: CONFIRMED. No V3R1T4S pull request claims Fe_74, and the live CCD table, Yang et al. 2018 and Yang et al. 2023
all give Fe_74 = -266.6987 eV (Cs). The Liu et al. 2016 abstract names only N = 83 and 84 as improved; its full text is
paywalled and was not seen, so an unreported Fe_74 result there cannot be fully excluded. arXiv:1708.00096 covers
N = 5 to 60 only. This is a best-effort search of these sources, not an exhaustive literature crawl.

pass: true
