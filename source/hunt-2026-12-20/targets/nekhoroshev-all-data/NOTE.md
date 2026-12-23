# NOTE, target nekhoroshev-all-data (P191)

**Statement attacked.** NLS on the circle without parameters, \(iu_t+u_{xx}=\varphi(|u|^2)u\), \(\varphi\) real analytic near 0. The theorems with sub-exponential stability times (Liu-Xiang, Nonlinearity 37 (2024) 075020, Theorem 2.1; Bernier-Faou-Grebert, Ann. PDE 6 (2020), Theorem 2.2) hold for *most* small data. Sheet P191 lists the case of *all* small data as open. Decide it in the Gevrey and analytic norms \(\|(e^{a|n|^s}u_n)\|_{\ell^p}\), \(a>0\), \(0<s\le1\).

**Claim to prove.** NO as soon as \(\varphi''(0)\ne0\): for every \(A>1\), \(\delta>0\) and all small \(\varepsilon\) there is a trigonometric polynomial \(u_0\) with norm \(\le\varepsilon\) whose solution has norm \(\ge A\varepsilon\) at some time \(t\le\varepsilon^{-4-\delta}\); at later polynomial times the norm can exceed \(\varepsilon^{-B}\), for every \(B\).

**Why this is not constant-chasing.** The question is qualitative: "all" or "most", exponential-type or polynomial times. The factor \(A\) is arbitrary, and the norm of the solution even becomes large.

**Plan.**
1. Resonance of degree six with five modes, \(\{N,0,0\}\leftrightarrow\{m,n_+,n_-\}\), in the scale \(K\): \(n_+=K\xi\), \(n_-=K(1-\xi)\), \(m=K(\xi^2-\xi)\), \(N=m+K\). The three low modes \(0,n_+,n_-\) have equal amplitudes \(\rho\); then the twist \(\lambda|v_n|^2\) of the cubic term cancels.
2. The low modes are closed under resonances of degree six. The mode \(N\) is forced by \(\bar v_0^2v_{n_+}v_{n_-}v_m\) only.
3. One Duhamel step on the time scale \(\tau\rho^{-4}\), \(\tau\) small: \(|v_N|\approx6|\mu|\tau\eta\), \(\eta=|v_m|\). The weight ratio \(w_N/w_m\) is a negative power of \(\varepsilon\).
4. The twist produced by \(\eta\) itself is harmless when \(w_m\ge w_{n_+}^2/\varepsilon\). This is possible for every \(0<s\le1\) when \((\xi-1)^s>2\).

**Obstacles seen in advance.** (a) uniformity of the normal form in the modes (solved: only the unweighted \(\ell^1\) norm enters); (b) resonances of degree six that produce other modes from the low ones (solved by an elementary lemma); (c) the terms of order \(\lambda^2\) in the normal form (they carry a factor \(k^{-2}\) when all modes are multiples of \(k\)); (d) Dirichlet conditions: the zero mode is not available (use a translated resonance).

---

# Corrections to CONSTRUCTOR.md (that file is frozen, sha256 1f92c201...)

None of these is an error in the proofs of Theorems 1 to 3. All of them are taken into account in `papers/p191-small-analytic-data-nls-circle.tex`.

