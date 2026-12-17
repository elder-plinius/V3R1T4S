# How we found it

contributor text, unverified

The target was the Brainfuck constants table. A previous run had built a length-12 optimality
certificate and a three-skeptic panel rejected it: the Crunchfuck subpage already lists the same bars,
under a 5000-step cutoff.

The surviving question was whether the bars are optimal without any step cutoff. A program beating a bar
of 1 to 11 must be at most 10 instructions, so we enumerated the canonical wrapping space to length 10:
2,067,601 programs. Execution decided 815,209 halts and left ten programs at the 2,000,000-step cap.
Those ten were decided by exact cycle detection at 50,000,000 steps, and all ten are non-halting. That
closes the space with no step bound.

The novelty check turned on source code rather than prose: `crunchfuck-5.c` uses a plain
`max_steps = 5000` cutoff and never decides non-halting programs, and the Crunchfuck page itself shows
that a 1,000,000-step run finds 29 shorter strings. So a bounded search could not have established this
statement.

What failed along the way: an earlier evaluator pruned programs by tape position, which is unsound
against an unbounded tape; that certificate was withdrawn. The first attempt at this run also
misfiled two lens documents under a wrong timestamp folder, which was corrected before the panel.
