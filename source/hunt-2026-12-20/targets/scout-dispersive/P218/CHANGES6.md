# CHANGES6.md: changes of CONSTRUCTOR6.md after the frozen copy

Frozen (audited) copy: audit6/CONSTRUCTOR6-frozen-1515.md, sha256 b599d03f58b0bd4a53ace54ea811814b0b07d89c88a680ba353cf409b1201958.
Corrected file: CONSTRUCTOR6.md, sha256 24dfe741b63cc61899162de99e20f736e0187a106df5ef438c08f304c51c1e34 (16:39 UTC, 22 December 2026). It differs from the state of 16:01 UTC (sha256 6ebb529853048b4a2bc5eddf40b5e5fca3d55b2f302e9b165c09bba2ea9b1f14) only in the head: BLIND8-B.md is named next to BLIND8.md.
Reason of all changes: AUDIT6.md (final version, 15:54 UTC), Section 6. Kind: T = text only, C = correction of the mathematics (small).
No constant, no estimate and no step of the proofs of Lemma 1, Lemma 3 and Theorem F was changed.

1. Corollary 2, statement and first lines of the proof. C (fix 1 of the audit, no. 20 there). Old: X_p "has a density in Z, and this density is positive"; the ergodic theorem was applied to the event {0 in X_p}, and nothing was said about its measurability. New: "has positive lower density"; the ergodic theorem is applied to the event G_0 = {V in A_{N,eta}, mu_0(B) < t/4}, which is measurable and has positive probability, and on which almost surely 0 is in X_p.
2. Section 5, KNOWN. T (fix 2). Old: Liu and Wang only for d = 1 (we had read the arXiv version). New: the published version with Theorem 1.1 (d = 1, every eps != 0) and Theorem 7.1 (every d >= 1 under localization, Wegner, Minami; Remark 16: true at high disorder); they excite any b eigenfunctions with separated centres, without a condition on the shape. Also Section 0, Remark (2).
3. Section 5, OPEN. T (fix 3). Old: "in (0.1) equality of the two sides up to a factor 2 can occur". New: the exact statement. 4(p+1) can be replaced by any number larger than 2(p+1); for |k_j| = 1, n = m, s_1 = s_2 = -k_j the leading part of the left side of (2.2) is p|lam|y_j^{p-1}(tau_j-2(p+1)T_{nj}), and its sign is lost if 2(p+1)T_{nj} > tau_j.
4. Section 6, Damanik, Section 4.1. T (fix 4). New: the proof, not the statement, of Theorem 4.1 there gives (L).
5. Section 0, after Theorem F and in Remarks (2), (3). T (fix 5). New: Theorem F is for lacunary sets only; numbers for the rarity of dominant modes; Corollary G is an existence theorem for special initial data.
6. Section 7, item 1. T. The share 0.016 of 1-dominant modes for eps = 0.25 came from small samples that include modes near the ends of the box. Larger samples without these modes give 0.0094 (code/check6_rarity.py, .out: seed 20261222, 80017 modes); the auditor has 0.0092 (32002 modes).
7. Head of the file. T. State of the checks.

## The same points in the paper (papers/p218-almost-periodic-solutions-random-nls, version of 16:02 UTC)

1: proof of Proposition 17. 2: Section 1.3, text after Theorem 15, reference [LW24]. 3: paragraph "The constant in (10.1)" after the proof of Lemma 18. 4: Remark 4. 5: paragraph after Theorem 16 and paragraph after Proposition 17; also the abstract, Remark 4 and the text after Theorem 15.

## Second proof of Lemma 1 and Corollary 2 (BLIND8.md, Part G)

I read it line by line and found no error. It is a different proof. The energy E is the parameter: the solutions that decay at +infinity and at -infinity are glued exactly at the site 0, and this gives an eigenfunction for exactly one value V_0 = v(E); the identity v(E)-v(E') = (E-E')<psi_E,psi_E'> shows that v is bi-Lipschitz on the set of good energies. It replaces spectral averaging. The dominance over all other modes follows by compactness from their orthogonality. It does not need (L), (P3) or a remark on measurability. AUDIT6.md, Section 10, recommends it for the paper.

## Third proof (BLIND8-B.md, complete text 16:01 UTC), and its "second bad event"

I read it completely and checked the part on statement G line by line: no error found. It has the same model operator as Lemma 1 (one defect in a constant background) and uses spectral averaging in V_0, too. The bound M for the data of the far region is fixed before L, and the dominance over all other modes follows by compactness (Prop. G3 there), as in BLIND8.md.

QUESTION (coordinator, 16:06 UTC). BLIND8-B.md excludes two bad events for an energy E: (1) Phi > M, that is, too much mass far away, and (2) |q-1/z_E| < 1/M, where q = u(L+1)/u(L), u is the solution that decays at +infinity, and z_E in (-1,1), eps(z_E+1/z_E) = E-v (v = the constant background). It says that (2) is easily overlooked. Does the printed proof of Lemma 19 (= Lemma 1) cover (2)?

ANSWER: yes. (1) is the condition M_+ > q^{-N/4} in the definition of B_+ in Step 5 (now q = 2eps/D < 1 is the number of the paper), and (2) is the condition |1-c_Nm_+| < q^{N/4} there. Proof. Let s be the solution of eps(s(x+1)+s(x-1))+V_xs(x) = Es(x), 1 <= x <= N, with s(0) = 0, s(1) = 1. Then c_N = s(N)/s(N+1) and a_N = 1/s(N+1), and the Wronskian of u and s gives the exact identity
   1-c_Nm_+ = u(0)/(s(N+1)u(N)).
So 1-c_Nm_+ = 0 if and only if the solution that decays at +infinity vanishes at 0: this is a bound state of the half-line {1,2,...} that lives near N or outside, the resonance that (2) describes. For V_x = v on 1 <= x <= N one gets c_N = z_E(1-z_E^{2N})/(1-z_E^{2N+2}), so 1-c_Nm_+ tends to 1-z_Em_+ = -z_E(m_+-1/z_E) for N -> infinity; up to the bounded factor z_E this is q-1/z_E of BLIND8-B.md. The printed condition is even the exact one, because c_N is computed with the true V_1,...,V_N.
Its probability is estimated in Step 5: given all V_x except V_{N+1}, |1-c_Nm_+| < zeta forces 1/m_+ into an interval of length <= 3c_N zeta, and 1/m_+ = (E-V_{N+1})/eps-u(N+2)/u(N+1), so the conditional probability is <= 3 eps rho_infinity c_N zeta. This replaces the no-atom statement (G3) of BLIND8-B.md; it is quantitative because the density is bounded. In Step 7 the lower bound |1-c_Nm_+| >= q^{N/4} is used for |psi_s(N)| <= q^{-N/4}a_N.
The condition is necessary next to the one on M_+: for a second defect at N+3 with the same energy M_+ stays bounded (38.5 for eps = 1, height 1), so for N >= 160 only the condition on 1-c_Nm_+ excludes this resonance. Checks: code/check6_second_event.py/.out (the identities in exact rational arithmetic, 200+200 samples; the example in high precision arithmetic, illustration).

## Which proof is printed

The one of CONSTRUCTOR6.md. Reasons: the text was typeset and checked when BLIND8.md arrived; the tools that BLIND8.md avoids ((L), (P3), spectral averaging) are needed in the paper anyway, for Theorem 1 and for the density of the good modes; the length is about the same; the printed proof was checked in detail in the audit. The proof of BLIND8.md is described in one sentence before the proof of Lemma 19; both other proofs are named in the section Provenance. In all three proofs 4(p+1) can be replaced by any constant.
