<!-- Independent blind reconstruction of the P022 claim (cloud worker bc-b504fc0a, 22 December 2026). The worker saw only the statement. Text as delivered. -->

# BLIND.md

Date and time: Tuesday, 22 December 2026, started 05:52 UTC, finished 06:13 UTC.

## 0. The statement (copied word for word)

```text
Notation. T is the unit circle with normalised Lebesgue (probability) measure m. H^infinity is the algebra of bounded analytic functions on the unit disc, identified with their boundary functions on T. H^1_0 is the space of f in L^1(T) with Fourier coefficients \hat f(k) = 0 for all k <= 0. q : L^1 -> L^1/H^1_0 is the quotient map, with the quotient norm. The pairing is <f, g> = int_T f g dm (no complex conjugate); it identifies the dual of L^1/H^1_0 with H^infinity.

Consider the following property P(n, delta, delta_1, K), where n is a positive integer, 0 < delta <= 1, delta_1 > 0 and K > 0:

"For all disjointly supported functions f_1, ..., f_n in L^1(T) with 1 >= ||f_m||_1 >= ||q(f_m)|| >= delta (1 <= m <= n), there exist functions phi_1, ..., phi_n and psi_1, ..., psi_n in H^infinity such that
 (ii) |phi_m| + |psi_m| <= 1 almost everywhere on T, for each m,
 (iii) sum_{m=1}^{n} |1 - psi_m| <= K almost everywhere on T,
 (iv) <f_m, phi_m> = delta_1 for each m."

QUESTION. Let 0 < delta <= 1. Do there exist delta_1 > 0 and a finite constant K, both depending only on delta, such that P(n, delta, delta_1, K) holds for every n?

STATEMENT TO DECIDE (it may be true or false; find out which): "For no delta in (0, 1] do such delta_1 and K exist. More precisely, there are absolute constants c > 0 and n_0 such that, whenever n >= n_0 and P(n, delta, delta_1, K) holds for some delta in (0, 1], then K >= c * delta_1 * log n."
```

## 1. Answer

**The statement is true.** Section 3 is a complete proof with \(c=1/4\), \(n_0=10\). Section 4 is a second, independent proof of the key inequality; it gives \(c=2/5\), \(n_0=1\). The answer to the QUESTION is "no" for every \(\delta\in(0,1]\).

Idea. Test \(P\) on \(f_j=n\,1_{E_j}\), where \(E_1,\dots,E_n\) are equal arcs, and put \(h_j=1-\psi_j\). Conditions (ii) and (iv) force \(\operatorname{Re}h_j\ge|\varphi_j|\ge 0\), with average at least \(\delta_1\) over \(E_j\). If an analytic function has nonnegative real part, with mass at least \(\delta_1/n\) on an arc of measure \(1/n\), then its \(L^1\) norm is at least a constant times \((\delta_1/n)\log n\): heuristically, its imaginary part decays only like 1/distance from the arc. There are \(n\) such functions, and \(\int\sum_j|h_j|\,dm\le K\) by (iii).

## 2. Conventions and textbook facts

* The letter \(m\) is reserved for the measure; the functions are numbered by \(j\). \(D\) is the open unit disc, \(\log\) is the natural logarithm, \(\|\cdot\|_1\) is the norm of \(L^1(T,m)\), and \(0\cdot\log 0:=0\).
* \(\operatorname{Log}\) is the principal logarithm on \(\{\operatorname{Re}w>0\}\), so \(|\operatorname{Im}\operatorname{Log}w|<\pi/2\) there.
* A function \(h\in H^\infty\) and its boundary function are denoted by the same letter.
* (F1) Fatou's theorem: for \(h\in H^\infty\), \(h(r\zeta)\to h(\zeta)\) as \(r\uparrow1\) for almost every \(\zeta\in T\), and the limit is the boundary function.
* (F2) Poisson formula: \(h(z)=\int_T P_z h\,dm\) for \(h\in H^\infty\), \(z\in D\), where \(P_z(\zeta)=(1-|z|^2)/|\zeta-z|^2>0\). In particular \(h(0)=\int_T h\,dm\).
* Also used: the mean value property of analytic functions, Parseval's formula, dominated convergence, and (in Section 4 only) Jensen's inequality.