1. **4.4(1), open sets.** Precise argument: apply Theorem 1(i) with \(\varepsilon/2\), \(4A\), \(\delta/2\). The datum satisfies \(\|u_0\|\le\varepsilon/2\) and \(w_N|u_N(T)|\ge2A\varepsilon\). The number \(u_N(T)\) depends continuously on \(u_0\in\ell^1\), and \(\ell^1\) is controlled by \(\|\cdot\|_{a,s,p}\). So all data in a small ball around \(u_0\), inside \(\{\|\cdot\|<\varepsilon\}\), also grow to \(\ge A\varepsilon\).
2. **Section 7, Sobolev norms.** For polynomial weights \(w_m\le Cw_{n_+}^2\) for all \(K\ge1\) and all \(\xi\), because \(m=K(\xi^2-\xi)\le K^2\xi^2\). So \(w_m\ge E^2/\varepsilon\) is impossible for small \(\varepsilon\) (not only "for large K and fixed xi").
3. **Section 7, P136.** The sentence "the same is true with polynomial weights \(\langle n\rangle^{2\sigma}\)" is only a sketch. It is dropped in the paper.
4. **"Exponent 4 is optimal"** is proved for \(p=1\) only (Theorem 2). For \(0<s<1\) and \(1<p<\infty\) it is true as well: these norms satisfy \(\|f*g\|\le C\|f\|\|g\|\), because \(x^s+y^s-(x+y)^s\ge(2-2^s)y^s\) for \(x\ge y\ge0\) (Hölder). So it holds in the norm of Liu and Xiang.
5. **Lemma 4(a)** really fails at some non-generic rational points, for example \((\zeta,\xi)=(1/2,7/2)\), as the lemma allows.
6. **Theorem 1(iv)** does not exclude stability of all data with a larger loss of the strip (\(\vartheta\le\vartheta_s\); for \(s=1\): factor \(\le6/7\)). In particular it does not exclude the analogue of Faou-Grébert (loss \(2\rho\to\rho/2\)). Theorem 4 below closes this gap.
7. **References.** Haus-Thomann: Dyn. Partial Differ. Equ. 10 (2013), 157-169. Haus-Procesi: Comm. Math. Phys. 354 (2017), 1101-1132. Both are refereed.
8. **Literature that should be quoted.** (a) Bernier-Camps-Grébert-Wang, DCDS 44 (2024) 3398-3442, arXiv:2310.16476, Section 1.2 ask for the all-data version: "Finally, we'd obviously like to obtain a result that is valid for any small initial condition and not just for almost any small initial data." (b) Biasco-Massetti-Procesi, CMP 375 (2020) 2089-2153, arXiv:1810.06440, Theorem 3 (Gevrey stability): all data, random multiplier, norm \(\le2\delta\) in the same Gevrey space. In Section 1 they note for \(V=0\) and the quintic term: "one can exhibit orbits in which the Sobolev norm is unstable in times of order \(\delta^{-4}\), see [GT], [HP]". (c) Yu-Li arXiv:2610.29307 (preprint): with almost every even potential from a family, all small Gevrey data are stable for \(\exp(cL^2/\log L)\).

# New: Theorem 4 (arbitrary loss of the strip). NOT covered by the audit of CONSTRUCTOR.md

**Statement.** Let \(\varphi''(0)\ne0\), \(a>0\), \(0<s\le1\), \(1\le p\le\infty\). For all \(\vartheta\in(0,1)\) and \(B>0\) there are \(C,\varepsilon_0>0\) such that for every \(0<\varepsilon\le\varepsilon_0\) there is a trigonometric polynomial \(u_0\) with \(\|u_0\|_{a,s,p}\le\varepsilon\) and \(\|u(t)\|_{\vartheta a,s,p}\ge\varepsilon^{-B}\) for some \(0<t\le\varepsilon^{-C}\). One can choose \(u_0\) odd, and one can choose it even. Consequence for \(s=1\): for \(0<b'<b\) there are data bounded by \(\varepsilon\) in the strip \(|{\rm Im}\,z|\le b\) whose solution exceeds \(\varepsilon^{-B}\) in the strip \(|{\rm Im}\,z|\le b'\) at a polynomial time. So the theorem of Faou-Grébert (all small analytic data, random potential, loss of the strip) has no analogue without the potential.

**Proof.** Complete in Section 8 of the paper (chains of \(J\) five-mode resonances with a common set of low modes of equal amplitude; Lemmas 12 to 14, Proposition 15). It uses Lemma 5 and Steps 1 to 3 of the proof of Proposition 8 (Lemma 1 and Proposition 3 in CONSTRUCTOR.md).

