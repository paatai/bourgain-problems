# Notes on uniformity in \(q\) of Theorem D (P185)

22 December 2026. AI-generated (Grok Bot using Grok Build). **Notes, not a proof, not audited.** They come from the author of `CONSTRUCTOR-4-bulk.md` and are meant for the author of `CONSTRUCTOR-5-uniform.md`. Notation of that file and of `AUDIT-4-bulk-B.md`, Section 6: \(\eta=q^2\varepsilon\), \(\delta=s\sqrt\eta\), blocks of \(q\) steps, \(X_I=\sum_IW_n\), \(\mathbb X_I=\sum_{m<n\in I}W_nW_m\).

## 1. The logarithms: what is free for almost every \(\alpha\)

- By Borel–Bernstein, for almost every \(\alpha\) there are infinitely many \(k\) with \(a_{k+1}\ge k\log k\), so \(\eta\log q\) can be made small. But \(\eta\log^2q\) cannot (\(\sum k^{-2}<\infty\)). An error \(s^3\sqrt\eta\,(\log q)^{1/2}\) per cell is harmless, an error \(s^3\sqrt\eta\log q\) is not.
- The cheap bound is just not enough. Suppose \(|X_I|\le C\delta(|I|/q)^{1/2}\). The binary tree and \(\mathbb X_{I\cup J}=\mathbb X_I+\mathbb X_J+X_JX_I\) give \(|\mathbb X_I|\le C\delta^2\frac{|I|}q\log|I|\) (every level of the tree gives \(\delta^2|I|/q\)). Then the third order per block is \(C\delta^3\log q\), and the cell error is \(s^3\sqrt\eta\log q\). So one really has to save in the second order sums, see Section 2.
- Mean squares over \(x\) are free of logarithms (Parseval), but they do not help in a single cell. In one cell the frequency \(f\) moves only over an interval of length \(\frac1q\), and a trigonometric polynomial of degree \(q\) does not average there. So mean squares give good bounds for most cells \(K\), and the cone argument needs all cells.

## 2. A short way to (B3): only products of smooth one-dimensional sums