## 3. Proof of the statement

Let \(n\ge1\), \(\delta\in(0,1]\), \(\delta_1>0\), \(K>0\), and suppose that \(P(n,\delta,\delta_1,K)\) holds.

### Step 1. The test functions

For \(j=1,\dots,n\) let \(\zeta_j:=e^{2\pi i j/n}\) and

\[
E_j:=\{\zeta_j e^{i\theta}:-\pi/n\le\theta<\pi/n\},\qquad f_j:=n\,1_{E_j}.
\]

The arcs \(E_j\) are pairwise disjoint and \(m(E_j)=1/n\). So the \(f_j\) are disjointly supported and \(\|f_j\|_1=1\). If \(g\in H^1_0\), then \(\int_T g\,dm=\hat g(0)=0\), hence

\[
\|f_j+g\|_1\ \ge\ \Bigl|\int_T(f_j+g)\,dm\Bigr|=\int_T f_j\,dm=1 .
\]

Therefore \(\|q(f_j)\|\ge1\), and \(\|q(f_j)\|\le\|f_j\|_1=1\) is trivial. So \(1=\|f_j\|_1=\|q(f_j)\|\ge\delta\), whatever \(\delta\in(0,1]\) is, and \(f_1,\dots,f_n\) are admissible in \(P(n,\delta,\delta_1,K)\). This is the only place where \(\delta\) enters.

### Step 2. What (ii) and (iv) give

Let \(\varphi_j,\psi_j\in H^\infty\) be the functions that \(P\) provides for these \(f_j\). Put

\[
h_j:=1-\psi_j\in H^\infty,\qquad u_j:=\operatorname{Re}h_j,\quad v_j:=\operatorname{Im}h_j\quad\text{on }T .
\]

By (ii), almost everywhere on \(T\),

\[
|\varphi_j|\ \le\ 1-|\psi_j|\ \le\ 1-\operatorname{Re}\psi_j\ =\ u_j .\tag{1}
\]

In particular \(u_j\ge0\) a.e. By (iv) and (1), since \(\delta_1>0\),

\[
\delta_1=|\langle f_j,\varphi_j\rangle|\ \le\ n\int_{E_j}|\varphi_j|\,dm\ \le\ n\int_{E_j}u_j\,dm .\tag{2}
\]

### Step 3. The key inequality

Let \(A:=\sqrt{\pi^2/4+(\log2)^2}=1.7169\ldots<1.72\).

**Claim.** If \(n\ge4\), then \(\|h_j\|_1\ge\dfrac{\delta_1}{A\,n}\log\dfrac n\pi\) for every \(j\).

Fix \(j\) and write \(h,u,v,E,\zeta_0\) for \(h_j,u_j,v_j,E_j,\zeta_j\). For \(z\in D\) we have \(\operatorname{Re}(1-\bar\zeta_0z)>0\), so

\[
\ell(z):=-\operatorname{Log}(1-\bar\zeta_0z)=\sum_{k\ge1}\frac{(\bar\zeta_0z)^k}{k}
\]

is analytic in \(D\), and \(\ell(0)=0\).

*Boundary values of \(\ell\).* If \(\zeta\in T\), \(\zeta\ne\zeta_0\), then \(1-\bar\zeta_0\zeta\) still has positive real part, so \(\ell(r\zeta)\to\ell(\zeta):=-\operatorname{Log}(1-\bar\zeta_0\zeta)\) as \(r\uparrow1\), and

\[
\operatorname{Re}\ell(\zeta)=\log\frac1{|\zeta-\zeta_0|},\qquad|\operatorname{Im}\ell(\zeta)|<\frac\pi2 .
\]

Write \(\ell_r(\zeta):=\ell(r\zeta)\) for \(0<r<1\). By Parseval, \(\|\ell_r-\ell_\rho\|_2^2=\sum_{k\ge1}(r^k-\rho^k)^2/k^2\to0\) as \(r,\rho\uparrow1\) (dominated by \(\sum1/k^2\)). So \(\ell_r\) converges in \(L^2(T)\), and by the pointwise convergence the limit is \(\ell\). Hence \(\ell\in L^2(T)\) and \(\|\ell_r-\ell\|_1\le\|\ell_r-\ell\|_2\to0\).

