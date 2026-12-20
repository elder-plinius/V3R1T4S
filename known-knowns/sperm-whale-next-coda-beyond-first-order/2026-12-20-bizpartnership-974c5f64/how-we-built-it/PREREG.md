# Pre-registration (frozen Sun Dec 20 12:29:06 UTC 2026, before any model below was fitted on the real data)

## Question and hypothesis

Question (the human's): what does one sperm whale's coda predict about another whale's next coda?

H1 (response-specific matching). At a change of speaker, the coda of the whale that just called (A) carries
information about the responder's (B's) coda beyond (i) the repertoire this recording has used so far and (ii) B's
own most recent coda.

H0. Given the recording's repertoire so far and B's own last coda, A's adjacent coda adds nothing.

## Data, tokens, folds (the bank's, verbatim in target.md)

sperm-whale-dialogues.csv, sha256 1856c8bf915cc5ae6f928aaa2036cbbc6ad8840bb6e4f6a96aaeb96953215da2. Streams by REC,
ordered by TsTo, ties in file order. Token = (min(nClicks,10), duration bin), 5 equal-frequency bins cut on the
outer training folds (edges at the 20/40/60/80 % order statistics of the training durations, bin = number of edges
<= duration). Token space = 10 x 5 = 50 tokens. Folds: sorted distinct REC strings, i-th in fold i mod 5.

## Test positions

Scored codas of the bank (at least 2 earlier codas in the stream) whose whale label differs from the previous
coda's and whose whale already called earlier in the same stream. This selection uses the predicted coda's whale
label, so the result is a conditional analysis ("given that B answers"), NOT an entry for the bank criterion.

## Models (count tables trained on training folds only; inputs are earlier codas of the same stream only)

Components at position t: U = training unigram (add 0.5); C = cache of tokens at positions < t in the stream,
Dirichlet with base U and strength 1; S = table P(x | s), s = B's own last token, fitted on training test-positions,
add-1 with base U; O = table P(x | o), o = token of coda t-1 (A's), same fitting.
M_rep = mix(U,C); M_self = mix(U,C,S); M_other = mix(U,C,O); M_full = mix(U,C,S,O).
Mixture weights: EM (200 iterations, uniform start) on pooled inner-CV predictions (leave one training fold out,
components refit on the other three, outer bin edges kept); then components refit on all four training folds,
weights frozen, scored on the held-out fold.

## Statistic

Pooled cross-entropy in bits over all test positions of the 5 held-out folds.
Primary: G = CE(M_self) - CE(M_full). Also reported: CE(M_rep) - CE(M_other), CE(M_rep) - CE(M_self),
CE(M_other) - CE(M_full).
Interval: paired bootstrap over REC groups, 10,000 resamples, seed 20261220, percentile 95 %.

## Null design and disproof attempts

null_test: required
D1 (within-recording null, 400 controls, seeds 1..400): at every test position in every fold (training and
held-out), o is replaced by the token of a coda drawn uniformly from the same stream, from whales other than B,
excluding coda t-1; if none exists, from the stream excluding t-1 and t; if still none, o is kept (count reported).
The whole pipeline (bins, inner CV, EM, scoring) is rerun per control.
D2 (lag control): O_lag uses the token of the latest coda before t-1 from a whale other than B (U if none).
Delta = CE(mix(U,C,S,O_lag)) - CE(M_full), paired REC bootstrap as above.
D3 (informational): primary rerun with token = min(nClicks,10) only.
D4 (informational): share of the summed loss difference carried by the most influential REC, and G without it.
D5 (informational): G separately for overlapping responses (TsTo gap to coda t-1 shorter than its Duration) and
non-overlapping ones.

## Decision rule (fixed now)

SUPPORTED: G > 0, its 95 % interval excludes 0, G beats all 400 D1 controls, and Delta > 0 with interval excluding 0.
LOCAL DRIFT ONLY: the first three hold but Delta fails.
REFUTED (negative result): the interval for G includes 0, or G does not beat every D1 control.

## Baseline reproduction (kit step 3c)

There is no published value for G. As a check of streams, folds, bins and tokens, R1 (bank bigram, additive alpha
from {0.01,0.03,0.1,0.3,1} chosen leave-one-training-fold-out with the outer bin edges, fitted on all training
transitions, token space 50, loss summed over scored positions) is rebuilt and compared with 2.780154 bits/coda,
the value open PR #1189 reports under this recipe (issue #1188 lists 2.787390 and 2.794781 under other readings).
Tolerance 0.0005 bits. A miss is reported as unresolved, never retuned until it lands; G does not depend on R1.
