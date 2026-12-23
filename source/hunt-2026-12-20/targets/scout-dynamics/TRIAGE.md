# TRIAGE — scout-dynamics (22 Dec 2026, written 07:55-08:10 UTC)

Columns: (a) precise as stated? (b) famous conjecture or niche? (c) chance of a short complete answer / of a clean partial answer (my guess); (d) idea in one line.
Sources read for this table: the 25 sheets, lit/X2.md, lit/L04.md, lit/L10.md, lit/L13.md (entries of these ids), and the papers named in the lines below (TeX read at the cited places).

| id | (a) | (b) | (c) | (d) |
|---|---|---|---|---|
| P064 | No ("Wiener-Wintner for arithmetic sets, e.g. squares"); a precise form is "one full-measure set of x for all theta" | niche-moderate | 2% / 10% | the all-theta form needs a maximal inequality for sup_theta of modulated square averages (Krause-Lacey type); no short route seen. Skip. |
| P426 | Yes (Furstenberg-Bergelson-Leibman, nilpotent) | famous | 1% / 5% | only bookkeeping of which nilpotent cases follow from the 2026 announcements (IMMS 2612.30203, unrefereed); no argument of mine. Skip. |
| P280 | Mostly (rate in Moebius disjointness / prime orbits, horocycle flow) | famous-ish (Sarnak programme) | 3% / 20% | qualitative SL_2(Z) case is already Thm 1.2 of FKR arXiv:2409.16687 (semiprimes, every non-periodic x; abstract read). A rate uniform in x is impossible for SL_2(Z) (points near long closed horocycles); the modular case of FKR goes through Siegel-Walfisz for semiprimes with characters, so at best an x-dependent, ineffective rate. Possible short note, low value. |
| P226 | context only | famous (x2 x3) | - | not attacked (context only). |
| P399 | Yes (Zworski essential gap) | famous | 1% / 3% | nothing beyond Tao 2403.19550 appendix / Cohen-Dyatlov; skip. |
| P400 | Yes (Jakobson-Naud (1-delta)/2) | famous | 1% / 3% | skip. |
| P401 | Fairly (resonances near Re s=1/2, generic finite area) | niche | - | LITERATURE: lit/X2.md already derives the answer from Kelmer/Selberg; nothing to add. |
| P402 | No (Kleinian-group extensions) | niche | - | LITERATURE (Baker-Khalil-Sahlsten 2407.16699, Backus-Leng-Tao); skip. |
| P216 | Partly ("generic or all generators") | famous (GJS / Sarnak) | 0% / done in literature | LITERATURE: Pikhurko-Sakamoto arXiv:2603.17869v2, Thm 1.3 and its proof (Sec. 4, read): SG_2 is meager or comeager, and it is comeager iff every pair generating a dense subgroup has a gap. One-line corollary: SG_2 has nonempty interior iff it is comeager. So a residual (Baire) statement is equivalent to the strongest form of the conjecture; no short argument can exist without solving it. Clean negative statement = theirs. |
| P341 | Yes (Selberg 1/4) | famous | 0% / 2% | skip. |
| P350 | No ("behaviour of the gap as the alphabet grows") | niche | 5% / 20% | read Bourgain-Kontorovich 1406.1366 for the exact role of Theta(A); test uniformity along A_N={1..N} (limit = Gauss map, Mayer/Selberg 3/16) and along alphabets whose dimension tends to a threshold; candidate for attack #3. |
| P376 | Yes (Markoff mod p expanders) | famous | 0% / 2% | skip. |
| P382 | Yes | niche | - | LITERATURE-ish (Sarkar remarks; lit/L04 says sheet error); skip. |
| P293 | Yes once n is fixed (Bourgain-Demeter all-moduli kernel K^Q, conj. sup norm <~ Q^{(n-2)/2}) | niche, tied to Linnik-Selberg | 15% (disproof) / 40% (small cases) | small n: n=1 fails trivially (lambda a square gives a Fourier coefficient 1); n=2,3 only N^{o(1)} issues. For n = 1 mod 4 and lambda = L^2 the dual terms of the m-sum at x=0 involve Gauss/Salie sums whose phases eps_q^{n+3} are constant in q, so the q-sum need not cancel: heuristic K^Q(0) of size N^n Q^{-(n+1)/2} (m=0) or larger, which beats Q^{(n-2)/2} for Q near N. Test exactly (Ramanujan-sum formula, exact arithmetic) for n=5. ATTACK #1. |
| P338 | No (survey "main conjectures") | famous | 0% / 2% | skip. |
| P344 | Yes | famous-ish | 1% / 5% | skip (Du 2612.14426 AI-generated, Lai-Xu). |
| P406 | Yes | niche | 3% / 10% | L10: CGZZ covers eta K^2 >~ L^2 or K >= L^3; rescaling (x3 translation) only reaches eta' = L^2/K^2; my check of the main term and the Airy-caustic terms found no counterexample in L^2 <= K < L^3, eta K^2 < L^2. A proof needs a perturbed version of CGZZ Thm 6.1. Not attacked unless time. |
| P407 | Yes | niche | 2% / 5% | no reduction seen (box in x3 is long); skip. |
| P429 | Yes | famous-ish | 1% / 5% | skip. |
| P408 | Yes (all p>1, all q) | moderate (discrete Stein question) | 1% / 15% | the ellipsoid example of BMSW (Thm 9, read) uses radii where the lattice set grows by ONE coordinate direction; for B^q (invariant under coordinate permutations) all directions enter at once, so the example has no literal analogue for any q; a precise version would be a dimension-free l^2 bound for B^q at radii t<2 (Hamming-type sets in {-1,0,1}^d). Candidate attack #2. |
| P300 | Yes (Bourgain's tube toy model) | niche, combinatorial | 2% / 5% | combinatorics scouting is closed; skip. |
| P223 | Vague ("is the obstruction qualitative?") | famous-ish | 1% / 3% | skip. |
| P062 | Yes | famous | 0% / 2% | skip. |
| P075 | Yes | famous | 0% / 2% | skip. |
| P059 | Yes | niche | 1% / 3% | skip. |

Order of attack: P293 (numerical test, then a proof of a lower bound at x=0 if the test confirms), P408, P350; P280 note if time remains.
