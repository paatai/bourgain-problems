# bdfkk-c0: LOCKED NOTE (coordinator, 2026-12-05 14:00 PT). Workers: do not edit; write your own files.

## 1. Problem (citation)
J. Bourgain, S. J. Dilworth, K. Ford, S. Konyagin, D. Kutzarova, "Explicit constructions of RIP matrices and related
problems", Duke Math. J. 159 (2011) 145-185, arXiv:1008.4535 (TeX /agent/work/arxiv/txt/1008.4535v*.txt), Section 4,
Proposition 3 = "Theorem C" of J. Bourgain, "Multilinear exponential sums in prime fields under optimal entropy
condition on the sources", GAFA 18 (2009): for A, B subsets of F_p with |A| >= |B|,
  sum_{b in B} E(A, bA) << (min(p/|A|, |B|))^{-c_0} |A|^3 |B|,   E(X, Y) = #{x1 + y1 = x2 + y2}.
BDFKK: "It would be interesting to find best possible value for c_0" (quote exactly with location); they note c_0 < 1
from A = B = {1..[sqrt p]}; the only explicit value quoted is 1/10430.
Openness: catalog/status_OTHER.md entry P252 (no paper determines c_0).

## 2. Target claim (CLAIM until audited)
C1 (upper) Theorem C holds with c_0 = 1/2, CONDITIONAL on the sharp prime-field Szemeredi-Trotter theorem
   I(P, L) << |P||L|/p + (|P||L|)^{2/3} + |P| + |L| (Miao-Xie arXiv:2609.35190; Lewko arXiv:2609.27023 v3, with exact
   constants and Lean formalization of the incidence inequalities; both unrefereed, Sep-Oct 2026). Proof sketch:
   P = A x A; sum_b E(A, bA) = sum over lines l with direction in B of |l cap P|^2; dyadic rich-line counts
   L_k <= min(|B||A|^2/k, C(|A|^4/k^3 + |A|^2/k)) (+ the |P||L|/p regime); sum gives |A|^3 |B|^{1/2} when
   |B| <= min(|A|, p/|A|); split B otherwise.
C2 (lower) c_0 <= 1/2 is forced: A = {1..N}, B = {x/y mod p : 1 <= x, y <= sqrt M, gcd(x,y)=1}, M <= N, p large:
   sum_b E(A, bA) >~ |A|^3 |B|^{1/2} while min(p/|A|, |B|) = |B|. Unconditional.
Hence (conditionally) the best possible c_0 is exactly 1/2.

## 3. Load-bearing checks
L1 Exact statement of Theorem C (normalization: E(A, bA) definition; is the sum over b in B with b != 0; the role of
   |A| >= |B|; is the inequality required for all A, B or in a range) -- from BDFKK and Bourgain GAFA 2009.
L2 Exact statements and hypotheses of the cited incidence theorems (points/lines in F_p^2, sizes, any restriction
   like |P||L| <= p^{...}?), and whether the 'rich lines' consequence holds in the needed range.
L3 The identity sum_b E(A, bA) = sum_l |l cap P|^2 (lines y = b x + c through A x A? check the parametrization:
   E(A, bA) counts a1 + b a2 = a3 + b a4, i.e. points (a2 - a4, a3 - a1) ... derive carefully).
L4 The lower-bound example: E(A, (x/y)A) >~ N^3 / max(x, y) and the sum over B; the requirement on p.
L5 Novelty: is c_0 = 1/2 already stated (e.g. in the 2026 incidence papers' applications, or in papers on
   'energy of A and bA', 'sum_b E(A, bA)', 'Bourgain's Theorem C')?
