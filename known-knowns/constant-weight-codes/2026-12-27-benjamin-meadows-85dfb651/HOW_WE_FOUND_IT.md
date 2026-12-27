# How we found it (contributor text, unverified)

A daily sweep compares Brouwer's table with the previous day's copy and, for each cell that changed and has a hosted code of length at most 32, runs a fill test and two 10-minute ruin-and-recreate probes from the hosted code (one with the default ruin sizes, one with large ruins of 20% to 40% of the code), at 2 processes and nice 19 on one Linux x86-64 machine. On 2026-12-27 ten cells had changed since the previous day, among them A(19,4,7), where the table now listed Rafael Portugal Porto's 3312-word code (it had shown 3172 the day before). Three cells moved. For A(19,4,7) the default probe (seed 201) reached 3326 and the large-ruin probe (seed 202) reached 3327 in round 23, the object of this claim. A 90-minute continuation of the large-ruin setting (seed 301) from the object found nothing larger.

While the package was being made, the table was updated (Last-Modified 17:55:02 GMT) with 3317 for A(19,4,7) from Yair Nik Atala Ríos. 3327 is still 10 words above it. The other two cells that moved are not claimed: on one the probe result only ties the updated table, and on the other the gain is below the margin this contributor sets for a claim.

What did not work: the default probe stopped at 3326, and neither continuation nor the other probe went past 3327.
