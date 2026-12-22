# The local bound cannot be $CN$: first proof (lattice of zeros)

Helper file of `AUDIT.md`, 22 December 2026. AI-generated (Grok Build), checked numerically, not read by a specialist.
Written before `BLIND.md` was opened. Section 5 of `AUDIT.md` now has a shorter proof with another example; this one is kept
because the two examples are independent of each other.

Notation of Theorem 2 of `CONSTRUCTOR.md`: $\Gamma=\{|z|<1/2,\ f=0,\ \nabla f\ne0\}$, $M_0=\max_{|z|\le1}|f|$, and the smallest admissible
exponent is $N=1+\log(M_0/\max_{|z|\le1/4}|f|)$.

**Remark.** There are $c>0$ and harmonic functions $f$ (so $q=0$) with exponents $N\to\infty$ in Theorem 2 and
$\int_\Gamma|k_0|\,ds\ge cN\log N$.

*Proof.* Let $A$ be a large constant, $n$ large, $d=An^{-1/2}$, and let $b_1,\dots,b_m$ be the points in $D_{1/2}$ of a square lattice of mesh $d$
that contains 0; $m\le n$. Put $P(z)=e^{-inz}\prod_j(z-b_j)$, $L=P'/P=-in+S$, $S=\sum_j(z-b_j)^{-1}$, and $f_\beta=\mathrm{Re}(e^{i\beta}P)$.

1. On $\{f_\beta=0\}$ the argument of $P$ is constant, so the unit tangent is $\pm\bar L/|L|$ and $|k_0|=|\mathrm{Im}(L'\bar L^2)|/|L|^3$. As
   $|\nabla\arg P|=|L|$, the coarea formula gives
   $$\frac1\pi\int_0^\pi\Big(\int_{\Gamma(f_\beta)}|k_0|\,ds\Big)d\beta=\frac1\pi\int_{D_{1/2}}\frac{|\mathrm{Im}(L'\bar L^2)|}{|L|^2}\,dA.$$
2. Let $D(b,d/2)\subset D_{1/2}$ for a zero $b$, and $\varrho=|z-b|\le d/2$. Comparing sums with integrals,
   $|S|\le1/\varrho+C/d^2=1/\varrho+Cn/A^2$ and $|S'+(z-b)^{-2}|\le Cd^{-2}\log(C/d)$. In the ring $C_1/n<\varrho<\varrho_1:=\frac d2(\log\frac1d)^{-1/2}$ we get
   $|S|\le\varepsilon n$ with $\varepsilon=1/C_1+C/A^2$, hence $|\bar L^2/|L|^2+1|\le4\varepsilon$, and the integrand is at least $|\mathrm{Im}\,L'|-4\varepsilon|L'|$. With
   $\Lambda=\log(\varrho_1n/C_1)$ the ring has $\int|\mathrm{Im}(z-b)^{-2}|dA=4\Lambda$ and $\int|z-b|^{-2}dA=2\pi\Lambda$, and the error term integrates to at
   most $C$. So the ring contributes at least $(4-8\pi\varepsilon)\Lambda-C\ge2\Lambda-C$ if $C_1$ and $A$ are large. For large $n$, $\Lambda\ge\frac14\log n$.
3. There are at least $c_An$ such zeros, with disjoint rings. So the mean in step 1 is at least $c'_An\log n$, and some $\beta$ has
   $\int_{\Gamma(f_\beta)}|k_0|\,ds\ge c'_An\log n$.
4. $N\le Cn$ for every $\beta$: $M_0\le e^n(3/2)^m$. Since $P(0)=0$, the Borel–Carathéodory inequality gives
   $\max_{|z|\le1/8}|P|\le2\max_{|z|\le1/4}|f_\beta|$, and $\max_{|z|\le1/8}|P|\ge e^{-n/8}8^{-m}$, because a monic polynomial of degree $m$ has maximum at
   least $\varrho^m$ on a disc of radius $\varrho$.
5. So $\int|k_0|\,ds\ge cN\log N$, and $N\to\infty$ by Theorem 2 (ii). $\square$

**Numerical values** for $A=1$, $\beta=0.3$ (`local_examples_lattice.txt`; the values for $n\le200$ were recomputed with the constructor's
marching-squares code, `lattice_crosscheck_out.txt`, and agree within 0.5 percent). In the computation the lattice is shifted by
$(0.37+0.21i)d$ and all its points with $|z|<0.55$ are used; the proof uses a lattice through 0 and the points in $D_{1/2}$. This makes no
difference for the order of growth.

| $n$ | 25 | 50 | 100 | 200 | 400 |
|---|---|---|---|---|---|
| $N$ | 43.9 | 86.6 | 170.6 | 340.2 | 679.1 |
| $K=\int_\Gamma\lvert k_0\rvert ds$ | 67.2 | 159 | 357 | 784 | 1720 |
| $K/N$ | 1.53 | 1.84 | 2.10 | 2.31 | 2.53 |
| $K/(N\log N)$ | 0.40 | 0.41 | 0.41 | 0.39 | 0.39 |
