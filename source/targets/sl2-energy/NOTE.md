# sl2-energy: LOCKED NOTE (coordinator, 2026-12-05 13:10 PT). Workers: do not edit; write your own files.

## 1. Problem (citation)
J. Bourgain, A. Kontorovich, "Beyond Expansion IV: Traces of Thin Semigroups", Discrete Analysis 2018:6,
arXiv:1310.7190 (TeX v3: /agent/work/arxiv/txt/1310.7190v3.txt; v1 source /agent/work/sl2energy/v1/).
Conjecture conj:addEn (Sec. 6): "The additive energy of SL_2(Z) is as small as possible, E(S_N) << N^{4+eps}", where
S_N = {gamma in SL_2(Z) : ||gamma|| < N} (norm unspecified; the proof uses Frobenius; the conjecture is norm-independent)
and E(S_N) = #{(g1,g2,g3,g4) in S_N^4 : g1 + g2 = g3 + g4}. "While we are not able to prove this full conjecture,
Theorem 1.32 will be a sufficiently strong substitute": for small kappa > 0 there is S_N' with
|S_N \ S_N'| < N^{2-kappa} and E(S_N') << N^{4+2kappa+eps}.
Openness: targets/sl2-energy/STATUS.md (no proof; nothing better than trivial N^{5+eps} for the full ball in print).

## 2. Target claims (CLAIM until audited)
C1 E(S_N) << N^{13/3+eps} for the FULL ball (layered excision; STATUS.md Sec. 6). Ingredients to verify:
   (F1) #X(kappa) << N^{2-kappa+eps} for every fixed kappa in (0,1) (BK Lemma (6.23), claimed valid beyond 'small');
   (F2) spacing in slabs; (F3) E(P) << N^{2+eps} sum_alpha E(P cap slab_alpha) for EVERY P in a dyadic shell (proof of
   BK Thm 6.9 / Oh's decoupling for the cone); (F4) max_{M != 0} r(M) << N^{1+eps}; (F5) quasi-triangle inequality.
C2 Cocompact analogue: for Gamma = O^1 (norm-one units of an order in a quaternion division algebra over Q, split at
   infinity), N^4 << E(Gamma cap B_N) << N^{4+eps}; extensions to commensurable groups / totally real fields.
C3 Configuration facts: only det M in {0, 4} gives quadric sections with rational lines; these classes contribute
   N^{3+o(1)} (BK's Remark says 'around N^4' for rank-one M); generic class carries the conjecture.
C4 (stretch) beat 13/3: any E(X(1/3)) << N^{11/3 - eta} improves the exponent.

## 3. Forbidden / false routes
- Decoupling alone on the full S_N: loses N^2 on unipotent lines (isotropic planes of the cone) -> N^5.
- Do not use BK Theorem 1.32 beyond its proven range without re-checking each lemma's dependence on kappa.

## 4. Claim ledger
- C1, C2, C3: CLAIM (desk-checked by deep-status worker). Numerics: E/|S_N|^2 -> ~9.5-9.9 up to N = 200 (NUMERICAL).
