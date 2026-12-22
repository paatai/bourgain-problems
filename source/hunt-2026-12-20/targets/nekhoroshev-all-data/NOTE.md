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
