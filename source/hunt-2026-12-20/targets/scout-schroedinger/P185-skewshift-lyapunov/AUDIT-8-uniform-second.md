# P185, Theorem U and Corollary V (uniformity in q, almost every frequency): second hostile audit

Text audited: `CONSTRUCTOR-5-uniform.md`, sha256 `6255fc04d7759a2a283855d0be147ed85afc706ae62d42f393a2c724690f4e39` (527 lines; frozen copy in `audit-uniform-2/`).
Basis: [D] = `audit-bulk/CONSTRUCTOR-4-bulk_frozen.md`, sha256 `799255cb68085375335ff09be7ed2bb4f21d3ffa1facf3f43a954406521e21b9` (audited twice before; its statements are taken as given here).
Auditor: an AI agent that did not write the text or [D] and did not see the report of the first auditor (folder `audit-uniform/`). No human has checked this report.
Scripts and outputs: `audit-uniform-2/`. Working log with times: `audit-uniform-2/worklog.md`.

STATUS: first verdict on Parts A and B (22 December 2026). Parts C, D and Corollary V follow in the final version.

## 1. Verdict per part

| Part | Verdict |
|---|---|
| Section 1 (class \(\mathcal C_M\), counting) | VALID WITH MINOR FIXES (F1, a constant; F2, a convention) |
| Part A (Lemma A.1 to Lemma A.5) | VALID WITH MINOR FIXES (F3, a constant) |
| Part B (sewing lemma) | VALID |
| Part C (block cocycle, Lemmas C.1 to C.6) | in work; no error found in two readings |
| Part D (Theorem U, Lemmas 5.1 to 5.3, Corollary V) | in work; no error found in two readings |

## 2. Step-by-step check

### 2.1 Section 1 and Part A