*Orthogonality.* We have

\[
\int_T h\,\ell\,dm=0 .\tag{3}
\]

(This says that \(h\in H^\infty\) annihilates \(\ell\in H^1_0\). A direct proof follows.) Let \(h_r(\zeta):=h(r\zeta)\). For \(0<r<1\) the function \(z\mapsto h(rz)\ell(rz)\) is analytic in \(|z|<1/r\) and vanishes at \(0\), so \(\int_Th_r\ell_r\,dm=0\) by the mean value property. Moreover

\[
\Bigl|\int_Th_r\ell_r\,dm-\int_Th\,\ell\,dm\Bigr|\le\|h\|_\infty\|\ell_r-\ell\|_1+\int_T|h_r-h|\,|\ell|\,dm\ \longrightarrow\ 0\qquad(r\uparrow1).
\]

The last integral tends to \(0\) by dominated convergence, because \(h_r\to h\) a.e. by (F1) and the integrand is at most \(2\|h\|_\infty|\ell|\in L^1(T)\). This proves (3).

*Upper bound.* Since \(\operatorname{Re}(h\ell)=u\operatorname{Re}\ell-v\operatorname{Im}\ell\), the real part of (3) gives

\[
\int_Tu(\zeta)\log\frac1{|\zeta-\zeta_0|}\,dm(\zeta)=\int_Tv\operatorname{Im}\ell\,dm\ \le\ \frac\pi2\int_T|v|\,dm .\tag{4}
\]

*Lower bound.* On \(T\) we have \(|\zeta-\zeta_0|\le2\), so \(\log(1/|\zeta-\zeta_0|)\ge-\log2\). If \(\zeta=\zeta_0e^{i\theta}\in E\), then \(|\zeta-\zeta_0|=2|\sin(\theta/2)|\le|\theta|\le\pi/n\), so \(\log(1/|\zeta-\zeta_0|)\ge\log(n/\pi)\), and \(\log(n/\pi)>0\) because \(n\ge4\). Since \(u\ge0\) a.e., (2) gives

\[
\int_Tu\log\frac1{|\zeta-\zeta_0|}\,dm\ \ge\ \log\frac n\pi\int_Eu\,dm-\log2\int_{T\setminus E}u\,dm\ \ge\ \frac{\delta_1}n\log\frac n\pi-\log2\int_Tu\,dm .\tag{5}
\]

*Conclusion.* From (4), (5) and the elementary inequality \(\frac\pi2|v|+(\log2)u\le A\sqrt{u^2+v^2}=A|h|\) (Cauchy–Schwarz in \(\mathbb R^2\)),

\[
\frac{\delta_1}n\log\frac n\pi\ \le\ \int_T\Bigl(\frac\pi2|v|+(\log2)\,u\Bigr)dm\ \le\ A\,\|h\|_1 .\tag{6}
\]

This is the Claim.

### Step 4. Summation

Integrate (iii) over \(T\), use \(m(T)=1\), and use the Claim for each of the \(n\) indices. For \(n\ge4\),

\[
K\ \ge\ \int_T\sum_{j=1}^n|1-\psi_j|\,dm=\sum_{j=1}^n\|h_j\|_1\ \ge\ n\cdot\frac{\delta_1}{A\,n}\log\frac n\pi=\frac{\delta_1}A\log\frac n\pi .\tag{7}
\]

If \(n\ge10\), then \(n>\pi^2=9.8696\ldots\), so \(\log\pi\le\frac12\log n\) and \(\log(n/\pi)\ge\frac12\log n\). Since \(2A<3.44<4\),

\[
K\ \ge\ \frac1{2A}\,\delta_1\log n\ \ge\ \frac14\,\delta_1\log n\qquad(n\ge10).
\]

This is the second sentence of the statement, with \(c=1/4\) and \(n_0=10\). Neither constant depends on \(\delta,\delta_1,K\) or \(n\).

### Step 5. The first sentence

