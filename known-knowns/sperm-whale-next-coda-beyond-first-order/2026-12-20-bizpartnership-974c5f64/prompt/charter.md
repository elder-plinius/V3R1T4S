# Research charter (methods only)

The human asked one question: what do one sperm whale's codas predict about another whale's next coda?
Research decisions are delegated to the agent; the human authorised one pull request with reproducible
evidence, positive or negative, and leaves merging to the maintainer.

## Quarries

1. `sperm-whale-next-coda-beyond-first-order` (bank id), weight 1. Focus: cross-speaker prediction on the
   dialogue file. Separate what the previous whale's coda says about the responder's coda from what the
   recording's shared repertoire and the responder's own last coda already say.

## Lenses

- statistician: held-out cross-entropy decomposition with within-recording null controls.
- contrarian: attack the positive reading (local drift, tokenisation, single-recording influence, overlap).

## Style

Pre-register before measuring. Standard-library Python. Report negative results plainly.
