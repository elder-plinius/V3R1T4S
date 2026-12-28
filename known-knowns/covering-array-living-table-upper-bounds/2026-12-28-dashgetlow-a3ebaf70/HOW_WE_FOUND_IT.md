# How we found it

Contributor text, unverified

The published 101-column array falls one column short. We started with 91 projective directions over the field of nine elements and appended 11 shifted copies. Two blocks use the directions and their inverses in the cubic extension. Seven planes and two grids supply combinations that the copies would otherwise miss.

The initial version took 2,169 rows. Dropping one zero input from the first block left 28 gaps. We changed the permutations in the seven planes so that the missing combinations occurred elsewhere. A deterministic search found the first compatible assignment in 242 trials. It passed 252 orientation checks. The final row count is 728 + 729 + 567 + 144 = 2,168.

The proof of the upper bound is the full enumeration of the saved array. The search found a witness and stopped. It makes no claim about the existence of a smaller design.