Let \(\delta\in(0,1]\), and suppose there were \(\delta_1>0\) and \(K<\infty\) such that \(P(n,\delta,\delta_1,K)\) holds for every \(n\). By Step 4, \(\log n\le4K/\delta_1\) for every \(n\ge10\), which is false for large \(n\). So no such \(\delta_1,K\) exist, for any \(\delta\in(0,1]\). \(\qquad\blacksquare\)

## 4. A second, independent proof of the key inequality (better constants, arbitrary sets)

This section is not needed for the decision. It replaces Step 3 by a nonlinear argument that does not use the shape of \(E_j\).

**Lemma.** Let \(h\in H^\infty\), \(u=\operatorname{Re}h\), \(v=\operatorname{Im}h\) on \(T\), and \(u\ge0\) a.e. Let \(E\subset T\) be measurable with \(\lambda:=m(E)>0\), and let \(s:=\lambda^{-1}\int_Eu\,dm>0\). Then

\[
\|h\|_1\ \ge\ c_0\,\lambda\,s\,\log\frac1\lambda,\qquad c_0:=\frac1{\pi/2+2/e}=0.4335\ldots>\frac25 .
\]

*Proof.* (a) *Positivity in \(D\).* By (F2), \(\operatorname{Re}h(z)=\int_TP_zu\,dm\). Here \(P_z>0\), \(u\ge0\) a.e. and \(u\) is not a.e. zero, so \(\operatorname{Re}h(z)>0\) for all \(z\in D\). Let \(N:=\|h\|_1\). Then \(N\ge\int_T u\,dm\ge\lambda s>0\) and \(|h(0)|=|\int_T h\,dm|\le N\).

(b) *An identity.* On the closed half-plane \(\overline\Pi=\{\operatorname{Re}w\ge0\}\) put \(G(0):=0\) and

\[
G(w):=w\Bigl(\log\frac{|w|}N+i\arg w\Bigr),\qquad\arg w\in[-\tfrac\pi2,\tfrac\pi2],\quad w\ne0 .
\]

\(G\) is analytic in \(\operatorname{Re}w>0\), where it equals \(w\operatorname{Log}(w/N)\). It is continuous on \(\overline\Pi\), also at \(0\), since \(|G(w)|\le|w|(|\log(|w|/N)|+\pi/2)\); by the same estimate it is bounded on bounded subsets of \(\overline\Pi\). Hence \(G\circ h\) is bounded and analytic in \(D\), so \(G(h(0))=\int_TG(h(r\zeta))\,dm(\zeta)\) for \(0<r<1\). Let \(r\uparrow1\). By (F1) and the continuity of \(G\) on \(\overline\Pi\) the integrands converge a.e. to \(G(h(\zeta))\), and they are uniformly bounded, so

\[
\int_TG(h)\,dm=G(h(0)).\tag{8}
\]

For \(w=x+iy\in\overline\Pi\setminus\{0\}\) we have \(\operatorname{Re}G(w)=x\log(|w|/N)-y\arg w\). Since \(x\ge0\), \(\arg w\) has the sign of \(y\), so \(0\le y\arg w\le\frac\pi2|y|\). At \(w=h(0)\) we also have \(x>0\) and \(\log(|w|/N)\le0\), hence

\[
\operatorname{Re}G(h(0))\le0 .\tag{9}
\]

Taking real parts in (8) and using (9) we get (all integrands are bounded; where \(h=0\) they are read as \(0\))

\[
\int_Tu\log\frac{|h|}N\,dm\ \le\ \int_Tv\arg h\,dm\ \le\ \frac\pi2\int_T|v|\,dm\ \le\ \frac\pi2N .\tag{10}
\]

(c) *Lower bound for the left side.* Let \(\Phi(t)=t\log t\), \(\Phi(0)=0\). It is continuous and convex on \([0,\infty)\) and \(\Phi\ge-1/e\). Since \(0\le u\le|h|\), we have \(u\log(|h|/N)\ge u\log(u/N)=N\,\Phi(u/N)\) a.e. On \(T\setminus E\) use \(\Phi\ge-1/e\). On \(E\) use Jensen's inequality for the probability measure \(\lambda^{-1}1_E\,dm\). This gives

\[
\int_Tu\log\frac{|h|}N\,dm\ \ge\ \lambda N\,\Phi\Bigl(\frac sN\Bigr)-\frac Ne=\lambda s\log\frac sN-\frac Ne .
\]