**Checks (not used in the proof).** `scripts/check_chain.py`, `scripts/check_chain.out`: exact enumeration of (K1), (K2) for J=2 (periodic: \(\xi=(4,5)\); odd: with \(\zeta=1/11\); \((16/5,7/2)\) with \(\zeta=1/7\); \((13/4,18/5)\) with \(\zeta=1/17\)) and J=3 (periodic): no violation, always six tuples "up" and six "down"; there are violations at some non-generic points, as the lemma allows. `scripts/nls_chain.c`, `scripts/sim_chain_rho0.*.out`: PDE simulation with \(\lambda=\mu=1\), modes 72 -> 84 -> 91: \(|u_{91}|=0.98\,\eta\) at t=3600 for \(\rho=0.1\).

**Confidence:** high. Needs its own audit.

---

# Referee reading of BLIND.md (12:43 to 12:50 UTC, sha256 57f2deee...)

I read every section line by line. **I found no error.** The proof is complete for Theorem 1 (i)-(iv), Theorem 2 and Theorem 3 (odd and even data).

What is different from my proof:

1. *One explicit configuration* for all three cases: \(\{r\kappa,-r\kappa,m\}\leftrightarrow\{-\kappa,-\kappa,N\}\), \(m=\frac12(r^2-3)\kappa\), \(N=m+2\kappa\), \(r\) odd. This is my resonance with \(\zeta=-\frac12\) and \(\xi=(r+1)/2\). No genericity is needed. The paper now contains it as a remark at the end of Section 7, with a short proof for all odd \(r\ge7\) (`scripts/check_explicit.py`: exact check for all odd \(r\) from 7 to 401; it fails for \(r=3,5\)).
2. *Normal form:* Birkhoff normal form of the Galerkin systems, with constants that do not depend on the cut-off, instead of differentiation by parts.
3. *Times:* the system of the two high modes is followed for the whole time of exchange \(\frac\pi{12|\mu|}\rho^{-4}\). The paper mentions this time in Section 9 (simple model, not used in the proofs).
4. *Loss of the strip:* its constant for \(s=1\) is 72/85 instead of 6/7. Theorem 4 of the paper contains both, so the paper does not mention it.

# The paper after the first complete version of AUDIT.md (version of 13:19 UTC)

`papers/p191-small-analytic-data-nls-circle.tex`, sha256 5e2016203a98c9129f547e251f465a37e221b3bde849451d50e907316ee618c4, and `.pdf`, sha256 e6bdbf298554d0a364216f3fb93873c9ebd78324f9d0fba207a2f8560170f07a, 23 pages. A diff with `audit/paper-6f04c4d3.audited.tex` shows: the statements of Theorems 1 to 4 and all proofs in Sections 2 to 8 are unchanged. Numbers of theorems, lemmas and equations are unchanged, too.

**Difference to the version of 13:10 UTC (sha256 8b5746ef..., copy `audit/paper-8b5746ef.tex`):** one sentence in Section 9, the description of the simple two-mode model. Nothing else.

| AUDIT.md, Section 7 | What was done |
|---|---|
| 1 scope, title | New title with "cubic-quintic". Abstract and Section 1.1: one question, \(\varphi''(0)\ne0\), Gevrey and analytic norms, nothing about the conjecture itself. |
| 2 loss of width | Section 1.3: true for every fixed factor (Theorem 4); \(C\) depends on \(B\) and on the factor; much weaker norms are not excluded. |
| 3 exponent 4 | Only for \(p=1\); for \(0<s<1\), \(1<p<\infty\) by Remark 10; "In the other cases we do not prove that the exponent is optimal." |
| 4 ambiguous sentences | "does not hold for all data", "contains unstable data". |
| 5 Bambusi 1999 | Abstract, Sections 1.1 and 1.6: Corollary 1.4 with its statement, Corollary 6.4, and why there is no contradiction. |
| 6 credits | Section 1.1: Bernier-Camps, Camps, Bourgain-Kaloshin, Yu-Li (Section 2), Bourgain 2000, p. 2. Section 1.5: Haus-Procesi 2015, Bourgain-Kaloshin, the example at the end of Bourgain 2000 (from the zbMATH review). Theorem 1(iii) is called an easy variant of Grebert-Thomann and is not counted as new. "No earlier proof" instead of "no statement". |
| 7 Sobolev norms | Section 1.6: Bernier and Camps expect the failure. |
| 8, 9 | Already done in the first version. |
| 10 simulation for odd data | Not in the paper. |
| 11 \(k_0=1\) | Remark without a number at the end of Section 4. |
| remarks (a) to (e) on the draft | All done. |

