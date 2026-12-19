# Criterion review

context: fresh subagent, frozen claim only, independent arithmetic and source checks using the Python standard library

confirmed_scope: The standard-basis ternary program in object/scheme.json computes the full 2 × 6 by 6 × 7 matrix product over the integers with 65 products and 261 reduced additions, one below the minimum of 262 for that format and rank in the specified sources as recorded on 2026-12-19 UTC.

## Scope and comparison

KNOWN. The success criterion in CLAIM.md matches PREREG.md verbatim. The largest dimension is 7. The only matching entry in inputs/tables/sota.json lists 65 products. That is the required rank, with no claim of a lower rank or proof of minimality. The two matching ternary schedules themselves establish availability at this rank. No change of coefficient class or partial threshold is needed.

PROVED-HERE. I checked the recorded byte counts and SHA-256 digests of all 13 saved comparison inputs against the-record-we-beat/RECORD.md. Eight repository files, including both reference schedules, also match their blob identifiers in the untruncated tree. I parsed all 493 filenames in the reduced ternary directory and checked all six orders of the dimensions. Exactly two files match the dimensions and rank. I independently verified both integer products and recounted 54 + 102 + 106 = 262 for inputs/reference262.json and 55 + 103 + 106 = 264 for inputs/reference264.json. The minimum is 262. Lower counts of 257 and 215 use 66 and 68 products respectively.

KNOWN. In inputs/tables, additions.md line 60 and changes.md line 5 report 262. Neither reduced_known.json nor readme.md supplies a smaller count for this cell. The Lille page describes a 66-product algorithm and cites no rank-65 cost variant. The coverage.md row at line 86 gives 66 products and +797 under its nonzero-count convention. Neither supplies a lower applicable rank-65 count.

## Checks on the object

PROVED-HERE. I rejected duplicate keys and checked exact types, dimensions, index order, signs, arities and reachability from the outputs. Every stored operation combines two distinct earlier registers. All expanded stage vectors have only coefficients in {−1, 0, 1}. Every product contributes. All 144 terminal selections are unary. Charging each binary operation once and signs for free gives 54 + 101 + 106 = 261. The larger naive total of 805 agrees with the metadata. No preprocessing or output correction was assumed.

PROVED-HERE. I expanded the two input maps into dense integer vectors, formed the 65 outer products and propagated their 504 coefficients through the output program. For each input pair A[i,j] and B[h,k], the coefficient is one exactly when j = h and the output slot is 2k + i. The count is 84 ones and 6,972 zeros, with no other values. This proves the full product over the integers.

PROVED-HERE. As a check against trivial relabelling I reshaped the two input factors of each term as matrices U and V of sizes 2 × 6 and 6 × 7. Among all 4,225 ordered pairs of terms, the count with UᵢVⱼ = 0 is 1,425 for the candidate, 1,427 for each reduced reference and inputs/perm-source65.json, and 1,404 for inputs/avivorly.json. I obtained the same counts by reverse accumulation through the gates. Term signs and reordering preserve this count. Matched invertible basis changes taking U to P U Q⁻¹ and V to Q V R⁻¹ also preserve it because the middle factors cancel. A change of that kind alone cannot explain the candidate.

NUMERICAL. Direct integer execution also matched all 504 matrix-unit pairs and 400 seed-87 input pairs with entries from −100 through 100. A single input-form sign error and an output swap caused 6 and 12 unit-pair failures respectively. These are controls. The criterion compares an exact identity and an integer count, so no statistical null model is needed.

KNOWN LIMITS. The recorded HTTP checks for the saved inputs span 02:55:35 through 02:55:46 UTC. I checked the frozen contents and their consistency with that record. I did not independently observe the live fetches, inspect outside filings or establish worldwide priority. This verdict concerns one program and the specified dated comparison. It establishes no global optimum or claim about later updates.

pass: true
