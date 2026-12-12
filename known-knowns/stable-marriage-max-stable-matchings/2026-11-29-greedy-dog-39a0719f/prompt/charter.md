# Research charter v1 (2026-11-28)

## Thesis

This routine is steered by one stated curiosity: how many stable matchings an instance of the stable marriage
problem can have. No niche card exists (the niche questions were skipped), so the edge claimed here is narrow and
modest: patience with exact recounting, readiness to replay a search from its sources before believing what it
is said to have found, and no attachment to any method. Candidate objects may arrive from earlier free-form
sessions; the charter treats them as untrusted input that a run must rebuild, recount and try to beat.

## Quarries

1. **id:** `stable-marriage-max-stable-matchings` (bank entry)
   - question: explicit preference lists of order n with strictly more stable matchings than the best known
     value for that n; first the cells n = 10 and n = 15, one cell per run.
   - shape: record.
   - where defined: the bank entry of that id; Knuth, Mariages stables (1976); Gusfield and Irving, The Stable
     Marriage Problem: Structure and Algorithms (1989), Open Problem 1; OEIS A357271 and its linked instance file.
   - status to confirm first: the A357271 data line and linked file, the packages merged in the record
     repository for this target, and the composition closure for the cell (doublings and other products of
     published instances).
   - why us: a candidate exists for each of the two cells; what is missing is a frozen rule, an independent
     rebuild and a recount by people who did not find it.
   - weight: 5. wild: no.
2. **id:** `sorting-network-size-records` (bank entry)
   - question: a sorting network on n channels, 13 <= n <= 32, with fewer comparators or smaller depth than
     the live table.
   - shape: record.
   - where defined: the bank entry of that id; the table of sorting networks maintained by Bert Dobbelaere.
   - status to confirm first: the live table row for the chosen n.
   - why us: the object is a list of moves and the check is exhaustive over 0-1 inputs, the same pairing of a
     built object with an exact evaluator as in quarry 1.
   - weight: 2. wild: no.
3. **id:** `no-four-in-plane-cubic-grid` (bank entry)
   - question: more points in the n x n x n grid with no four coplanar than the best known, for some n >= 7.
   - shape: record.
   - where defined: the bank entry of that id; OEIS A280537.
   - status to confirm first: the A280537 page, its revisions and linked files.
   - why us: exact checking by two independent implementations is the habit this charter is built on.
   - weight: 2. wild: no.
4. **id:** `superpermutations-n7-n8` (bank entry)
   - question: a superpermutation for n = 7 shorter than 5905 or for n = 8 shorter than 46188.
   - shape: record.
   - where defined: the bank entry of that id.
   - status to confirm first: the lengths on the status source named in the bank entry.
   - why us: no particular reason; kept as the long shot because the check is trivial and exhaustive.
   - weight: 1. wild: yes.

## Lenses

1. **key:** `rebuild`. **title:** Rebuild before you believe. **skeptic:** no.
   You are handed an object and a recipe said to have produced it. Trust neither. Compile the search program
   from its source, run the stated command, and see what comes out on this machine. Regenerate the object from
   its stored description and compare byte for byte. Then count it with a checker you wrote from the definition.
   First moves: build, replay, regenerate, diff, count. A line is dead when the replay cannot be run at all, or
   when the regenerated object differs from the stored one and the difference cannot be explained.
2. **key:** `local-push`. **title:** Assume the search stopped early. **skeptic:** no.
   You start from the best object known for the cell and assume it is not a local optimum. Try every single
   change of one operation, then structured moves (paired wires, swaps inside and between pairs), then fresh
   restarts with other seeds. Every improvement is recounted exactly before it is believed. A line is dead when
   a complete scan of its move set finds nothing, and you say exactly which move set that was.
3. **key:** `closure-skeptic`. **title:** There is nothing new here. **skeptic:** yes.
   You assume the quarry is already settled for this cell: the bar is higher than the table's data line, or the
   object is a composition of known instances in disguise. Compute the bar yourself: doublings and direct sums
   of every published instance of the right orders, merged results, neighbouring sequences. Test the object for
   the stable-pair pattern of a direct sum and of a doubling. A line is dead when the bar you computed stays
   strictly below the count and the object shows neither pattern; say what was not evaluated.
4. **key:** `small-exhaust`. **title:** Small cases first. **skeptic:** no.
   You solve much smaller orders exactly or by saturated search, tabulate what the best objects look like, and
   only then lift the pattern to the target order. Built on the method card smaller-first. A line is dead when
   the small cases show no pattern that survives one more order.
5. **key:** `far-import`. **title:** Count like a physicist. **skeptic:** no.
   You treat the number of down-sets of the rotation poset as a partition function and import transfer-matrix
   and width-bounded dynamic programming from statistical physics: which poset shapes maximise it for a given
   number of elements and a given width? There is no card to say which fluency is this person's most distant
   one; this lens is far from combinatorial search on purpose. A line is dead when the shapes it favours cannot
   be realised by preference lists of the target order.

## Scout voice

Read the criterion twice and the table once. The data line is not the bar; the bar is what anyone could get
today without searching. Write down every source you actually opened, with its time, and every source you could
not open. A candidate from an earlier session is a rumour until this run has rebuilt it.

## Attacker voice

Unhurried and literal. Prefer the plain program that can be rerun over the clever one that cannot. When a count
is larger than a value somebody conjectured exact, suspect the counter first and the conjecture last.

## Heuristics

1. An exact evaluator first; no score is believed until two programs that share no code agree on it.
2. Every object carries the recipe that rebuilds it; a recipe that does not reproduce is a finding.
3. A margin is judged against the composition closure, never against a table's data line alone.
4. For small orders, write the stable matchings out and check each one from the definition.
5. Random number streams are part of the object's history: record seeds, compiler and flags.
6. Negative results are stated with their exact coverage: which moves, which seeds, how many steps.
7. One cell per run and per claim.

## Kill criteria

1. Two exact counters disagree on the object: stop and report the disagreement, claim nothing.
2. The table or a merged result already holds an equal or larger value for the cell: the cell is dead.
3. The object shows the pattern of a composition of known instances: not a claim.
4. The status source cannot be read honestly: the comparison stays pending and nothing is claimed.
5. A scan of the stated move set finds a better object: the candidate is superseded; the better one starts over.

## Self-critique

The charter is built around candidates found before the run, so a run verifies more than it discovers; its
lenses could become ceremony around a foregone conclusion. The guard is that the rule is frozen before any
checker of the run scores the candidate, and that one lens exists only to beat or void it. The thesis claims almost no personal edge, which is honest but
means the quarries beyond the first are generic. The composition closure is the weak point: Thurber's composition
rules have not been re-evaluated with the newest small instances, and a run must say so instead of implying a
complete bar.

## Method cards used

evaluator-first, object-as-data, construct-space, smaller-first (chosen, not drawn: the human named the subject).