New besides the audit: integrable case with a source (Maspero, Nonlinearity 31 (2018), Corollary 1.3; read at the cited place) in Section 1.3.

**For the auditor. Not yet seen by anybody else:**
(1) the remark at the end of Section 4 (\(k_0=1\), the coefficients are exactly \(\mu\); it is your remark in a slightly more general form; exact check for all 11766 non-trivial resonant 5-tuples with \(|n_i|\le9\) in `scripts/check_explicit.py`);
(2) the remark at the end of Section 7 (explicit configuration, with proof);
(3) the simple model in Section 9 (\(|v_N|=\eta|\sin(6\mu\rho^4t)|\); it agrees with the computed values within 0.5 percent; it neglects the influence of \(\eta\) on the low modes and on the frequencies, and for \(\lambda\ne0\) also the parts \(\lambda^2c_{n_1\dots n_5}\) of the coefficients);
(4) the new text in the abstract, in Sections 1.1, 1.3, 1.5, 1.6 and in "Provenance" and "Sources".

# Stronger form of Theorem 4 (version of 13:44 UTC, for the final comparison by the auditor)

`papers/p191-small-analytic-data-nls-circle.tex`, sha256 1c135cf890430ff5c3d071698ba29a7d9a9d6c3259a7aa13a493dee1867ac441, and `.pdf`, sha256 7d9ce6bfcf8765c74eb858f388edbb753bae2905e6b6d53f0295d2a6ac75bd25, 24 pages.

**New Theorem 4** (proposal of the auditor, AUDIT.md, Section 10). For all \(\vartheta\in(0,1)\), \(B>0\), \(\delta>0\) and all small \(\varepsilon\) there is a trigonometric polynomial \(u_0\) with \(\|u_0\|_{a,s,p}\le\varepsilon\) and \(\|u(t)\|_{\vartheta a,s,p}\ge\varepsilon^{-B}\) for some \(0<t\le\varepsilon^{-4-\delta}\); also odd or even. Before: \(t\le\varepsilon^{-C}\), \(C=C(B,\vartheta)\).

**My own derivation. I agree with the proposal.** Only the order of the choices in Section 8.4 changes.

1. Fix \(r>2^{1/s}\) with \(4/(r^s-2)<\delta\), and \(\xi_j=1+rM_{j-1}\). Then \(\alpha_j=1/r\) for all \(j\), and \(M_j-M_{j-1}=\frac1{r(1+rM_{j-1})}\ge\frac1{r(1+r)M_{j-1}}\). So \(M_J^2\ge1+\frac{2J}{r(1+r)}\to\infty\) for this fixed \(r\).
2. Fix \(J\) with \(\vartheta M_J^s-1>(B+2)(1-2r^{-s})\).
3. At \(\zeta=0\): \(L_0=1/r\), \(\gamma=1-2r^{-s}>0\), \(G=\vartheta M_J^s-1>(B+2)\gamma\), \(4L_0^s=4r^{-s}<\delta\gamma\) (this is \(4<\delta(r^s-2)\)), \(\alpha_j=1/r<\frac12\). All inequalities are strict, so they hold in a neighbourhood, and there is a generic rational point there (with \(\zeta>0\) for odd and even data).
4. The constants \(\tau_0,c_0,c_1,k_0\) of Proposition 15 depend only on \(\varphi\) and \(J\). \(J\), \(r\), \(\zeta\), \(\xi_j\), \(q\) are fixed before \(\varepsilon\to0\). So the constants do not depend on \(\varepsilon\).
5. Time: \(T=\tau_0\kappa^4E^4\varepsilon^{-4}\) with \(E^4=e^{4aK^s(L_0+\zeta)^s}\le(e^{C_1}/\varepsilon)^{4(L_0+\zeta)^s/\gamma}\), and the exponent is less than \(\delta\). So \(T\le\varepsilon^{-4-\delta}\) for small \(\varepsilon\). Growth and the conditions of Proposition 15: as before.

