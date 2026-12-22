# Second P191 note: comparison with the audited text

Curated by Paata Ivanisvili

Status: DONE. The comparison was made with this file (`AUDIT.md`, section 8, 19:13 UTC: valid with minor fixes, no error in the proof). The final
note has the sha256 `38627069447c404899fea6fa4257908a41cd50f4be81eb8d660efb3b96b7b5ef`; it differs from the version below only in l. 87 and l. 492.
This file contains no new claim.

Written by an AI worker (Grok Build), 22 December 2026

- Note: `papers/p191-stability-small-data-affine-nonlinearity.tex`, sha256 `4e99426cec7e38ac51574d31eccf4690692537a58fa0a097c488654e03631603`, 13 pages.
- Audited text: `next/frozen/CONSTRUCTOR-frozen-1528.md` (`next/CONSTRUCTOR.md` until 19:48 UTC), sha256 `1ccd5ebe14231bb8ee3c12f7607c2337c36a80ddaaddf431c26588c9ffdd9a75`; audit: `next/AUDIT.md`.

Line numbers "l." are those of the tex file of the note.

## 1. Which part corresponds to which

| Note | Audited text | Difference |
|---|---|---|
| Theorem 1, l. 60-69 | Theorem 1 | same statement |
| Corollary 2, l. 73-80 | Corollary, 7.6 | same statement; the proof is one sentence (l. 80) |
| Section 1.2, l. 82-87 | Section 8 | rewritten with fixes 1 to 4 and 6 of the audit |
| Section 1.3, l. 89-92 | "Idea" in Section 0 | rewritten with fix 1 (resonant couplings only for q >= 5, first ones of degree 10) |
| Section 2.1, l. 99-108 | 1.1 to 1.3 | shorter |
| Section 2.2, l. 110-123 | 1.4 | shorter |
| Lemma 3, l. 125-131 | Lemma 1 | same proof |
| Proposition 4, l. 141-165 | Proposition 2 | same proof; of the remark on the factor 2 pi only the first argument is kept |
| Remark 5, l. 167-169 | (new) | fix 7 of the audit; where the sign of phi'(0) and the weights are covered |
| (3.1), l. 171-174 | (2.1) | same |
| Lemma 6, l. 176-186 | Lemma 3 | same proof |
| **Lemma 7**, l. 188-201 | Lemma 4 | **h_4 computed differently**, see 2.1 below |
| Lemma 8, l. 211-239 | Lemma 5 | same proof |
| (4.4), l. 241-244 | (3.4) | same |
| Proof of (A), (B1), l. 246-254 | Section 4 | same proof |
| Lemma 9, l. 271-298 | Lemmas 6, 7, 8 | same proof; the solutions of (d) are written as vectors e^(j,i) (l. 269) |
| Lemma 10, l. 307-327 | Lemma 9 | same proof |
| **Proposition 11**, l. 333-430 | Proposition 10 | same statement; **the proof is arranged differently**, see 2.2 below |
| Proof of (B2), l. 434-476 | 7.1 to 7.4 | same proof and constants |
| Proof of (B3), l. 478-487 | 7.5 | constants 1 and A instead of 1/2 and 2A |
| (omitted) | remark with (7.4), other weights for phi'(0) = 0 | not in the note |

Notation: (u, v) for (xi, eta) as coordinates of E; N for the common denominator D; K = kN for kappa; Gamma, Delta for Q, D in Lemma 9(b);
c_l, c_r for N_l, N_r; Lambda for the number E = exp(a K^s L_0^s); w for the scaled weight W; n_0 for the bound of a support;
kappa_0 for kappa_1.

## 2. Places where the argument itself differs

### 2.1 Lemma 7: the part h_4

The audited text writes H_4 = h_4 + dH_2[Phi_3] and takes the average over a period of the linear flow. The note (l. 196-200) uses
Psi_(3), the cubic part of Psi, directly: h_4 = H_4 + dH_2[Psi_(3)].

