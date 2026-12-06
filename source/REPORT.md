# BOURGAIN72 — Final report (DRAFT; updated as audits close)

Owner: Paata Ivanisvili. Window: Sat Dec 5 2026 10:35 PT → Tue Dec 8 2026 10:35 PT.
Status of this draft: 2026-12-05 15:20 PT (results marked PENDING are not yet verified).

## 1. Outcome in brief
- **Catalog.** 429 distinct explicitly stated open problems / questions / conjectures from 243 of Jean Bourgain's
  papers (128 arXiv papers read in full; 543 zbMATH records with reviews; problem-list papers, ICM addresses,
  memorial surveys, later-literature attributions), each with verbatim quote and location: `CATALOG.md`.
- **Status.** Every problem checked against the literature up to Dec 2026 (searches recorded): 137 SOLVED, 81
  PARTIALLY SOLVED, 185 STILL OPEN, 24 UNCLEAR, 2 EXCLUDED (the owner's L1 question and its parent): `OPEN_STATUS.md`.
  42 verdicts rest only on unrefereed 2025–2026 preprints (tagged "claimed").
- **Attacks.** 8 targets locked after deep openness checks (12 deep checks run; 4 candidates dropped because 2026
  preprints or overlooked earlier papers had solved them). Results proved under the protocol (hostile audit +
  independent blind reconstruction, both VALID):
  1. **Bourgain–Brezis Open Problem 3** (JEMS 2007): r(n) = max(n#n, n+1) — complete answer in terms of the
     classical nonsingular-bilinear-map invariant; plus Van Schaftingen's rectangular l*(n,m) = max(n#m, m+1)
     (settling l*(4,6) = 8) and partial answers to Open Problem 4. Paper: `paper/bb_singular/bb_singular.pdf`.
  2. **Bourgain's monotone prime number theorem problem** (J. Anal. Math. 2014): the asymptotic formula
     Σ Λ f = 2^{n+1} μ + O(2^n n^{-1/14} (log n)^3) for every monotone f, **conditional on Bourgain's own Proposition 2**
     (which his published lower bound also uses; only sketched in print); an unconditional decorrelation inequality;
     an elementary floor showing the error cannot be o(2^n/√n). Paper: `paper/monotone_pnt/` (final pending re-audit).
  3. **Aleksandrov–Bourgain–Giesecke–Havin–Vymenets conjecture** (GAFA 1995) b_0(E) ≍ log(1/por E): **false**;
     porous sets with b_0 ≳ por^{-1} and ≳ por^{-2}; sets with the porosity 1/n of the n-th roots of unity but
     b_0 ≳ n² (no two-sided estimate in terms of porosity exists); sharp constant 2/π for roots of unity.
     Paper: `paper/abghv_interp/` (paper audit pending).
  4. **Bourgain–Kontorovich additive-energy conjecture for SL_2(Z)** (Discrete Analysis 2018): first nontrivial
     full-ball bound E(S_N) ≪ N^{13/3+ε} (previously only N^{5+ε}); the sharp N^{4+ε} analogue for all cocompact
     arithmetic Fuchsian groups; line classes contribute N^{3+o(1)}. Paper: `paper/sl2_energy/` (writing).
     PENDING: a claimed proof of the FULL conjecture N^{4+ε} (two-scale decoupling) is under killer/audit/blind.
  5. **Bourgain–Lewko Problem 10.3** (Ann. Inst. Fourier 2017): read literally, the answer is **negative**
     (reverse Rademacher domination fails with constant ≳ √(log n) for bounded orthonormal ψ_2 systems); positive
     results in Hilbert spaces / finite-cotype settings; the intended weaker forms stay open. Paper:
     `paper/sidon_ave/` (writing).
- **In the gate (PENDING):** (5,2)-Besicovitch sets have positive measure (Bourgain GAFA 1991 "most likely true"):
  follows from Bourgain–Oberlin's lift + Katz–Zahl's R^4 Kakeya estimate, but the audit found a genuine gap in a
  step Katz–Zahl omit; repair under construction. Best exponent c_0 = 1/2 in Bourgain's Theorem C (BDFKK question):
  unconditional c_0 ≤ 1/2, and c_0 = 1/2 conditional on the 2026 sharp prime-field Szemerédi–Trotter theorem.
  Siegel-mass cap conjecture of Bourgain–Demeter for n = 5 (also repairs a p = 2 gap in their local densities).

## 2. Method
Hard-math-attack protocol (`PROTOCOL.md`): locked target notes; constructor / alternate constructor / killer /
computation / literature roles; nothing counted as proved until a hostile auditor and an independent blind
reconstructor (who saves an own proof before reading ours) both rate it VALID; computer-assisted steps in exact or
interval arithmetic with committed scripts. Records per target: `targets/<slug>/{NOTE,AUDIT}.md`.

## 3. What failed or was dropped
- Solved before we could attack (verified): Rudin/Shiffman uniformly bounded bases (two Oct 2026 preprints), BDFKK
  sharp sumset exponent (Gonçalves–Radchenko, Jul 2026), Bourgain–Demeter d(q) question (Konyagin–Steger 1994;
  Letendre 2018), and many survey-listed problems settled in 2025–2026 (see OPEN_STATUS appendix).
- Open but judged infeasible in 72h (deep-checked): Bourgain–Lewko finite-union-of-Sidon problem, Kenyon's Hall-type
  question, Bourgain–Clozel–Kahane constants in d = 2, 3, Bourgain–Kahn–Kalai coalition questions, and others.
- (to be completed)

## 4. Caveats
- Result 2 is conditional on Bourgain's Proposition 2 (a deepening attempt to remove this is running).
- c_0 = 1/2 (upper half) depends on unrefereed (but Lean-formalized) 2026 incidence bounds.
- 42 status verdicts rest only on unrefereed preprints.

Disclosure: This work was done with Grok Bot and Cursor agents.