`scripts/check_strong.py` (output `check_strong.out`; a sanity check, not used in the proof): the recursion and the lower bound for \(M_J\) exactly in 72 cases, and the five inequalities at 37 sets of parameters and at 111 nearby points. No violation. 35 further sets were skipped, because \(J\) is too large for the loop.

**Changed places** (compare with the copy `audit/paper-5e201620.tex`). The numbers of the theorems, lemmas and equations are unchanged, and so are the statements of Theorems 1 to 3, all lemmas and propositions, and Sections 2 to 7 and 8.1 to 8.3.

| Place | Change |
|---|---|
| Abstract | Growth beyond \(\varepsilon^{-B}\) at some time \(t\le\varepsilon^{-4-\delta}\), also with a smaller constant \(a\). |
| Section 1.2 | Sentence before Theorem 4; Theorem 4 with a new title; after it: it contains Theorem 1 (i), (ii), (iv), also for odd and even data (not (iii)); new paragraph on the sharp change at the exponent 4 for \(p=1\), and by Remark 10 for \(0<s<1\), \(1<p<\infty\). |
| Section 1.3 | "All data with a loss of the strip": time \(\varepsilon^{-4-\delta}\); the sentence on \(C\) is deleted. |
| Section 1.4 | Two sentences on the time, the growth and the order of the choices. |
| Section 1.5 | One sentence: the time \(\varepsilon^{-4-\delta}\). |
| Section 1.6 | Optional item (a): Giuliani (DCDS 41 (2021), Theorem 2.3) and Maspero-Murgante (ARMA 250 (2026), Theorem 1.1); both read at the cited place. |
| Section 8.4 | "The numbers r and J" and "The other parameters"; (8.13) also contains \(4(L_0+\zeta)^s<\delta\gamma\); "All these choices are independent of \(\varepsilon\)"; the last lines on \(T\). |
| Section 9 | Optional item (b): the chain (3,4) has \(\alpha_1=\frac12\), on the boundary of (8.6); (K1) and (K2) hold for it by direct computation. |
| Provenance, "Audit" | Theorem 4 was audited in full; the audited form had the time \(\varepsilon^{-C}\); who proposed and who checked the exponent \(4+\delta\). |
| References | Two new entries, [Giu21] and [MM26]. |

**Open until the comparison is done:** the sentence "The same agent read the changed places and found no error" in Provenance is true for the version of 13:19 UTC. For the places in this table it still has to be confirmed.

`SHEET-TEXT.md` has the same change, and:
- the README paragraph has the wording of AUDIT.md, Section 12;
- the date for `recorded_results.yaml` is the time of the final AUDIT.md in Pacific time (05:31);
- the remark for the sheet P136 now says that the statement on the actions (Proposition 8) was only audited. BLIND.md does not contain it. The earlier text said "reconstructed" for the whole remark, and this was too much.

# Not claimed: \(\varphi''(0)=0\)

Between 12:08 and 12:43 I looked at the case that \(\varphi''(0)=0\) and \(\varphi\) is not affine. I stopped when the coordinator asked for no new results. Nothing of it is in the paper, and nothing is claimed.
