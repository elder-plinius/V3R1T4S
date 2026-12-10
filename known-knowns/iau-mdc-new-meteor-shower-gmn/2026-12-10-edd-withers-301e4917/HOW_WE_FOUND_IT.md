# How We Found It (contributor text, unverified)

On 10 December 2026 we scanned the live 2026 Global Meteor Network trajectory summary (`922,615` rows; `651,055` quality-filtered unassigned orbits) using a 6D sun-centred radiant/velocity/solar-longitude KD-tree followed by Southworth-Hawkins `D_SH` core refinement against the full live IAU MDC database.

Initial high-density clusters included Perseid wings (caused by radiant drift relative to peak `LoS`) and broad Northern/Southern Toroidal sporadic regions. Filtering for sharp solar-longitude spikes far from known MDC showers isolated a compact South-polar cluster (`Dec ~ -85.5 deg`, `Vg ~ 17.5 km/s`, `26 Oct – 2 Nov`).

Weather-normalised hemisphere controls, 1,000-trial and 2,000-trial bootstraps, in-memory streaming of 2024 and 2025 GMN archives (confirming 2024 recurrence at `6.56 sigma` with `D_SH(2024, 2026) = 0.0151`, and a quiet 2025 off-year at `6` vs `3.98` expected, `1.01 sigma`), and three fresh independent skeptic audits (`gemini-4-neon`) all passed.
