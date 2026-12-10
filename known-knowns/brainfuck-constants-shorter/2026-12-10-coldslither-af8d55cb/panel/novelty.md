context: subagent

# Novelty skeptic verdict: step-unbounded optimality for the 22 bars 1..11

Read only the claim folder. Local files below are named by paths relative to the claim folder.

## 1. One-shot fetches (honest, no retries)

Each URL fetched exactly once, in a single pass, with no retry flag and no re-fetch. Bodies saved once; all inspection done locally from those saved bytes.

| URL | HTTP status | page value | time (UTC) |
| --- | --- | --- | --- |
| https://esolangs.org/wiki/Brainfuck_constants | 200 | 136940 bytes; sha256 d78c05da7dbb20b80f70cceea943fdd429372ae6abfbb3fe810cc29471db0dd4. Key text: "The shortest known Brainfuck code sequences are listed for each constant" and "there is, as of yet, no known efficient algorithm for picking optimally". No "proof", "5000", "Crunchfuck" or "exhaustive" hits. Page makes no proven-minimality claim. | 2026-12-10T21:38:54Z (curl time_total 0.707602s) |
| https://esolangs.org/wiki/Brainfuck_constants/Crunchfuck | 200 | 46492 bytes; sha256 7be8e1c52b134436110ff788a4a17fdca5da708ddae8804c1f432ca4acf7e5fe. Key text: "These are the shortest (in length, cells and steps) results under 5000 steps."; "DO NOT CHANGE THE MAX_STEPS ... The goal is to find programs that run in 5000 cycles."; "If the maximum steps is increased to 1000000 these additional strings are found." | 2026-12-10T21:38:54Z (curl time_total 0.583897s) |

The Brainfuck_constants body is byte-identical to the cached copy inputs/constants.html in the claim folder, consistent with a single honest fetch of the live page. Both returned 200; no retries.

## 2. Decisive comparison

Claim (CLAIM.md, objects/ties_step_unbounded.tsv): for 22 constants with bar 1 to 11, no canonical wrapping 8-bit Brainfuck program shorter than the bar halts with that value at ANY step count, and a program of exactly the bar length does halt. Step-unbounded minimality. To beat a bar of at most 11 a program has length at most 10; the claim decides that whole space via inputs/enum_sound.c and inputs/exact_t.c: inputs/L10.txt reports programs 2067601, halt 815209, cap 10, left_unavail 0, and the 10 cap hitters in inputs/cap_L10.txt are decided as LOOP in inputs/cap_L10_decided.txt (no HALT, no UNRES), by exact cycle detection at a 50,000,000-step cap. inputs/L11.txt is the corresponding length-11 run used for the bar-11 witnesses.

Published Crunchfuck result: minimality is explicitly bounded, "the shortest (in length, cells and steps) results under 5000 steps". The program section says "DO NOT CHANGE THE MAX_STEPS ... The goal is to find programs that run in 5000 cycles", i.e. MAX_STEPS is a hard step cutoff, not a halting decision. The page itself proves the bound is load-bearing: "If the maximum steps is increased to 1000000 these additional strings are found", followed by 30 more strings with step counts up to 18550 (e.g. "016 >+[>-[-<]>>]> (13, 8, 7624) wrapping"), so the 5000-step table is incomplete at higher step counts.

The task's specific escape hatch, "for example if crunchfuck-5.c decides non-halting programs rather than using a 5000-step cutoff", was checked directly as part of the code search. The published source at https://raw.githubusercontent.com/rdebath/crunchingbrains/master/src/crunchfuck-5.c (HTTP 200, 8102 bytes) contains:

- `static int max_steps = 5000;`
- in `interpret()`: `if(steps > max_steps) { // fprintf(stderr, "Longrunner: %s\n", program); return; }` followed by `steps++;`

That is a plain cutoff: programs over the cap are silently discarded (debug label commented out), not decided. There is no state hashing, no cycle or repeat detection anywhere in the file. So crunchfuck-5.c does not decide non-halting programs; it uses exactly a 5000-step cutoff. A shorter program needing more than 5000 steps would be invisible to the published enumeration but is excluded by the claim.

Verdict on step 2: the claim's step-unbounded statement is STRICTLY STRONGER than the published Crunchfuck enumeration, and the published enumeration does NOT already establish it. Not a tie, and not a wording difference.

## 3. Step-unbounded optimality proof in the last 24 months; page's own proof claim

The page itself claims no proof. The main page says "The shortest known ..." and "there is, as of yet, no known efficient algorithm for picking optimally", explicitly disclaiming optimality. The Crunchfuck page makes only the step-bounded "shortest ... under 5000 steps" claim and instructs users not to change MAX_STEPS; its program section has no "proof", "prove" or "optimal" language. Page last edited 20 May 2024, outside the 24-month window.

Search of roughly 2024-12 to 2026-12 in literature and code found no step-unbounded optimality proof for these constants:

- arXiv:2608.01575v2 "Measuring in-context algorithmic reasoning in language models against an exact Bayes-optimal reference" (23 Aug 2026) exhaustively enumerates 86 million valid programs of length <= 13 on a different Turing-complete machine F under a bounded Levin-Solomonoff prior to serve an exact posterior for few-shot reasoning. It concerns machine F and a bounded prior, not minimal-length optimality of wrapping 8-bit Brainfuck constants, and claims no step-unbounded halting decision for them.
- A 2026 paper on "Interestingness as an Inductive Heuristic for Future Compression" uses "If no state repeats within 100k steps, we consider the program non-halting": a cutoff heuristic, not an exact decision, about compression rather than constant optimality.
- Esolangs talk pages: the only "optimal in length" note ("I've also confirmed that the 2-cell solutions are optimal in length", Primo) is dated 17 May 2017, outside the window, concerns the 2-cell/3-cell non-wrapping method class, and is a talk-page assertion, not a step-unbounded proof over all canonical programs. Talk:Brainfuck_constants "Note on crunchfuck and more values" is a result list, not a proof.
- General web and code search (github topics, codegolf, cstheory, esolang derivatives, Wikipedia citing the constants page 24 December 2025, EsoLang-Bench and similar 2025-2026 arXiv items) surfaced no published proof of step-unbounded minimality for these constants.

Caveat: a bounded literature/code search cannot prove nonexistence across every repository. No candidate step-unbounded proof was found, and the only named counterexample to the "strictly stronger" conclusion (crunchfuck-5.c deciding non-halting) was checked directly and ruled out.

## 4. Verdict

The step-unbounded statement strictly beats everything published. The published Crunchfuck enumeration is capped at 5000 steps (and shows its own incompleteness at 1000000 steps), crunchfuck-5.c uses a plain `max_steps = 5000` cutoff with no cycle detection, and neither page nor the last 24 months of literature and code contains a step-unbounded optimality proof. This is not a tie, so the "a tie is not a record" rule does not force a false. Pass.

pass: true