With (10),

\[
\lambda s\log\frac sN\ \le\ \Bigl(\frac\pi2+\frac1e\Bigr)N .\tag{11}
\]

(d) *Conclusion.* Put \(Y:=N/(\lambda s)>0\), so \(s/N=1/(\lambda Y)\). Dividing (11) by \(\lambda s\) gives \(\log\frac1\lambda-\log Y\le(\frac\pi2+\frac1e)Y\). For all \(Y>0\) we have \(\log Y\le Y/e\) (the minimum of \(Y/e-\log Y\) is \(0\), attained at \(Y=e\)). Hence \(\log\frac1\lambda\le(\frac\pi2+\frac2e)Y=Y/c_0\), that is, \(N=\lambda sY\ge c_0\lambda s\log\frac1\lambda\). \(\blacksquare\)

**Consequence.** Steps 1 and 2 hold for every \(n\ge1\). Apply the Lemma with \(h=h_j\), \(E=E_j\), \(\lambda=1/n\) and, by (2), \(s=n\int_{E_j}u_j\,dm\ge\delta_1>0\). This gives \(\|h_j\|_1\ge c_0\frac{\delta_1}n\log n\), and summing as in Step 4,

\[
K\ \ge\ c_0\,\delta_1\log n\ \ge\ \tfrac25\,\delta_1\log n\qquad\text{for every }n\ge1 .
\]

So \(c=2/5\), \(n_0=1\) are also admissible.

## 5. Remarks (not needed for the decision)

