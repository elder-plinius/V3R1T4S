# Novelty review of C(79,24,7) ≤ 35,570

context: fresh subagent

**Novelty passes as checked on 2026-12-20.** The [live table](https://www.coveringrepository.com/systems.aspx?k=24&t=7&m=7) returned HTTP 403 at 07:44:08 UTC. The subsequent human check resolves the earlier pending verdict under [rule 5](https://github.com/elder-plinius/V3R1T4S/blob/main/kit/RULES.md). No automated retry occurred. I reviewed the screenshot transcription in `claim/table.md`, recorded at 07:53:04 UTC, which gives `79 24 07 07 37.577 10.629 Dan M`. The periods separate thousands. The upper bound of **37,577** matches Dan M's [history entry 117608](https://www.coveringrepository.com/history.aspx?id=117608) dated 2026-12-14. I recomputed the Schönheim bound of 10,629. The candidate has **35,570 blocks**, improving the listed upper bound by **2,007**. This verdict concerns the upper bound only.

## Independent comparison

I checked [Gordon's LJCR page](https://dmgordon.org/covering-designs/) and the [Zenodo v1.2.1 publication](https://zenodo.org/records/24119701) dated 2026-11-10. The page points to the dataset. The run's [JSON fetch](https://zenodo.org/records/24119701/files/coverdata.json?download=1) at 2026-12-20T07:46:11Z supplies **50,689** by A. West. I independently parsed the [older GitHub archive](https://github.com/dmgordo/LJCR/blob/459bcaf247bd8d34610d946b0465864f7d4dfa37/coverings/coverdata.json), finding **54,589** by M. Wang (2022-11-08 13:08:24, archive time).

I searched the period 2024-12-20 through 2026-12-20, including the latest six months. GitHub code queries for `C(79,24,7)`, its spaced form and `79_24_7` with “covering”, plus web and arXiv searches for the tuple, covering designs, upper bounds and lottery constructions, yielded no independent tie or improvement. Recent [6/49](https://arxiv.org/abs/2603.24170) and [C(12,6,4)](https://arxiv.org/abs/2607.23766) results concern other cells. Search indexes can miss unpublished or unindexed work.

I screened trees and release listings for 30 relevant GitHub repositories, including [release block-list manifests](https://github.com/twentydollarai/ai-covering-designs/releases/tag/v1.1.0) for 16 designs, plus [TheEslabonGroup](https://github.com/TheEslabonGroup/covering-designs) with (28,13,4) and (32,13,4). I checked asset names and manifests, without unpacking binary archives. The [concurrent archive](https://github.com/danielkim-research/covering-designs/blob/aaf4eb2ac0c9bfdeb30e6822c14be82d294f8ef3/SHA256SUMS) matches the candidate's SHA-256. It is the same work.

I found no matching claim in [TROPHY_CASE.md](https://github.com/elder-plinius/V3R1T4S/blob/main/TROPHY_CASE.md), [known-knowns](https://github.com/elder-plinius/V3R1T4S/tree/main/known-knowns/covering-designs-record) for (68,14,5), (40,16,7) and (29,5,3), or [open and closed PRs](https://github.com/elder-plinius/V3R1T4S/pulls?q=is%3Apr+covering) (six open and ten closed covering-designs-record titles).

## Simple implications

[Van Staden](https://github.com/WynandVStaden/covering-design-records/blob/9919be78ad91009d75e3f4af10c1e3c9117240ee/records/derived.md) lists 71,980 for (79,23,7) and 62,995 for (81,24,7). Padding or restriction gives weaker guarantees. The one-point extension with [Jacklinge12's (78,23,6)](https://github.com/Jacklinge12/covering-design-records/blob/efac93fa29447778ed72c4bfa76862f2772e3621/records.tsv) gives 45,436 + 7,226 = 52,662. Doubling the Zenodo (40,12,7) cover gives 67,976 blocks. No (80,25,8) entry was reported there for a point link. My scan of the older GitHub data using point links by average degree, uniform replication, restriction and padding found no improvement. Minimizing the two-part product sum over point splits and block allocations per intersection size in that archive gave 54,615 at 31+48. These tests cover specific constructions only.

pass: true