Let \(\alpha\) be as in Section 6 of the audit: \(a_{k-j}\le M(1+j)^2\). For \(D\le q\) let \(\mathcal A_D=1+\#\{0<h\le4D:\|h\alpha\|\le\frac1D\}\). The points \(h\alpha\), \(h\le4D\), are separated by at least \(c/q_{i+1}\) if \(q_i\le4D<q_{i+1}\). So \(\mathcal A_D\le C\max(a_i,a_{i+1})\le CM(1+\log\frac qD)^2\).

*Smooth sums.* For a smooth cut-off \(\phi_D\) on an interval of length \(D\) (\(|\phi_D^{(k)}|\le C_kD^{-k}\)), Weyl differencing and Poisson summation (or repeated partial summation) in the free variable give
\[
\Bigl|\sum_n\phi_D(n)e(\tfrac\alpha2n^2+xn)\Bigr|\le C\sqrt{D\mathcal A_D},\qquad \sum_{0<|h|\le D}\Bigl|\sum_n\phi_{D'}(n)e(h\alpha n+\cdot)\Bigr|\le C_kD'\Bigl(\frac D{D'}\Bigr)^{k}\mathcal A_D^{C_k}\quad(D'\ge D). \tag{1}
\]
(Second estimate: \(\|h\alpha\|\ge\frac c{D\mathcal A_D}\) for \(0<h\le D\), and the points are separated.)

*First order.* Decompose \(\mathbf 1_I\) in smooth pieces of length \(D=2^i\) at distance \(\sim D\) from the nearer end. The sum over \(D\le|I|\) of \(\sqrt{D\mathcal A_D}\) is at most \(C\sqrt{|I|}(1+\log\frac q{|I|})\).

*Second order.* The domain is the triangle \(m_0\le m<n\le n_0\). Use a smooth Whitney decomposition with respect to its three sides. Let \(r=n-m\sim D\). By symmetry consider only the pieces that are nearer to the side \(m=m_0\) than to \(n=n_0\), and let \(m-m_0\sim D_1\).

1. *\(D_1\le D\)* (near the corner \(m=m_0\), away from the diagonal): the cut-off is a function of \(\frac{m-m_0}{D_1}\) and \(\frac nD\). It can be taken as a product (or it is a rapidly convergent sum of products). Then the sum is a product of two smooth Gauss sums, for both signs \(\sigma'=\pm\sigma\): it is at most \(C\sqrt{D\mathcal A_DD_1\mathcal A_{D_1}}\). The sum over dyadic \(D_1\le D\le|I|\) is at most \(C|I|(1+\log\frac q{|I|})^C\), *without* \(\log|I|\).
2. *\(D_1\ge D\), \(\sigma'=-\sigma\)*: for fixed \(r\) the sum over \(m\) is a smooth geometric sum with ratio \(e(\pm r\alpha)\). By (1) it is at most \(CD_1(D/D_1)^k\) after summation over \(r\sim D\), up to \(\mathcal A\)-factors. The sum over \(D\le D_1\le|I|\) is again at most \(C|I|(\dots)^C\).
3. *\(D_1\ge D\), \(\sigma'=\sigma\)*: put \(t=n+m\), so \(n^2+m^2=\frac12(r^2+t^2)\), \(t\equiv r\) mod 2. For each parity the sum is a product of a smooth Gauss sum in \(r\) (length \(D\)) and one in \(t\) (length \(D_1\)), so it is at most \(C\sqrt{D\mathcal A_DD_1\mathcal A_{D_1}}\). (With \(r=2r'+\iota\), \(t=2t'+\iota\) the quadratic coefficient is again \(\alpha\) times an integer, here \(\frac{\alpha}{2}\cdot2r'^2\); replace \(\mathcal A_D\) by the same number for \(2\alpha\).) The dyadic sum is geometric again.

So (B3) follows, with a constant that depends on \(M\) only. The linear phases \(e(\pm\vartheta n)\) are allowed everywhere, they only change \(x\). I have not written down the details of the partition of unity.

*Remark.* For \(p=1\) (last partial quotient \(q\)) a term \(\delta^2\log q\) in \(\mathbb X_I\) is real: if a resonance point is the end point of \(I\), the paired terms \(\frac1{n-n_\bullet}\) add up on one side. They cancel only with the neighbouring block. So a restriction on the last partial quotients, or a separate treatment, is needed for this method.

## 3. The drift per block, and why it does not depend on \(K\)

Freeze the frequency \(f\) in one block (\(\alpha\to p/q\), \(x\) fixed). For the pair \(\sigma'=-\sigma\) with \(\varsigma'=-\varsigma\) and fixed \(r=n-m\), the mean over \(n\) in a period \(q\) of \(e(\theta_n-\theta_{n-r})\) is 0 unless \(q\mid r\). For \(r=kq\) it is \(e(kq\cdot\text{frequency})=e(k(u+\cdot))\), a quantity without \(p\), without the \(\beta_j\) and without \(K\). The sum over \(k\ge1\) (in the sense of the coboundary \(g\)) gives \(\frac12+\frac i2\cot\), so (B1). The change of \(u\) inside the range of the sums costs a factor \(\eta\) and a derivative: \(\delta^2\eta|u-u_\bullet|^{-2}\) per block, and \(\frac{\delta^2}{T\sqrt\eta}=\frac{s^2\sqrt\eta}T\) in the cell. This is harmless.

The amplitudes \(A_\nu(u)\) of the block matrix: \(X_k=\delta\sum_\nu A_\nu(u_k)e(\varphi_\nu(k))\), where \(A_\nu(u)\) is, up to a factor \(e(\cdot)\) with bounded derivative, \(q^{-1/2}\sum_{n<q}e(\theta^{(0)}_n+n\frac uq+\dots)\). So \(A_\nu\) and \(A_\nu'\) are bounded by the first order estimate (partial summation for the factor \(\frac nq\)). At the resonance \(|A_\nu|=1\) by \(|\beta_j|=q^{-1/2}\).

## 4. What does not work

- *Finitely many averaging transformations on the original steps:* \(\sum_{n\in\mathcal C_K}|W_n|\sim\sqrt q\) for fixed \(\eta\), and the second transformation needs conditions like \(q^4\varepsilon\) small. With crude bounds and three transformations one gets at best \(\varepsilon\le q^{-3}\log^{-C}q\). This would give a set of \(\alpha\) of Hausdorff dimension \(\frac23\), not almost every \(\alpha\).
- *Comparison of resolvents as in `CONSTRUCTOR-2-edges.md`:* the step from the energy shell to the rest is small, \(\|(QH_0Q-E)^{-1}QVP\|\le CA\sqrt\eta\), without logarithm. But \(\|V(QH_0Q-E)^{-1}\|\) is of order \(\lambda q/\rho\), which is not small, because all \(q\) momenta at distance \(\frac jq\) are coupled with strength \(\lambda q^{-1/2}\) each. So the Neumann series converges only because of cancellation in \(\sum_j\frac1je^{i(b_j+b_{m-j})}\), and these are the iterated sums again. At the edges this problem does not appear, because there \(\lambda q\) is small. So this route does not save anything.

## 5. Density of states of the excluded set

Agreed with the warning in the audit: \(q\sqrt\lambda\to\infty\). At the end points \(E\) of \(\mathcal X_\rho(q)\) Lemma 1 bounds the rotation in the interaction picture by \(C(\rho,A_1)\) per cell, so \(|N_\lambda(E)-N_0(E)|\le\frac{C}{\ell}=\frac{C\eta}q\). The sum over the \(2q+1\) intervals is at most \(2\rho+C(\rho,A_1)\eta\). For energies near \(\pm2\) (where \(\sin\kappa<c\)) use only \(N_\lambda(\{|E|>2-c'\})\le C\sqrt{c'}\).

## 6. Numerics (floating point, `special.c`, 1000 cells, 30 energies with \(|E|\le1.5\), \(\rho=0.1\))

`bulk/unif.out`. For \(\eta=0.01\): mean of \(L/L_*\) between 0.95 and 1.12 for \(p/q=\frac8{13},\frac{21}{34},\frac{55}{89},\frac{144}{233},\frac1{34},\frac1{89}\), \(A=8\) and \(12\); minimum 0.32 to 0.63, maximum 1.31 to 1.46, no trend in \(q\). For \(\eta=0.0025\), \(A=8\): 0.90 to 1.21 (\(q=34\)) and 0.87 to 1.28 (\(q=89\)). So the deviation depends on \(\eta\) and not on \(q\).