1. **Fact 1.1.** OK. The signs of \(\Delta_i\) and \(\Delta_{i+1}\) are opposite (or \(\Delta_{i+1}=0\)), \(a\) and \(b\) have opposite signs, so \(a\Delta_i\) and \(b\Delta_{i+1}\) do not cancel. It holds for both expansions of \(p/q\). Brute force: all \(p/q\) with \(q<260\), all \(i\), both expansions (193972 cases), no violation.
2. **Lemma 1.2.** OK after F1. The text says \(\frac1{16q}\le\frac\Delta2\). It knows only \(\Delta\ge\frac1{8q+1}\), so for \(L=8q+1\) this can fail by a small factor. With \(\Delta\ge\frac1{9q}\): \(|h\varepsilon|\le\frac9{16}\Delta\), and one counts \(\|hp/q+\gamma\|\le2\Delta\) instead of \(\frac32\Delta\). The total becomes \(2L\Delta(8+\frac L{q_i})\). Only the constant changes. The three cases \(i=0\), \(1\le i<k\), \(i=k\) are all covered, also \(q=1\).
3. **Lemma 1.3.** OK. \(q\ge\phi^{j-1}q_{i+1}\) holds also if \(a_1=1\). Largest value of \(\mathsf a(L)/(M\Lambda(L)^2)\) in 4000 random cases: 3.9 (claimed: at most 6).
4. **Lemma A.1.** OK. The mixed derivatives of order 4 in each variable are among the ones that are assumed.
5. **Products of bumps.** \(16B^2\) is right in one variable. In two variables the Leibniz rule gives \(256B^2\) (F3, a constant).
6. **Proposition A.2.** OK. Only \(D\le q\) is used, so all \(h\) are in \([-4q,4q]\).
7. **Proposition A.3.** OK. \(d_L+d_R=1\) on \(I\); the partition of 1 is right in all three cases; the leftover near each end is one point.
8. **Proposition A.4.** OK. All cases were recomputed:
   - *Partition.* One of \(a',b',c'\) is at least \(N/3\), so the denominator is at least 1. For the bumps that are kept, all integer points of the support are in \(\Delta\).
   - *(c1).* The frequencies are \(g_1=h_1+h_2\), \(g_2=h_1+2h_2\) (determinant 1). \(|g_1|<N\), \(|g_2|<2N\le2q\), so Lemma 1.2 applies. For fixed \(g_1\) the inner variable runs through an interval that need not contain 0; Lemma 1.2 allows this.
   - *(c2).* The frequencies are \(h_1+h_2\) and \(h_1\). OK.
   - *(c3), the critical case.* \(F=f(a)+\gamma_ab\) with \(\gamma_a=\sigma a\alpha+\beta+\beta'\) is right. The sum over \(b\) costs \(D_2(1+D_2\|\gamma_a\|)^{-4}\). The \(a\)-supports of all bumps with the same \(D_2\) and \(D_1<D_2\) cover \(1\le a\le D_2\) at most twice, so there is one inhomogeneous count at scale \(D_2\) and the sum over \(D_1\) gives no logarithm. The sum over \(D_2\) is geometric.
   - *Region b.* The reflection \((m,n)\mapsto(A+B-n,A+B-m)\) keeps \(a\), exchanges \(b\) and \(c\), and exchanges \((\sigma,\beta)\) with \((\sigma',\beta')\) up to new \(x,y\) and signs of \(\beta,\beta'\). Since (A.4) is claimed for all \(x,y,\beta,\beta',\sigma,\sigma'\), region b follows from region c.
   - *Region a.* No mixed term. OK.
   - *Summation.* \(\bigl(\sum_D\sqrt D\Lambda(D)\bigr)^2\le CN\Lambda(N)^2\). OK.
9. **Lemma A.5.** OK. The two Abel summations are right; the total variation of \(\phi_1(n)\phi_2(n-1)\) is at most \(2\Phi_1\Phi_2\).
10. **Dependence of the constants.** \(C_A\) is absolute; \(M\) is written explicitly; \(p,q,x,y,\beta,\beta',\eta\) do not enter. No constant hides \(q\).

### 2.2 Part B

11. **(B.1)** OK (Chen's relation; all three terms of the difference).
12. **Lemma B.1.** OK. The induction is on \(\#J\), over all partitions; the left and right products live on proper subsets of \(J\). \(4\cdot3\cdot4=48\). \(C_p\omega_0^{3/p}\le1\), so the partial products are at most 4. The order is \(p\), then \(C_p\), then \(\omega_0\), and none of them depends on \(N\) or \(q\). For \(p=\frac52\): \(\zeta(\frac65)\approx5.59\), \(C_p\approx616\).

## 3. Computations for Parts A and B (own scripts, one core)

- `u1_weyl_sup.py`, `u1b_growth.py`, `u1c_single.py`: *global* suprema (all intervals \(I\), all \(x,y,\beta,\beta'\); by FFT, up to a grid factor of at most 1.09 per variable) of the sums in (A.3) and (A.4) for \(\eta=\frac1{64}\).
  - Single sums (`u1c_single.py`), all dyadic \(N\le q\) and \(N=q\), \(q\) up to 669297: \(|\sum|/(\sqrt N\Lambda(N))\le2.36\) for 17 fractions of the class (golden, all digits 2, all digits 14, the extreme sequences \([k^2,\dots,9,4,1]\) and \([126,56,14]\), alternating digits 1 and 14). The values at \(N=q\) become constant (golden: 2.19, 2.29, 2.35, 2.34, 2.36 for \(q=233\) to \(514229\)). For \(p=1\), outside of the class, the maximum is at \(N\approx\sqrt q\) and grows: 1.95 for \(q=10007\), 2.96 for \(q=100003\).
  - Iterated sums at \(N=q\), golden fractions with \(q=13,34,89,233,610,1597,4181,10946\): \(1.94,2.42,2.75,2.94,3.08,3.18,3.21,3.25\) for opposite signs, and \(2.03\) to \(2.77\) for equal signs. The increase per unit of \(\log q\) goes from 0.50 to 0.04. So there is no \(\log q\), in agreement with (A.4). For \(p=1\) (outside of the class) the increase per unit of \(\log q\) stays at 0.14.
- `u7_block.py`: one block, 4q values of \(x\) (full grid), \(\eta=10^{-3}\), \(s=2.5\), \(\tau=0,1\), 10 fractions with \(12\le q\le2584\): \(|X|/\delta\le5.2\), \(|\mathbb X|/\delta^2\le8.9\), \(|P-1-X-\mathbb X|/\delta^3\le12.9\), and \(|P_J-1|/\delta\le5.5\) for all initial pieces \(J\). No growth with \(q\).

## 4. Required fixes (so far)

- **F1 (Lemma 1.2).** Replace "\(\le\frac1{16q}\le\frac\Delta2\)" by "\(\le\frac1{16q}\le\frac9{16}\Delta\)", "\(\|hp/q+\gamma\|\le\frac32\Delta\)" by "\(\le2\Delta\)", and \(6q_i\Delta+1\), \(6q_i+L\), \(6+\frac L{q_i}\) by \(8q_i\Delta+1\), \(8q_i+L\), \(8+\frac L{q_i}\).
- **F2 (use of \(\mathsf a\)).** \(\mathsf a(L)\) is defined for integers and is not monotone, but it is used as \(\mathsf a(2D)\), \(\mathsf a(2D_l)\), \(\mathsf a(L_i)\) with real \(D\) and with \(L\) known only up to a factor. State Propositions A.2 to A.4 with the decreasing function \(\bar{\mathsf a}(L)=6M\Lambda(L)^2\) of Lemma 1.3 instead. Nothing else changes.
- **F3 (bumps in two variables).** "size \(16B^2\)" in one variable, "size \(256B^2\)" in two variables.