**(a) Closed supports.** If "disjointly supported" is read as "with disjoint closed supports", replace \(E_j\) by \(E_j'=\{\zeta_je^{i\theta}:|\theta|\le0.9\pi/n\}\) and \(f_j\) by \(1_{E_j'}/m(E_j')\), where \(m(E_j')=0.9/n\). The proof of Section 3 is unchanged except that \(\int_{E_j'}u_j\,dm\ge0.9\,\delta_1/n\). It gives \(K\ge\frac{0.9}{2A}\delta_1\log n\ge\frac14\delta_1\log n\) for \(n\ge10\), since \(0.9/(2A)>0.26\).

**(b) What was used.** Only \(|\langle f_j,\varphi_j\rangle|\ge\delta_1\), (ii), and the averaged form \(\int_T\sum_j|1-\psi_j|\,dm\le K\) of (iii). Analyticity enters only through (3) (respectively (8)), and it is essential. With bounded measurable functions one could take \(\varphi_j=\delta_11_{E_j}\), \(\psi_j=1-\delta_11_{E_j}\) (\(\delta_1\le1\)) and \(K=\delta_1\).

**(c) For these \(f_j\) the order \(\log n\) is correct.** Let \(\varepsilon=1/n\), \(w_j(z)=\varepsilon/(1+\varepsilon-\bar\zeta_jz)\), \(\psi_j=1-w_j\), \(\varphi_j=\frac12w_j^2\).

* (ii): for \(|z|\le1\), \(\operatorname{Re}(1/w_j)=1+\varepsilon^{-1}\operatorname{Re}(1-\bar\zeta_jz)\ge1\), i.e. \(\operatorname{Re}w_j\ge|w_j|^2\). So \(|\psi_j|^2=1-2\operatorname{Re}w_j+|w_j|^2\le1-|w_j|^2\le(1-\frac12|w_j|^2)^2\), and \(|\varphi_j|+|\psi_j|\le1\).
* (iv): \(\langle f_j,\varphi_j\rangle\) is real and independent of \(j\) by symmetry, and tends to \(\frac1{4\pi}\int_{-\pi}^{\pi}(1-it)^{-2}dt=\frac1{2(1+\pi^2)}\approx0.046\). So for large \(n\), after multiplying \(\varphi_j\) by a constant in \((0,1]\), (iv) holds with \(\delta_1=1/25\).
* (iii): on \(T\), \(|1+\varepsilon-\bar\zeta_j\zeta|\ge\max(\varepsilon,|\zeta-\zeta_j|)\), and \(|\zeta-\zeta_j|\ge\frac2\pi\cdot\)(angular distance). The \(k\)-th nearest of the points \(\zeta_j\) (\(k=0,\dots,n-1\)) has angular distance at least \(\pi k/n\) from \(\zeta\). So \(\sum_j|1-\psi_j|\le1+\sum_{k=1}^{n-1}\frac1{2k}\le\frac12(3+\log n)\).

## 6. Numerical checks

These are sanity checks in floating point, not part of the proof.

**6.1. Both key inequalities on random functions (closed forms, Gauss quadrature, no FFT).** The script below draws 3000 functions \(h(z)=\sum_kc_k\frac{1+r_k\bar\tau_kz}{1-r_k\bar\tau_kz}+i\beta\) (\(c_k>0\), \(\tau_k\in T\), \(1-r_k\) down to \(10^{-6}\)) and arcs of measure \(1/n\), \(4\le n<10^6\). It tests (3), (4), (6), (8), (10) and the Lemma. For the Lemma, \(E\) runs through all superlevel sets of \(u\), which are the worst sets of given measure.

```python
import numpy as np
rng = np.random.default_rng(2)
A, c0 = np.hypot(np.pi/2, np.log(2)), 1/(np.pi/2 + 2/np.e)
x0, w0 = np.polynomial.legendre.leggauss(16)

def nodes(centres, scales, cuts):            # Gauss nodes and weights for dm, mesh graded at the centres
    p = [np.linspace(0, 2*np.pi, 801), np.mod(cuts, 2*np.pi)]
    for t, g in zip(centres, scales):
        d = g*2.0**np.arange(-3, 40); d = d[d < np.pi]
        p += [(t + d) % (2*np.pi), (t - d) % (2*np.pi), [t]]
    p = np.unique(np.concatenate(p)); a, b = p[:-1, None], p[1:, None]
    return ((a + b)/2 + (b - a)/2*x0).ravel(), ((b - a)/2*w0).ravel()/(2*np.pi)

e1 = e2 = 0.0; s1 = s2 = q1 = q2 = np.inf
for _ in range(3000):
    J = rng.integers(1, 6)
    c, t = rng.exponential(size=J), rng.uniform(0, 2*np.pi, J)
    gap = 10**rng.uniform(-6, -0.05, J); r = 1 - gap
    beta = rng.normal()*rng.choice([0, .1, 1, 10])
    n = int(10**rng.uniform(0.61, 6))                                   # 4 <= n < 10^6
    t0 = (t[0] + rng.normal()*rng.choice([0, 1/n, 1])) % (2*np.pi)      # centre of the arc E, m(E) = 1/n
    x, w = nodes(np.append(t, t0), np.append(gap, 1e-9), np.array([t0 - np.pi/n, t0 + np.pi/n]))
    z = np.exp(1j*(x[:, None] - t))
    h = ((1 + r*z)/(1 - r*z)) @ c + 1j*beta                             # analytic, Re h > 0
    h0 = c.sum() + 1j*beta                                              # h(0)
    u, v, N = h.real, h.imag, (abs(h)*w).sum()                          # N = ||h||_1
    # first proof: el = boundary values of -Log(1 - conj(zeta_0) z)
    y = np.mod(x - t0, 2*np.pi)
    el = -np.log(2*np.sin(y/2)) + 1j*(np.pi - y)/2
    s = n*(u*w)[(y < np.pi/n) | (y > 2*np.pi - np.pi/n)].sum()          # mean of u over E
    e1 = max(e1, abs((h*el*w).sum())/N)                                 # (3)  int h el dm = 0
    s1 = min(s1, (np.pi/2*(abs(v)*w).sum() - (u*el.real*w).sum())/N)    # (4)  slack
    q1 = min(q1, A*n*N/(s*np.log(n/np.pi)))                             # (6)  ratio, must be >= 1
    # second proof: h log(h/N); E = every superlevel set of u (worst sets of given measure lam)
    e2 = max(e2, abs((h*np.log(h/N)*w).sum() - h0*np.log(h0/N))/N)      # (8)
    s2 = min(s2, (np.pi/2*(abs(v)*w).sum() - (u*np.log(abs(h)/N)*w).sum())/N)          # (10) slack
    o = np.argsort(-u); lam = np.cumsum(w[o]); mass = np.cumsum((u*w)[o])
    ok = (lam > 1e-7) & (lam < 0.99)
    q2 = min(q2, (N/(c0*mass*np.log(1/lam)))[ok].min())                 # Lemma, ratio, must be >= 1
print("first proof : error in int h el = 0: %.1e, slack %.3f, min ratio %.3f" % (e1, s1, q1))
print("second proof: error in identity:     %.1e, slack %.3f, min ratio %.3f" % (e2, s2, q2))
```

Output:

```text
first proof : error in int h el = 0: 1.8e-08, slack 0.072, min ratio 1.554
second proof: error in identity:     9.6e-06, slack 0.152, min ratio 1.882
```

Both slacks are nonnegative and both ratios are at least 1, as they must be. In 25-digit arithmetic, with the mesh also refined at the zeros of \(\operatorname{Im}h\), the relative error of (8) was below \(10^{-25}\) in three examples.

**6.2. FFT test (other code, other function classes).** I took 1600 random positive \(u\) on a grid of \(2^{15}\) points: Poisson sums, exponentials of trigonometric polynomials, smoothed indicators of arcs, squared moduli of polynomials. The analytic completion was computed by FFT, and \(E\) ran over superlevel sets and random arcs with \(\lambda=2^{-1},\dots,2^{-12}\). There were 38400 tests of the Lemma and no violation; the smallest ratio \(\|h\|_1/(\lambda s\log\frac1\lambda)\) was 0.884, against \(c_0=0.4335\). A numerical minimisation of the same ratio over sums of three Poisson kernels plus constants, for \(\lambda\) between \(10^{-6}\) and \(1/2\), found no value below 0.769.

**6.3. The extremal problem by convex optimisation.** Let \(V(n)\) be the minimum of \(\|h\|_1\) over analytic \(h\) with \(\operatorname{Re}h\ge0\) and \(n\int_E\operatorname{Re}h\,dm=1\), \(E\) an arc of measure \(1/n\). The proofs say \(nV(n)\ge\frac1A\log\frac n\pi\) (\(n\ge4\)) and \(nV(n)\ge c_0\log n\). A second-order cone program (cvxpy with the solver Clarabel, polynomials of degree 48 to 512, grids of 192 to 2048 points) gave:

| n | n V(n), computed | (1/A) log(n/π) | c_0 log n |
|---|---|---|---|
| 4 | 1.896 | 0.141 | 0.601 |
| 8 | 2.353 | 0.544 | 0.902 |
| 16 | 2.798 | 0.948 | 1.202 |
| 32 | 3.244 | 1.352 | 1.503 |
| 64 | 3.690 | 1.756 | 1.803 |

The computed minimum grows by about 0.446 = 0.643·log 2 per doubling of n, which fits growth like 0.643·log n. This slope is above the two proved slopes 1/A = 0.582 and c_0 = 0.434.

**6.4. The full problem (ii)–(iv) for the test functions of Step 1.** The constraints are convex and invariant under rotation by \(2\pi/n\) (with a shift of the index) and under \(g(z)\mapsto\overline{g(\bar z)}\). By averaging one may assume \(h_j(z)=h_*(\bar\zeta_jz)\), \(\varphi_j(z)=\varphi_*(\bar\zeta_jz)\), where \(h_*,\varphi_*\) have real Taylor coefficients. The smallest possible \(K\) was computed by a cone program (degree 48 to 384); the solutions were re-evaluated on a 4 times finer grid, where (ii) was exceeded by at most \(3\cdot10^{-4}\).

| n | K_min/δ_1 for δ_1 = 0.05 | δ_1 = 0.3 | δ_1 = 0.7 | proved: (2/5) log n |
|---|---|---|---|---|
| 2 | 1.710 | 1.741 | 1.829 | 0.277 |
| 4 | 2.614 | 2.700 | 2.943 | 0.555 |
| 8 | 3.701 | 3.893 | 4.493 | 0.832 |
| 16 | 4.921 | 5.270 | 6.428 | 1.109 |
| 32 | 6.213 | 6.761 | 8.635 | 1.386 |
| 64 | 7.531 | 8.300 | 10.992 | 1.664 |

All values are above the proved bound. For δ_1 = 0.05 and 0.3 the increments per doubling of n level off (1.32 and 1.54 at the last step), as for a multiple of log n. (In the first run the solver broke down for n = 16 and 32; after setting matrix entries below \(10^{-12}\) to zero all cases ran. A few runs carry the solver's flag "optimal_inaccurate".)

**6.5. The explicit functions of Remark 5(c).** For n = 4, 64, 1024, 16384 the computed supremum of \(\sum_j|1-\psi_j|\) is 1.42, 2.35, 3.24, 4.12. This is below \(\frac12(3+\log n)\) = 2.19, 3.58, 4.97, 6.35 and above \(c_0\delta_1\log n\) = 0.04, 0.09, 0.14, 0.19 with the computed \(\delta_1=\langle f_j,\varphi_j\rangle\) = 0.072, 0.048, 0.046, 0.046. So there is no contradiction with the lower bound.

## 7. Rereading as a hostile referee

*Changes made while rereading.* (1) My first argument was only the one in Section 4. It normalised by \(|h(0)|\) and quoted "\(h\ne0\) a.e. on \(T\)" to define \(\log h\) on \(T\). Neither is needed: \(N=\|h\|_1\) is the better normalisation, and \(G\) is continuous at \(0\). (2) I then found the shorter linear argument of Section 3 and made it the main proof. (3) The restriction \(n\ge4\) in Step 3 is now explicit, because (5) uses \(\log(n/\pi)>0\).

*Objections checked.*

1. *Sign in (4).* Test with \(\zeta_0=1\), \(h(z)=1+z\): \(u=1+\cos\theta\), \(v=\sin\theta\), \(\operatorname{Re}\ell=\sum\cos(k\theta)/k\), \(\operatorname{Im}\ell=\sum\sin(k\theta)/k\). Then \(\int u\operatorname{Re}\ell\,dm=\frac12=\int v\operatorname{Im}\ell\,dm\), as (4) says.
2. *\(h_j(0)\) need not be real, and an imaginary constant may be added to \(h_j\).* This is harmless in (3), because \(\ell(0)=0\). In (9) the term \(-\operatorname{Im}h(0)\arg h(0)\) is \(\le0\), which is the favourable sign.
3. *\(\ell\) is unbounded.* It lies in \(L^2(T)\), \(h\) is bounded, and the passage \(r\uparrow1\) in (3) is justified there.
4. *Degenerate \(\psi_j\)* (for example a unimodular constant, where \(u_j\) might vanish). Excluded by (2), since \(\delta_1>0\). Other constants \(\psi_j\) are allowed and cause no problem.
5. *Normalisation.* \(m(T)=1\) is used in (7), \(m(E_j)=1/n\) in Step 1, and the half-length \(\pi/n\) of \(E_j\) in (5). The factors \(n\) and \(1/n\) cancel in (7), so exactly \(\log n\) remains.
6. *Quotient norm.* \(H^1_0\) requires \(\hat g(0)=0\), which is what gives \(\|q(f_j)\|=1\). So the example is admissible even for \(\delta=1\).
7. *Quantifiers.* \(P\) says "for all \(f\) there exist \(\varphi,\psi\)". The bound (7) holds for every choice of \(\varphi_j,\psi_j\) satisfying (ii)–(iv) for this one family \(f_j\), so no better choice can avoid it.
8. *Exceptional null sets.* There are finitely many functions for each \(n\), so (ii) and (iii) hold off one null set.
9. *\(\delta_1>1\).* Then \(P\) never holds, since \(|\langle f_j,\varphi_j\rangle|\le\|f_j\|_1\|\varphi_j\|_\infty\le1\), and the claim is vacuous.
10. *Numbering.* The property as given has no item (i), and nothing beyond (ii)–(iv) was used.

I found no remaining gap.

## 8. Verdict

**VERDICT: RECONSTRUCTED.** The statement is true and completely proved: \(K\ge\frac14\delta_1\log n\) for \(n\ge10\) (Section 3), and \(K\ge\frac25\delta_1\log n\) for all \(n\ge1\) (Section 4). The answer to the QUESTION is "no" for every \(\delta\in(0,1]\).