# Gate

status: CONFIRMED_SOLUTION
confirmed_scope: A simple graph on 23 vertices with 33 edges, with an explicit five-round telephone-model broadcast schedule from each of its 23 vertices, giving B(23) <= 33, strictly below the best published upper bound 34; with the published lower bound B(23) >= 33 (Lü and Zhang 2000) this gives B(23) = 33.
target: minimum-broadcast-graphs-23-25
cell: B(23)
gate_time_utc: 2026-12-15T18:48:39Z
panel: reproduce pass: true; novelty pass: true; criterion pass: true (three fresh subagents, each with its own code)
honesty: only B(23) <= 33 is claimed; the lower bound is attributed to Lü and Zhang (2000); the object was found by a SAT solver and is not a composition; the work was done by AI systems at the request of the person behind the pseudonym tenxnet
post_panel_edits: object unchanged; verify-it-yourself checkers now also reject boolean labels, non-integer call labels and duplicate JSON keys (reproduce panel finding); COMMANDS.md now gives the 180 s limit of the successful run and Python 3.11 (criterion panel findings); README credits Mahéo and Saclé as the likely source of the previous bound 34 and adds one sentence on compositions (criterion and novelty panel suggestions); record.md notes the panel's claim-day re-fetch of the thesis (criterion panel suggestions); RECEIPTS.md regenerated; credit name changed from 'anonymous' to the pseudonym 'tenxnet' (submission-id and README credits updated); README credits add the acknowledgment for the ChatGPT for Academic Researchers program (requested by the claimant after the panel)
redactions: absolute local paths in the panel files were replaced by '.' (package root) or '(local scratch path)'; no other edits to panel files