1. (c) for Psi in order two and zeta'' = zeta give sigma(dPsi_(3)(zeta) zeta', zeta) = 3 sigma(Psi_(3)(zeta), zeta').
2. So chi = (1/4) sigma(Psi_(3)(zeta), zeta) has d chi(zeta)[zeta'] = sigma(Psi_(3)(zeta), zeta').
3. dH_2[Psi_(3)] = sigma(X_{H_2}, Psi_(3)) = -d chi[X_{H_2}].
4. The derivative of a monomial in the direction X_{H_2} is i(sum n_i'^2 - sum n_i^2) times the monomial. So dH_2[Psi_(3)] contains only
   monomials with sum n_i^2 != sum n_i'^2.
5. By (d) h_4 contains only monomials with equality. So h_4 is the part of H_4 with equality.

### 2.2 Proposition 11

Order of the steps: 1 matrix and tau_0 (6.1); 2 a priori bound (6.2); 3 non-resonant monomials (6.3); 4 contributions of the monomials
(6.4 and 6.7); 5 low modes (6.4 and 6.6); 6 tuning (6.5); 7 chain (6.7); 8 back to U (6.8). The numbers in brackets are those of the audited text.

**Step 4 (l. 361-376).** One list (6.3) replaces the separate lists in 6.4, 6.6 and 6.7. The monomials that contain conj Z_m are sorted by their
degree 2l and by the number o of outside factors that remain after conj Z_m is removed once. (In the audited text the factor conj Z_m is counted, too.)

| o | which monomials | contribution to Y_m(t) - Y_m(0) |
|---|---|---|
| 0 | all except the resonant ones of degree 2l <= 4q | C rho^(2q+1) |
| 1 | all except the resonant ones of degree 2l <= 4q | C (rho^(2q) eta + rho^(2q+1)) |
| 1 | degree 2l >= 2q+4, resonant or not | C rho^2 eta |
| >= 2 | all | C eta^2/rho |

The bound y <= C eta is proved between the first and the second line, and only the first line is used for it.

**Step 5 (l. 378-389).** The audited text first estimates I_x' monomial by monomial and then the phase of Y_x, with the error eta. The note
puts all resonant monomials of degree <= 4q with o <= 1 into the real polynomial Q(I) and multiplies Y_x by the phase factor
exp(i B_x), B_x(t) = int_0^t (dQ/dI_x)(I) dt'. The other monomials have the integral C(rho^(2q+1) + eta^2/rho) by (6.3), and one integration by
parts gives (6.4):

- |exp(i B_x(t)) Y_x(t) - Y_x(0)| <= C(rho^(2q+1) + eta^2/rho),
- |I_x(t) - I_x(0)| <= C(rho^(2q+2) + eta^2), the same bound as (6.6) of the audited text.

After that B_x(t) = mu kappa_0 rho^(2q) t + o(1) gives (6.5).

**Step 6 (l. 391-409).** Same proof. One sentence is new (l. 403): the actions of Z(0) are tuned, not those of U(0).

**Step 7 (l. 411-427).** Same proof; it refers to the list (6.3).

## 3. The three points of the blind reconstruction

1. *Sign of phi'(0).* Proof of Proposition 4, "The case lambda < 0", l. 164; Remark 5, l. 168; credits in Section 1.2, l. 85.
2. *Weights e^(a|n|^s) with s < 1.* Lemma 3, l. 125-131; Proposition 4(a), l. 144, proved in l. 162; Remark 5, l. 168.
3. *Tuning in the variable of the normal form.* Step 6, l. 391-403, last sentences of l. 403; Section 1.3, l. 92.
   *Jumps over several links.* (R2) in Lemma 10, l. 312-317, proved in l. 326; matrix in Step 1, l. 344-348; phases in Step 7, l. 415-423;
   Section 1.3, l. 90. The choice of the chain cannot exclude these jumps: for q >= 4 they are true resonances of length q+1 for every
   chain, for example (i = j-2) {m_(j-2), x_(j-1,1), x_(j-1,2), x_(j,1), x_(j,2)} and {m_j, 0, 0, 0, 0}, with q-4 spectators on each side.
   They do no harm, because all entries of the matrix are >= 0.
