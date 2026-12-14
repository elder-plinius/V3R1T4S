## What

The bundled audited finite-state encoding and checked LRAT certificate prove that K_16 admits no edge decomposition into twelve copies of n6/G189, with edges {01,03,04,05,13,14,15,23,24,25}.

This is partial win p2 for graph-design-spectra-possible-exceptions: a complete audited finite-state encoding and an actual LRAT refutation, for one graph and one host order.

## Check it yourself

From this directory: `sh verify-it-yourself/run_checks.sh`. Expected last line: `PASS`. Standard-library Python3 with assertions enabled. The clean-copy verification took 38.989 seconds under the recorded one-CPU,512MiB bounds. The command checks all cubic models, every H/L branch and signature, every initial clause and every LRAT addition. No network, downloaded code or external graph census is needed.

## Compared to

Forbes and Griggs, Table1 and Theorem1.1, leave order16 for n6=G189 as a possible exception. Primary record: https://arxiv.org/abs/2004.08963 . Archived fetch: 2026-12-02T13:07:28.364714+00:00; HTTP200; SHA256fc7e027b23a6bd8568e988fe0f96f9f4e8394d3e76c0f463b26a2a1cfb3ed28f. The fresh NOVELTY report records its independent primary-record, author-list, recent-literature/code/release and competing-PR checks, including their limitations.

## Not claimed

No construction, result for another graph or host order, global graph-design classification, or maintainer acceptance is claimed. The supplied CNF is a fully audited finite-state encoding rather than a direct graph-row-variable encoding; the complete semantic audits establish its connection to the literal graph. The original frozen candidate metadata inside object/ remains unchanged and records its pre-review status; the scientific verdict is in panel/.

## Credits

Public credit: KSchonberg. A.D.Forbes and T.S.Griggs provide the graph identity and possible-exception theorem in [Designs for graphs with six vertices and ten edges II](https://arxiv.org/abs/2004.08963). The [Bryant-McCourt G-designs site](http://g-designs.smp.uq.edu.au/) was also checked; its older six-vertex page has no n6 row and is not used as positive current n6 status. Research/software used Codex assistance; three genuinely fresh Codex contexts separately assessed reproduction, novelty and the literal criterion. Their reports are included unchanged. Code: AGPL-3.0; authored mathematical data/text: CC-BY-4.0, as the included licenses specify. No third-party body/dataset is redistributed.
