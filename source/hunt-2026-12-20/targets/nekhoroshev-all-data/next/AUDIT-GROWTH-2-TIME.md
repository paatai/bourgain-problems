# Hostile audit of the polynomial time bound (GROWTH-2: Theorem 2 and its Corollary)

Auditor: the AI agent that wrote `AUDIT-GROWTH-2.md`. 22 December 2026, about 17:25 to 18:35 UTC. One CPU core, no git command, no file of the author changed.

Object: `frozen/GROWTH-2-frozen-1709.md`, sha256 `704458849a626fb03df81fca6a9888adb828a63b25d989953d8bdb4e221e1673` (checked twice). [G] is `frozen/GROWTH-frozen-1601.md`, which I audited before (valid). My scripts and downloads are in `audit-growth-2-time/`.

**Verdict: VALID WITH MINOR FIXES.** The proofs of Theorem 2, of the Corollary and of Theorem 3 are correct. All fixes concern section 5 of the claim (literature, relation to the recorded questions). Two of them are mandatory (section 8).

The three most serious issues:

1. *The sentence on novelty is false.* "The searches for [G] found no growth theorem of this kind on the circle at all" cannot stay. It contradicts [G, section 5], where Giuliani 2021 and Maspero–Murgante are listed (growth by any factor from small data for other equations on the circle). It also overlooks works that neither text cites: the half-wave equation (Gérard–Grellier 2012, growth by any factor from small data) and the Szegő-type equations, where even one smooth solution grows faster than every power of the time (Xu 2014, Gérard–Grellier 2017, Thirouin 2019). New, as far as I can find, is the result for \(iu_t+u_{xx}=f(|u|^2)u\) with a fixed \(f\).
2. *The Corollary is about a supremum over a ball, not about a solution.* For the cubic Szegő equation on the circle there is a family of data near one point for which such a supremum grows like a power of the time, although every solution of the family is bounded (Gérard–Grellier 2010). So the Corollary must never be presented as "power growth of a solution" or as progress on P151 or P152.
3. *The time bound is polynomial only in form.* The constant \(C\) that the construction gives is larger than \(10^{31000}\) in the four cases that I computed, and \(b>648\). This is not an error, but a public text should not suggest a realistic time.

## 1. Claim as stated

> **Theorem 2.** Let \(\sigma>3\) and \(b=\frac{648\,\sigma}{\sigma-3}\). There is a constant \(C\ge1\), depending only on \(\varphi\) and \(\sigma\), such that for all \(0<\delta\le1\) and all \(A\ge1\) there are a trigonometric polynomial \(u_0\) and a time \(0<T\le C\,A^{b}\,\delta^{-4}\) such that the solution \(u\) of (NLS) with \(u(0)=u_0\) exists for all times, \(\|u_0\|_{H^\sigma}\le\delta\) and \(\|u(T)\|_{H^\sigma}\ge A\,\delta\). One can choose \(u_0\) odd, and one can also choose \(u_0\) even.

> **Corollary.** […] For \(0<\delta\le1\) and \(T\ge C\delta^{-4}\): \(\sup\{\|u(t)\|_{H^\sigma}:0\le t\le T,\ \|u(0)\|_{H^\sigma}\le\delta\}\ge\delta\,(\delta^4T/C)^{1/b}\) […]. So, if for one \(\delta\in(0,1]\) there are \(\theta\) and \(C_\delta\) with \(\|u(t)\|_{H^\sigma}\le C_\delta(1+|t|)^\theta\) for all these solutions and all \(t\), then \(\theta\ge1/b\).

(NLS) is \(iu_t+u_{xx}=\varphi(|u|^2)u\) on \(\mathbb T\), \(\varphi\) real analytic near 0, \(\varphi'(0)=0\ne\varphi''(0)\).

Precise and complete as stated. \(C\) does not depend on \(\delta\), on \(A\) or on the parity. The equation is fixed, only the datum depends on \(\delta\) and \(A\).

## 2. Does it answer a recorded question?

| Sheet, quotation | Theorem side | Result |
|---|---|---|
| P151 (secondary source): "Are there solutions in dimension 2 or higher with unbounded growth of \(H^s\)-norm for \(s>1\)?" | dimension 1; for each \(A\) another solution; finite growth | not answered |
| P151, further quotation (PNAS 2002): "Problem. True growth of Sobolev norms for \(s>1\) ? Remark: Possible powerlike growth in IVP for 1D nonlinear wave equations of the form […] No such examples are known for NLSs." | a power of \(T\) as a lower bound for a supremum over a ball; the solution depends on \(T\) | closest contact, but not an example of the kind meant there (one solution of an initial value problem) |
| P152 (secondary source): "the growth should be subpolynomial in time, that is, \(\lVert u(t)\rVert_{H^s}\ll t^{\varepsilon}\lVert u(0)\rVert_{H^s}\) for \(t\to\infty\), for all \(\varepsilon>0\)" | for this equation and \(\sigma>3\) the constant cannot be the same for all data in a ball | not answered: the conjecture is for a fixed datum and, according to the secondary sources, for dimension two or higher |
| P122: "\(\lVert u(t)\rVert_{H^s}<C^{\lvert t\rvert}\), for some \(C>1\) depending on the initial data. A natural problem is whether this is the "true" behavior or only a crude estimate" | no statement for one solution | not answered |
| P191 (stability time for small data, cubic–quintic equation) | needs \(\varphi'(0)=0\) | not touched |

On the quantifiers in P152: X. Chen, arXiv:2612.24938v2, page 1, reports display (5.10) of Bourgain's survey as \(\|u(t)\|_{H^s}\lesssim t^\varepsilon\|u(0)\|_{H^s}\) "as \(t\to\infty\), with \(u_0\in H^s(\mathbb T^2)\) fixed and the implicit constant independent of \(t\)". So the constant may depend on the datum. This is again a secondary source, but it is the most explicit one that I know.

The claim says all this correctly ("What the Corollary does not say", "Relation to the recorded questions"). Only the PNAS remark is missing there.

## 3. Step-by-step check

Every line of sections 0 to 4 was read at least twice, and all constants were recomputed by hand.

| No. | Place | Result | Remark |
|---|---|---|---|
| 1 | (1.1)–(1.3) | OK | With \(E_0=u^2\), \(E_1=u^2-t^2\), \(E_2=-t^2-2ut\), \(E_3=-t^2-ut\): \(E_0+2E_3=E_1+E_2\), \(E_0^2+2E_3^2=E_1^2+E_2^2\). (1.3) is also correct for \(\kappa=0\). |
| 2 | (1.4), transfer of [G, Lemmas 1–3] | OK | only homogeneous relations are transferred; the Jacobian is positive, so the map is open |
| 3 | (1.5) | OK | at least five non-zero components |
| 4 | (1.6), Lemma 8 | OK | with \(n=8J+2\le10J\): \(n^2+n^5+2n^6\le3n^6\). The proof of [G, Lemma 4] uses only functions given by five or six entries |
| 5 | Lemma 9 (a) | OK | (i)–(vii); all ten unordered cases of the table; \(E_0=u^2\) is itself a square, needs its own argument (vii) and has it |
| 6 | Lemma 9 (b) | OK | \(\kappa=4,2,0\); \(x=-y_i\) and \(F=0\) are covered |
| 7 | Lemma 10 | OK | 33 points, 34 intervals; \(33+34+102=169\le170\) |
| 8 | Lemma 11 | OK | Gauss's lemma; \(\deg\Delta\le8\) |
| 9 | Proposition 12, step 1 | OK | factors \(1.52,\ 2.63,\ 1.42\), and 3 is allowed |
| 10 | Proposition 12, step 2 | OK | \((1.02\cdot10^7)^9=1.195\cdot10^{63}\); needed \(L\ge3.6\cdot10^{65}J^{38}(R^2+J)\), chosen \(10^{66}J^{38}(R^2+J)\) |
| 11 | Proposition 12, step 3 | OK | \(F=0\), that is \(n=n'\), is counted; one point serves (C1), (C2), (C3) and both choices of \(\Lambda_*\) |
| 12 | 2.1 | OK | global existence from mass and energy, for both signs of \(\varphi''(0)\); \(\sqrt3+2\le4\), \(12.05\le13\) |
| 13 | 2.2 | OK | no small divisors: \(\Omega\) is an integer, so \(\lvert\theta_\Omega\rvert\ge1/(\lvert\mu\rvert\varrho^4)\) |
| 14 | 2.3 | OK | (2.10): \(l+l'=1\) is excluded by (C1), \(l+l'=2\) has the coefficient 0 by (C3) |
| 15 | 2.4 | OK | all conditions follow from (2.1) |
| 16 | Lemma 14 | OK | \(72-8798/1600-0.02=66.48\ge66\); \(33/6400-1/200=1/6400\) |
| 17 | 2.6 | OK | \((0.0707107-0.001)^2=0.0048596\ge1/210\) |
| 18 | 3.1 | OK | \(J\le CA^{2/(\sigma-3)}\), \(M_*\le CJ^{81}\), \(W\le CJ^{82}\) |
| 19 | 3.2 | OK | \(220N/212.1\ge N\); \(0.99\cdot2A^2\ge A^2\) |
| 20 | 3.3 | OK | \(J\kappa_0^4\le CJ^{324\sigma-3}\), \(J\varrho_*^{-4}\le CJ^{393}\), \(b=2\cdot324\sigma/(\sigma-3)\) |
| 21 | Corollary | OK | the datum depends on \(T\) |
| 22 | Theorem 3 | OK | \(A_0\le8J\), \(8^4=4096\), \(G\le\exp(CJ^5)\) |

No gap and no error in the mathematics.

## 4. The seven places of attack

### (1) Lemma 9: configurations for which \(F\) is a square

*By hand.* With \(\pi,\pi_1,\pi',\pi_1'\in\{0,1\}\) there are ten unordered cases, and the table lists exactly the solutions. The integrality of \(p''\) is needed only in the first row, and the text uses it there. (Without it the circle \(\pi''+\pi_1''=\pi''^2+\pi_1''^2\) would remain.) The dangerous cases are those with \(n_2=n_2'\). For \(E_1,E_2,E_3\) the argument with two linear factors that are not proportional works. For \(E_0=u^2\) it would fail, and (vii) gives a separate argument with the coefficient vector. The hypothesis \(x\notin\{y_i\}\) is used in (vii) and in (b). Without it (b) is false, because \(x=y_3\) gives \(F=(y_1-y_2)^2\) for all signs. Step 3 of Proposition 12 treats this case separately and correctly.

*Second proof, by computer, for all \(J\).* `configurations.py` classifies all configurations in exact arithmetic (equal labels, equal indices, all signs, \(x=-y_i\)). If \(F\) is not \(\gamma\cdot\)square on one line, then it is not \(\gamma\cdot\)square as a polynomial. The few configurations that remain were factorized.

| \(J\) | configurations with signs | \(F=\gamma P^2\), \(\gamma\ge0\) | \(F=\gamma P^2\), \(\gamma<0\) |
|---|---|---|---|
| 1 | 1 650 | 10 | 96 |
| 2 | 17 442 | 20 | 318 |
| 3 | 76 050 | 30 | 668 |
| 4 | 222 530 | 40 | 1 146 |

Those with \(\gamma\ge0\) are exactly five families \((x;y_1,y_2,y_3)\), for each \(r\) and each common sign:
\((M_{r-1};M_r,g_r,g_r)\), \((M_r;M_{r-1},\alpha_r,\beta_r)\), \((\alpha_r;M_r,g_r,g_r)\), \((\beta_r;M_r,g_r,g_r)\), \((g_r;M_{r-1},\alpha_r,\beta_r)\). By (1.2) both roots are in the chain. Mixed signs do not occur.

This is enough for every \(J\). A configuration contains at most four labels, so at most four indices occur. Put \(u_r=0\) for the indices that do not occur, and renumber the others. This is a ring homomorphism to a chain with \(J\le4\), it keeps different labels different, and it maps \(\gamma P^2\) to \(\gamma\tilde P^2\). So (b) for \(J\le4\) implies (b) for all \(J\). In (a) the image must be in one of the five families. If \(M_j\) and an index \(i>j+1\) occur in a configuration whose image is in the first, second or fifth family, keep one unused index \(s\), \(j<s<i\). Then the image is not in the list, a contradiction. So \(j=i-1\), and the roots are given by (1.2). For \(J=5,6,7\) without signs I also ran the classification directly: exactly \(5J\) configurations.

*Even and odd data.* The proof for \(\Lambda_*=\Lambda\cup(-\Lambda)\) is complete. (C1) and (C2) come from the version with signs of [G, Lemma 4], and (C3) from part (b).

### (2) Lemma 10: square values of a polynomial

The constants do not depend on the coefficients. They come only from three facts: there are at most 33 division points; a third difference of a function with values in \((0,H]\) is at most \(4H\); the divided difference times \(\prod(y_j-y_i)\) is an integer.

- Double roots are harmless, because zeros of \(F\) are division points. So \(h=\sqrt F\) is smooth on each open interval.
- \(N\ne0\) is really used: \(N=0\) on an interval with \(F>0\) means that \(h\) is there a polynomial of degree at most 2. This is excluded because \(F\) is not a square.
- \(N^2-64\lambda^2F^5\ne0\): the degrees are \(5l\) and at most \(6l-6\). This is correct for \(l=1,2,3,4\).
- Degree 2 is included. For integer coefficients the true number is much smaller, but the lemma is valid.
- \(\lambda=H^{2/3}L^{-2}\le1\) is equivalent to \(H\le L^3\), and this holds in the box.

Test: 25 polynomials, among them polynomials with double roots and polynomials close to squares. The count is at most \(8.8\cdot10^{-4}\) of the bound, and \((y_3-y_0)^6\max|h'''|\ge6\) holds for all 55 quadruples.

### (3) Lemma 11 and Proposition 12: the count

- The variable \(v\) and the polynomial \(\Delta\) depend only on the configuration. So the union over the configurations is a finite union with explicit constants.
- \(|\mathfrak B_1|\le3.2\cdot10^7J^6L^{2J}\) and \(|\mathfrak B_2|\le(10J)^4\cdot510H^{1/9}L^{2/3}L^{2J}\). With \(H=300J^2(R^2+J)L^2\) the second bound is \(L^{2J+8/9}\) times a power of \(J\) and \(R\). So a power of \(J\) is enough for \(L\), and no exponential dependence on the number \(2J+1\) of variables appears. This was my main suspicion, and it is not justified.
- \(|\mathfrak B_1\cup\mathfrak B_2|\le\frac34|\mathfrak B|\). So one point satisfies (C1), (C2), (C3) at the same time, for \(\Lambda\) and for \(\Lambda\cup(-\Lambda)\).
- \(M_*=100J^2R^2L^2=10^{134}J^{78}R^2(R^2+J)^2\le4\cdot10^{134}J^{81}\) for \(R^2\le J\).

Test in the real box (numbers with 137 to 193 digits): (1.10), \(F\le H^2\) and all counting inequalities for \((J,R)\) from \((1,3)\) to \((5940,3)\); complete enumeration of all relations with at most two outside entries at 39 random points with \(J\le5\). There is no violation of (C1), (C2), (C3).

(C3) is a real restriction. In small boxes it fails often (\(J=1\) with signs: at 250 of 400 points for \(L=2\), at 17 for \(L=30\), at 0 for \(L=1000\)). For \(J=2\), \(u_r\le6\), \(t_r\le7\) there are 89 chains with (C1) and (C2), and none of them has (C3).

### (4) The transport without Gronwall; the exponents

- *Formula (2.10).* \(\sum_{n\notin\Lambda_*}\bar z_n\mathcal R(z)_n=\frac13\sum l'\,\mathfrak m\), and the exchange of the two triples gives \(\frac1{6i}\sum(l'-l)\,\mathfrak m\). I also checked it by brute force on random finite sets. The point of the proof is that relations with one outside entry on each side only move mass between outside modes. So with (C3) the outside mass is conserved up to cubic terms and small errors, and no factor \(e^{CJ^5}\) appears.
- *Order of the estimates.* The bounds (2.4) for all times come from conservation laws, before any bootstrap. The bootstrap in 2.3 uses only \(\|v\|_1<10J\) and \(Y<\varrho^3\) and improves both. There is no circle.
- *Lemma 14.* All constants are correct. Numerically, at \(J=400\), with an error term chosen to push \(\sum_jj|z_j|^2\) down: \(\sum_jj|z_j|^2=0.1248\,J\eta^2\) (needed: \(0.005\,J\eta^2\)). Even with an error \(10^9\) times larger than (2.13) allows, this number is still \(0.1248\).
- *Exponents.* \(J\le CA^{2/(\sigma-3)}\) needs \(\sigma>3\) exactly where the text says so (choice of \(R\)). \(T\approx J\kappa_0^4\delta^{-4}\) with \(\kappa_0\approx M_*^\sigma/J\) and \(M_*\le CJ^{81}\) gives \(b=4\sigma\cdot81\cdot\frac2{\sigma-3}\). I computed \(N,R,J,M_*,W,T\) for \(\sigma=3.5,4,6,20\) and \(A=1,\dots,10^{160}\). All inequalities of section 3 hold, and the slope of \(\log T\) against \(\log A\) tends to a number slightly below \(b\) (for \(\sigma=4\): 2582, and \(b=2592\)).
- *Size of \(C\).* For \(|\mu|=\delta=A=1\) the time in the proof is \(10^{62365}\), \(10^{40961}\), \(10^{31128}\), \(10^{62163}\) for \(\sigma=3.5,4,6,20\). So the \(C\) of this proof is at least that large.

### (5) From the resonant system to the equation

- The amplitude \(\varrho_*=c_8J^{-16}W^{-1}\ge cJ^{-98}\) is small only like a power of \(A\). So the second term of \(\max(J^{324\sigma-3}\delta^{-4},J^{393})\) is harmless.
- The solution is global for both signs of \(\varphi''(0)\), because \(\|U\|_1\) stays below \(r_1/2\) by mass and energy. \(\varphi\) is needed only near 0.
- The terms of order 7 and higher of an analytic \(\varphi\) are in \(\mathcal W^\sharp\) and cost \(C\varrho^2J^7\) per unit of \(\tau\). This is part of condition (2.13).
- Direct test with the equation itself (split step, no resonant system used): a chain with \(J=1\) that satisfies (C1)–(C3), up to \(\tau=2\), which is 160 times \(J/80\). The mass outside the five modes stays below \(3.6\cdot10^{-10}\varrho^2\) for \(\varrho=0.12\) and does not grow. For a chain without (C3) it stays below \(1.1\cdot10^{-6}\varrho^2\) up to \(\tau=4\) and does not grow either. This agrees with the last remark of section 5 of the claim (detuning), which is not used in the proof.

### (6) The Corollary

- *Which solutions.* Global solutions whose data are trigonometric polynomials, and one may restrict to odd or to even ones. For every \(T\) there is another solution.
- *Which supremum.* Over the data in the ball of radius \(\delta\) around 0 and over \(0\le t\le T\). It is not the size at the time \(T\) of one solution. The ball is centred at 0. A category argument for unbounded orbits would need such a statement near a dense set of data, and this is not proved.
- *Such a supremum can grow although every solution is bounded.* P. Gérard and S. Grellier (Ann. Sci. Éc. Norm. Supér. 43 (2010), 761–810, Corollary 5 and Remark 3): for the cubic Szegő equation on the circle and data \(z+\varepsilon\) every solution stays bounded in \(H^s\), \(s>\frac12\), but \(\|u^\varepsilon(t^\varepsilon)\|_{H^s}\ge K(t^\varepsilon)^{2s-1}\) with \(t^\varepsilon\to\infty\), also with arbitrarily small data. This is the best argument against any reading of the Corollary as growth of a solution.
- *Upper bound, integers.* D. Berti, F. Planchon, N. Tzvetkov, N. Visciglia, Theorem 1.2: \(\|u(t)\|_{H^k}\le C\|u_0\|_{H^k}+Ct^{\frac{k-1}2+\varepsilon}\) for \(\|u_0\|_{H^1}\le R\), integers \(k\ge1\), \(p\ge2\), with \(\varepsilon=0\) if 3 does not divide \(k\). \(C\) depends only on \(k,p,R,\varepsilon\). So the comparison in the claim is correct for the defocusing quintic equation and integers \(\sigma\ge4\). For \(p=2\) the authors say that they recover a result of Bourgain (Ergodic Theory Dynam. Systems 24 (2004), 1331–1357).
- *Upper bound, real \(\sigma\).* V. Sohinger (Differential Integral Equations 24 (2011), 653–718, Theorem 1.1): \(\|u(t)\|_{H^s}\le C(1+|t|)^{2s+}\|u(0)\|_{H^s}\) for \(iu_t+u_{xx}=|u|^{2k}u\), \(k\ge2\), real \(s\ge1\), where \(C\) is a continuous function of energy and mass. So a polynomial upper bound that is uniform on balls exists for every real \(\sigma>3\).
- *Dimension two.* M. Guardia and V. Kaloshin, Theorem 1 (\(\|u(T)\|_{H^s}\ge\mathcal K\|u(0)\|_{H^s}\), \(T\le\mathcal K^c\)) already implies that on \(\mathbb T^2\) the constant in the conjectured bound cannot be independent of the datum. They add that this does not contradict Bourgain's conjecture. The Corollary is the analogue on the circle for the quintic equation. It is stronger in one point: the data stay in a small ball of \(H^\sigma\).

### (7) Theorem 3

Correct. It is not needed any more. I suggest to drop it, or to keep it as a remark of three lines.

## 5. Computations rerun

Mine (own code, in `audit-growth-2-time/`):

| Script | Content | Result |
|---|---|---|
| `identities.py` | all identities, the table of Lemma 9 solved completely, \(h'''\), \(64c_4^3F\) | all correct |
| `configurations.py` | classification in section 4 (1) | as claimed |
| `lemma10_test.py` | section 4 (2) | no violation |
| `box_check.py` | section 4 (3) | no violation in the real box |
| `small_c3.py` | smallest chains with and without (C3) | (C3) is a real restriction |
| `lemma14_check.py` | (2.10) by brute force; Lemma 14 at \(J=400\) with errors | as claimed |
| `exponents.py` | parameters of section 3 with 200 digits | as claimed |
| `pde_long.sh` | the equation itself, up to \(5\cdot10^7\) time steps | no growth outside the chain |

The author's scripts `growth2_checks.py`, `growth2_lemmaA.py`, `growth2_c3test.py` were rerun from a copy. The output is identical (`author_scripts_rerun.out`), and the numbers in section 7 of the claim agree with it.

## 6. Literature check for the time bound

Done on 22 December 2026: OpenAlex (papers citing Giuliani 2021, Giuliani–Guardia 2022 and two others; five full-text searches), 23 queries of the arXiv listing (newest hit: 18 December 2026), web searches. The lists are in `audit-growth-2-time/refs/`. For Bourgain 1995 and Kuksin 1997 see `AUDIT-GROWTH-2.md`, section 5.

### 6.1 The circle, other equations

*From small data, finite growth by any factor.*

- P. Gérard, S. Grellier, *Effective integrable dynamics for a certain nonlinear wave equation*, Anal. PDE 5 (2012), 1139–1155, arXiv:1110.5719, Corollary 1. Half-wave equation \(iu_t-|D|u=|u|^2u\), \(s>1\): there are data \(u_0^n\to0\) in every \(H^r\) with \(\|u^n(t^{(n)})\|_{H^s}\simeq\|u_0^n\|_{H^s}\big(\log\frac1{\|u_0^n\|_{H^s}}\big)^{2s-1}\). In their section 3 the data are \(\epsilon(e^{ix}+\delta')\), the growth factor is \(\simeq A=\delta'^{-(2s-1)}\), and the time is \(\frac{\pi}{2\epsilon^2\delta'}\). So the time is a power of \(A\) and \(1/\epsilon\), but only for \(\delta'\ge C/\log\frac1\epsilon\), that is, for data that are exponentially small in a power of \(A\). The norm stays small. This is one fixed semilinear equation.
- F. Giuliani, *Transfers of energy through fast diffusion channels in some resonant PDEs on the circle*, Discrete Contin. Dyn. Syst. 41 (2021), 5057–5085, arXiv:2009.04228. Theorem 2.3: \(iu_t-\Delta u+V_N*u+\cos(Nx)|u|^2u=0\), \(\|u(0)\|_s\le\delta\), \(\|u(T)\|_s\ge\mathcal K\), \(T=O(N^s\|u(0)\|_s^{-2})\), and \(T\lesssim(\mathcal K/\delta)^6\) if \(\mathcal K=\delta^{-\alpha}\), \(\alpha>1\). Theorem 2.2 is similar for a wave equation. The potential and the nonlinearity depend on \(\delta\) and \(\mathcal K\).
- A. Maspero, F. Murgante, *One dimensional energy cascades in a fractional quasilinear NLS*, Arch. Ration. Mech. Anal. 250 (2026), article 3, arXiv:2408.01097. Theorem 1.1: one fixed equation \(\partial_tu=-i|D|^\alpha u+|u|^2u_x\), \(0<\alpha<1\), \(\|u(0)\|_s\le\delta\), \(\|u(T)\|_s\ge\mathcal K\) for all \(\delta\le1\le\mathcal K\). The theorem has no time bound. But the last lines of the proof give \(\|u(0)\|_s\le C\epsilon^\theta\) and \(\|u(T)\|_s\ge c\,\epsilon^{-\theta}\) with \(T\le C\epsilon^{-2}\log\epsilon^{-1}\) for all small \(\epsilon\), with a fixed \(\theta=\theta(s)>0\). So \(T\) is bounded by a power of \(\mathcal K/\delta\), and the analogue of the Corollary holds for this equation. (This consequence is mine. They do not state it.)
- B. Langella, A. Maspero, F. Murgante, S. Terracina, arXiv:2604.08343 (2026, preprint), Theorem 1.2: the same for periodic gravity water waves with constant vorticity, with \(T\sim\epsilon^{-2}\log\epsilon^{-1}\).

*One solution with unbounded norm.*

- H. Xu, Anal. PDE 7 (2014), 717–731, arXiv:1307.5284, Theorem 1.3: \(iu_t=\Pi(|u|^2u)+\alpha(u|1)\), \(\alpha>0\), exponential growth of a smooth solution for every \(s>\frac12\). (Already in the sheet P122.)
- P. Gérard, S. Grellier, *The cubic Szegő equation and Hankel operators*, Astérisque 389 (2017), arXiv:1508.06814, Theorem 1: for the cubic Szegő equation there is a dense \(G_\delta\) set of smooth data with \(\|u(t_n)\|_{H^s}/|t_n|^M\to\infty\) for all \(s>\frac12\) and all \(M\).
- J. Thirouin, Trans. Amer. Math. Soc. 371 (2019), 3673–3690, arXiv:1710.01512, Theorem 1: exponential growth for a quadratic Szegő equation. (Already in P122.)
- X. Chen, arXiv:2609.24930v2 (October 2026, unrefereed), Theorem 1.1: exponential growth for the half-wave equation, \(\frac12<s<\frac32\).
- J. Bourgain, Int. Math. Res. Not. 1996, 277–304. I could not read it (closed access). Secondary sources: PNAS 2002, (9.3): "Possible powerlike growth in IVP for 1D nonlinear wave equations of the form \(y_{tt}+B^2y+y^3=0\)" with \(B=\sqrt{-\Delta}+o(1)\); Guardia–Kaloshin, introduction: "Bourgain constructs orbits with unbounded growth of the Sobolev norms for the wave equation with a cubic nonlinearity but with a spectrally defined Laplacian"; slides of G. Staffilani (December 2010): \(\|u(t)\|_{H^s}\sim|t|^m\) for given \(m,s\gg1\).

The Szegő and half-wave equations have no dispersion, and the Szegő projector is nonlocal. So these results do not contain Theorem 2. But they exclude every sentence of the form "no growth theorem on the circle".

### 6.2 Dimension two

- Guardia–Kaloshin and the Erratum are described correctly in the claim: polynomial time only without smallness in \(H^s\) (footnote 3: "our solutions have small \(L^2\)-norm, but not \(H^s\)-norm"); an exponential bound for small data in \(H^s\). Two later overviews say the same (Giuliani–Scandone, Adv. Math. 479 (2025), 110453; Giuliani, arXiv:2308.13468). I did not read the Erratum itself.
- The newest papers that I found still have exponential bounds: Cacchiò–Giuliani–Iandoli–Scandone, arXiv:2609.37593 (September 2026), Theorem 1.1 (small data); Bambusi–Guardia–Langella, arXiv:2612.26677 (December 2026), Theorems 1.1 and 1.2.
- X. Chen, arXiv:2612.24938v2 (16 December 2026; full text Hexagon 2612.00529v2), unrefereed, claims much more for the cubic equation on \(\mathbb T^2\): one smooth solution with \(\log\|u(t_q)\|_{H^s}/\log t_q\to s-1\), "This disproves Bourgain's conjecture of subpolynomial growth". Not checked by me.

### 6.3 Result

I found no earlier growth theorem with small, or bounded, \(H^\sigma\) data for an equation \(iu_t+u_{xx}=f(|u|^2)u\) on the circle with a *fixed* \(f\) and any bound for the time. For the quintic equation I found none at all, apart from Kuksin's large data. (Bourgain 1995 has one fixed Schrödinger equation on the circle and small data. But its local nonlinearity is constructed for this purpose and is not of this form, and there is no rate.) A search cannot exclude an unknown source.

## 7. Verdict

**VALID WITH MINOR FIXES.** Fixes in section 8. The mathematics needs none.

The claim depends on [G]: Lemmas 1–4, formula (2.3), the algebra in the proof of Proposition 6, and section 3. I audited these in `AUDIT-GROWTH-2.md` and found them correct. A written paper should contain them in full, because Lemma 8 and Lemma 14 are given here only as changes to the proofs in [G].

## 8. Fixes

Mandatory:

1. *Section 5, "New".* Delete "the searches for [G] found no growth theorem of this kind on the circle at all" (it contradicts [G, section 5]). Suggested text: "I know no earlier theorem on growth from small data in \(H^\sigma\) for an equation \(iu_t+u_{xx}=f(|u|^2)u\) on the circle with a fixed \(f\) and a bound for the time. For other equations on the circle growth is known: Bourgain 1995 (constructed nonlinearity), Kuksin 1997 (large data), Gérard–Grellier 2010, 2012, 2017, Xu 2014 and Thirouin 2019 (Szegő-type and half-wave equations), Giuliani 2021 (small data and polynomial time; the equation depends on \(\delta\) and \(\mathcal K\)), Maspero–Murgante 2026 (small data, one fixed quasilinear equation; a polynomial time follows from the proof)."
2. *Section 5, "I made no separate literature search for the time bound".* Replace it by the result of section 6 above.

Recommended:

3. In "What the Corollary does not say" cite Gérard–Grellier 2010, Corollary 5 and Remark 3.
4. In "Relation to the recorded questions" add the PNAS remark quoted in P151, with the statement that the Corollary is not such an example. Say that Guardia–Kaloshin, Theorem 1, already excludes a constant independent of the datum on \(\mathbb T^2\).
5. Mention the unrefereed claim of X. Chen (arXiv:2612.24938) next to the statement on P152.
6. Upper bounds: repeat the credit to Bourgain 2004 for \(p=2\) that [G, section 5] gives; \(\varepsilon=0\) is allowed if 3 does not divide \(k\); for real \(\sigma\) cite Sohinger 2011.
7. The "reasonable expectation" of Guardia–Haus–Procesi stands in a discussion of Theorem 1 of Guardia–Kaloshin, where the data are small only in \(L^2\). Say so.
8. Say in one sentence that \(C\) is astronomically large in this construction.
9. Change the status line after the audits. Theorem 3 can be dropped.

## 9. Public sentences

**Accepted:**

> For \(iu_t+u_{xx}=\varphi(|u|^2)u\) on the circle with \(\varphi\) real analytic near 0, \(\varphi'(0)=0\ne\varphi''(0)\) (for example the quintic equation \(iu_t+u_{xx}=\pm|u|^4u\)), and for every \(\sigma>3\) there is a constant \(C\) such that for all \(0<\delta\le1\le A\) some trigonometric polynomial \(u_0\) with \(\|u_0\|_{H^\sigma}\le\delta\) has a global solution with \(\|u(T)\|_{H^\sigma}\ge A\delta\) at a time \(T\le CA^b\delta^{-4}\), \(b=648\sigma/(\sigma-3)\). So the largest \(H^\sigma\) norm that solutions starting in a fixed ball reach up to the time \(T\) grows at least like a very small power of \(T\). The solution depends on \(T\). Nothing follows for one fixed solution as \(t\to\infty\), and the questions P151, P152 and P122 are not decided. The proof was found by an AI system and audited by other AI agents. It is not refereed, and no human has checked it.

Short form: "On the circle, solutions of the quintic Schrödinger equation that start in a small ball of \(H^\sigma\), \(\sigma>3\), can grow by any factor \(A\) within a time that is polynomial in \(A\)."

On novelty: "We found no earlier result of this kind for a fixed equation \(iu_t+u_{xx}=f(|u|^2)u\) on the circle."

**Forbidden:**

1. "A solution whose Sobolev norm grows like a power of the time", "an unbounded orbit", "infinite growth".
2. "Bourgain's conjecture is refuted", "is confirmed", "progress on P152". Correct is only: a constant that is the same for all data in a ball is impossible for this equation.
3. "Answers Bourgain's remark (PNAS 2002) that no powerlike examples are known for NLS."
4. "The first growth result on the circle", "the first growth from small data for one fixed equation on the circle", "the first polynomial time". All are false without the form of the equation and without "as far as we know".
5. "The true growth is polynomial", "the exponent is optimal", "sharp". The gap between \(\frac{\sigma-3}{648\sigma}\) and \(\frac{\sigma-1}2\) is enormous.
6. "Holds for the cubic or the cubic–quintic equation" (\(\varphi'(0)\ne0\)), "holds for \(1<\sigma\le3\)", "holds in \(\mathbb T^2\) for the cubic equation".
7. "Confirms the polynomial bound expected by Guardia, Haus and Procesi" (their setting is \(\mathbb T^2\)).
8. "Better than Guardia–Kaloshin" (another equation and another dimension).
9. "Numerically confirmed" (my runs test single steps and chains with \(J=1\), not Theorem 2).
10. "Refereed" or "checked by a mathematician".

## 10. Side remarks for the coordinator

- The sheet P152 still says "OPEN" and "Not resolved there", and it cites only arXiv:2611.24906. The later unrefereed claim of X. Chen that (5.10) is false (Hexagon 2612.00529v2, arXiv:2612.24938v2) is in P151, with "see P152", but not in P152.
- arXiv:2612.24938v2, page 1, also gives the quantifiers of (5.10). This is useful for the restatement in P152.
- P122 records Xu and Thirouin for the Szegő equations, but not Gérard–Grellier, Astérisque 389 (2017), Theorem 1 (generic smooth data, growth faster than every power along a sequence, cubic Szegő equation without perturbation).
- The works in 6.1 that [G, section 5] does not cite (Gérard–Grellier 2010, 2012, 2017, Xu, Thirouin, Bourgain 1996) should also be mentioned in the sheet text and in the paper on the growth theorem, if they are not there already. I have not read these two texts.

## 11. Limits of this audit

- Not read: `AUDIT-GROWTH.md`, `audit-growth/`, `LIT-GROWTH.md`, `lit-growth/`, all `BLIND-*` files, `GROWTH-3.md` and its frozen copies, `SHEET-TEXT-GROWTH.md`, `paper/`, the paper p151, and the author's living file `GROWTH-2.md`. I saw only file names in directory listings.
- Lemma 14 was tested numerically mainly with errors much larger than allowed, because the allowed size \(10^{-10}J^{-2}\) is near the limit of double precision.
- For the literature I read arXiv or preprint versions, only the theorems and introductions quoted here. Bourgain 1996 and 2004 and the Erratum of Guardia–Kaloshin are known to me only through other sources. MathSciNet was not available.


---

# Second audit, 22 December 2026, 18:50–19:30 UTC: Section 6 of the paper, version B, and the independent proof

Same auditor as above. The text above is not changed.

**Read file:** `paper/p151-version-B-draft.tex`, sha256 `c68d6aeb82810a032d755c477673224bc0d13059ce23a9656bb5510ae7035510`; `.pdf` (31 pages), sha256 `946a5f5499a288e5dfcba293c8585d7b80d07f864aff28b4e18dc3182060552c`. A frozen copy is `audit-growth-2-time/paper-B/read-c68d6aeb.tex`.
**Newer file:** `paper/p151-version-B-draft-2.tex`, sha256 `2a004cc832dca5025dc8b016e367e4f5da5b2edfe6a040efbce40d126eebbc39`. I compared the two texts: Section 6 and all statements and numbers are identical, only Section 7 and "Provenance" differ. So this audit holds for draft 2 as well.

## B1. Verdict

**VALID WITH MINOR FIXES.** I read Section 6 line by line as a new proof, including Lemma 15, and the whole proof of Proposition 8 for \(q=2\), because Lemma 15 goes through it. I found no error and no gap. Theorem 2 and Corollary 3 are correct as stated. All fixes are sentences outside the proofs (B7).

The independent proof in `BLIND-GROWTH-TIME.md` is **complete**, and its better exponent \((280\sigma-6)/(\sigma-3)\) is justified (B8).

This verdict assumes the statements of Sections 2–5 that Section 6 uses: Lemma 4 with (2.8) and (2.9), Lemma 5, Lemma 6 (with \(d=1\)), (3.5), (3.6), the local theory in Section 4 and (4.4). They are checked by the other reader. I read these statements and used them as they are printed; the steps where they enter are named in B2.

## B2. Section 6, step by step

| Place | What I checked | Result |
|---|---|---|
| 6, (6.1) | number and degrees of the polynomials in \(\mathcal F\) for \(q=2\) | correct |
| 6.1, reduction to \(D=(n-n')^2\) | (6.2); at most \((10J)^4\) configurations; \(h_0\notin\{h_1,h_2,h_3\}\) | correct |
| Lemma 10(a), Steps 1–3 | Step 1 uses Lemma 5; real polynomials, so the highest squares cannot cancel; comparison of the parts of degree 4, 3, 2 in \((a_i,b_i)\) gives (6.4), (6.5) | correct |
| Step 4 | values at \((1,0),(0,1),(1,1)\); five triples give the pair \((0,0)\), the others give \((-1,0),(0,-1),(1,1)\), and no two of these cancel | correct; also by enumeration |
| Steps 5, 6 | independence of the forms; \(\psi_jw\) is no square for \(w\ne0\); \(D=0\) at the end of Step 6 | correct |
| Step 7 | negative components have the sum \(-1\); \(D=(h-h_0)(h+3h_0-4M_i)\); contradiction with (2.9) | correct |
| Lemma 10(b) | the three cases \(\varsigma=4,2,0\); after a change of all signs these are all cases | correct |
| Lemma 11 | \(h'''=G/(8F^{5/2})\); \(33\) points, \(34\) intervals; \(33+34+102=169\le170\); third differences; divided differences | correct |
| Lemma 12 | the cases \(l=1,3\), \(l=2\), \(l=4\); degrees at most 8 | correct |
| Prop. 13, Step 1 | constants 1.01, 1.04, 2.63, 1.2; also for real values of the variables, which Step 2 needs | correct |
| Prop. 13, Step 2 | \(\lvert\mathfrak B_1\rvert\le\frac14L^{2J+1}\), \(\lvert\mathfrak B_2\rvert\le\frac12L^{2J+1}\); \(H\le L^3\), \(D\le H^2\); the exponents 38 and 78 | correct |
| Prop. 13, Step 3 | types I, II, III; both cases of \(\Lambda_*\) | correct |
| Prop. 14, conservation laws | (6.10); both signs of \(\varphi\); constants 1.1, 3.7, 13; global existence | correct |
| Prop. 14, normal form | \(i\partial_\tau\Phi=-\mathcal N^\sharp\); (6.12), (6.13), (6.14) | correct |
| Prop. 14, outer modes | symmetry (6.16); no relation with one outer entry by (C1), none with two on one side by (C3); 20 positions; exponents \(\frac{17}4\), 8; \(\lVert v\rVert_1\le7.5J\); the continuity argument closes | correct |
| Prop. 14, inner modes | (6.17), (6.18): \(\varrho^2J^7\) and \(J^{7/2}W\varrho^{3/2}\) | correct |
| "If \(\varrho\) is small" | all conditions have the form \(\varrho\le cJ^{-p}W^{-p'}\) with \(p\le16\), \(p'\le1\). The worst one is \(J^8\varrho^{1/2}\le c\) | correct |
| Lemma 15 | see B3 | correct |
| End of the proof of Prop. 14 | \((200^{-1/2}-10^{-3})^2=0.00486\ge\frac1{210}\) | correct |
| 6.5, parameters | \(N\ge3\); \(J=220NR^2\) is even; (6.20), (6.21); order of the choices | correct |
| 6.5, norms | \(1+k^2m^2\le2k^2m^2\); \(\nu=1,2\); Jensen; \(\frac{220N}{212.1}\ge N\); \(0.99\cdot2\ge1\) | correct |
| 6.5, time | \(J^{324\sigma-3}\), \(J^{393}\), \(\gamma_\sigma=\frac{648\sigma}{\sigma-3}\); \(C\) depends only on \(\varphi\) and \(\sigma\) | correct |

## B3. Lemma 15 (transport for approximate solutions)

This lemma is new, and nobody had audited it. It is correct. In detail:

1. **Conservation laws.** By (3.6) only the terms with \(\tilde e_n\) remain. The four kinds of quantities in (3.7) have derivatives of at most \(8\zeta_1\) and initial errors of at most \(3\zeta_0\). So \(C=3\) is possible in (6.19) (for \(\lvert w_n\rvert\le2\), \(t\le J/240\)). The continuity argument for \(\lvert w_n\rvert<2\) is complete.
2. **Steps 1 to 3.** The phases \(\phi_\ell\) are differentiable, because the low modes stay away from zero. That \(\phi_\ell(0)\ne0\) is possible does no harm: no estimate uses \(\phi_\ell(0)=0\). The symmetry \(w_{-n}=\kappa w_n\) is part of the hypothesis and holds in Prop. 14.
3. **Step 4.** The difference \(I_{\alpha_j}-I_{g_j}\) is now \(-3T_j+O(\zeta)\); this is \(O(\eta^2)\), as before.
4. **Step 5.** The error enters \(\mathcal X'\) with the weight \(\chi_j\le J\), so it costs \(2J\lVert y\rVert\zeta_1\le C\eta\cdot c_2\eta^2\). There is no factor \(e^{cJ}\), because the error is only integrated once. This is the point of the lemma.
5. **Step 6.** \(\mathcal X(0)\) and \(\mathcal G(0)\) are no longer zero, and the text gives the correct bounds. The room is sufficient: \(\int_0^{1/2}2\lvert y_0\rvert^2\ge\frac58\eta^2-2c_2\eta^2\), \(\frac8J\int m\le0.05\,\eta^2\), so \(\mathcal G\ge0.51\,\eta^2\) up to small terms; at the end \(\frac1{80}-\frac5{16J}\ge\frac1{200}\) with a margin of \(0.0043\,J\eta^2\) for \(J\ge100\).
6. **No circle in the constants.** \(c_*\), \(J_*\), \(c_2\) are absolute. \(c_1\) is chosen after them and depends on \(\varphi\).

**Explicit constants.** With my own explicit version of all constants \(C\) in this proof, every inequality of Step 6 holds for \(c_*=0.02\), \(J_*=100\), \(c_2=3\cdot10^{-4}\), for \(\nu=1\) and \(\nu=2\) and all even \(J\ge J_*\). So "small enough" is not empty and not extreme.

## B4. Own computations (folder `audit-growth-2-time/paper-B/`)

| Script | Content | Result |
|---|---|---|
| `b1_identities.py` | 33 exact checks: identities (2.4), (2.6), (6.2), (6.4), Steps 4 and 7, Lemma 10(b), Lemmas 11 and 12, all numbers in Prop. 13 | all correct |
| `b2_box.py` | Lemma 10 for all configurations with \(J\le3\) (with signs) and \(J=4\) (one sign); (6.6) and \(D\le H^2\) for eight pairs \((J,R)\) up to \(J=5940\); (C1), (C2), (C3) at random points of the box, \(J\le4\), \(\nu=1,2\) | no violation |
| `b3_lemma15.py`, A | formula for \(\mathcal R(v)\) on the chain against the definition (3.1), nine cases | relative error \(<2\cdot10^{-15}\) |
| B, D | explicit constants of Lemma 15; the bounds of Steps 3–5 at 7500 random states that satisfy (6.19), with random errors | all inequalities hold; quotient actual/allowed at most \(0.999\) |
| C | Lemma 15 itself for \(J=100,400\), with errors that work against the transport | \(\sum j\lvert z_j\rvert^2\ge0.033\,J\eta^2\) (needed: \(0.005\)); the same with errors up to 1000 times larger than allowed |
| C | the numbers in "Provenance" and Section 7: 4.0, 5.3, 6.0, 6.4; about 2.8; less than 0.6; less than 0.25 | confirmed: 3.98, 5.29, 6.01, 6.39; 2.81–2.90; at most 0.59; at most 0.23 |
| `b4_size_of_T.py` | size of \(T\), see B5 | confirmed |
| `b5_section65.py` | all parameters of Section 6.5 with 2500 digits, \(\sigma=3.2,3.5,4,6,20\), \(A=1,\dots,10^{160}\), \(\delta=1,10^{-3},10^{-30}\), \(\nu=1,2\), also the case \(k>1\) | no violated inequality; \(T/(A^{\gamma_\sigma}\delta^{-4})\) stays bounded |

The random tests (C1)–(C3) and the numerical solutions test only small \(J\) or the resonant system. They do not replace the proof.

## B5. Theorem 2, Corollary 3, size of the constant

- **Theorem 2** follows as stated, with \(\gamma_\sigma=648\sigma/(\sigma-3)\), for all \(0<\delta\le1\) and \(A\ge1\), with global solutions, for odd and for even data.
- **Corollary 3** follows as stated: \(A\ge1\) exactly if \(T\ge C\delta^{-4}\), and the solution is smooth and global.
- "For \(q=2\) this contains Theorem 1" is correct: part (i) with \(A=K/\delta\), part (ii) with fixed \(A\).
- **"For \(\sigma=3.5,4,6,20\) and \(A=\delta=\frac12\lvert\varphi''(0)\rvert=1\) the time \(T\) in the proof is larger than \(10^{29000}\)": correct.** The proof leaves \(c_*\), \(J_*\) and \(R\) open. I minimized \(T\) over all admissible values (\(c_*\le\frac12\), \(J_*\ge100\), every \(R\) with (6.20)). The minimum is \(10^{56483}\), \(10^{37600}\), \(10^{29448}\), \(10^{61176}\) for the four values of \(\sigma\). This agrees with the author's script. With the constants of B3 (\(c_*=0.02\)) the smallest of the four numbers is \(10^{31252}\).
- The sentences after Corollary 3 (upper bound of [BPTV25] for integers \(\sigma\ge4\), \(1/\gamma_\sigma<1/648\), the example of Gérard and Grellier, "What is not proved") are correct.

## B6. The mandatory fixes on the literature

**Both are entered.** Section 1.4 claims novelty only for an equation \(iu_t+u_{xx}=\varphi(\lvert u\rvert^2)u\) with a fixed \(\varphi\), for small data in the same norm, and it treats the time bound separately. Section 1.2 names the earlier results on the circle and in dimension two that I had asked for. I checked these citations against the sources again (theorem numbers and content) and found no error.

## B7. Corrections

**1 (needed, open place in "Provenance").** Old text (draft):

> `[\emph{To be completed: check of the adapted Section~\ref{sec:poly}.}]`

(draft 2: `[\emph{To be completed: check of the printed text of Section~\ref{sec:poly}.}]`). New text:

> `The same agent then checked the printed text of Section~\ref{sec:poly} line by line, including Lemma~\ref{lem:perturbed}, and tested its constants with its own programs. It found no error or gap.`

**2 (needed, two lines below; otherwise the text contradicts correction 1).** Old text:

> `The audits concern texts from which this paper was written by another AI agent, which checked every step again.`

New text:

> `Except for the check of Section~\ref{sec:poly}, the audits concern texts from which this paper was written by another AI agent, which checked every step again.`

If the other reader also checks the printed Sections 2–5, both sentences should name these sections as well.

**3 (recommended, Section 7, "All data in a ball, and single solutions").** Draft 2 has: `The preprint \cite{Che26} announces that it is false.` The sentence should carry the same reservation as the paragraph "Unbounded orbits". New text:

> `The preprint \cite{Che26}, which is not refereed and which we did not check, announces that it is false for the defocusing cubic equation on $\T^2$.`

**4 (optional, introduction of Section 6).** Old text: `We apply the argument of Section~\ref{subsec:transport} to the solution itself.` New text: `We apply the argument of Section~\ref{subsec:transport} to the solution itself, after a normal form transformation.` Reason: Lemma 15 is applied to \(w=v+\Phi\), not to \(v\).

**5 (recommended, Section 7, "Rates", only draft 2).** Old text:

> `A second proof, which was not audited (see the section ``Provenance''), gives the smaller exponent $(280\,\sigma-6)/(\sigma-3)$.`

New text:

> `A second proof, which is not printed here (see the section ``Provenance''), gives the smaller exponent $(280\,\sigma-6)/(\sigma-3)$.`

**6 (recommended together with 5, "Provenance", "Independent proofs", only draft 2).** Old text:

> `The agent that wrote this paper read them and found no gap. They were not audited.`

New text:

> `The agent that wrote this paper read them and found no gap. The agent that audited Theorem~\ref{thm:poly} also checked the second proof of this theorem line by line and found no gap. The other proofs were not audited.`

## B8. The independent proof `BLIND-GROWTH-TIME.md`

**Read file:** sha256 `1df32f3ec816e815c05274c3bbd5aa87cda486529852e622747a73d15bee60e0` (copy: `audit-growth-2-time/paper-B/read-blind-1df32f3e.md`). I read all of it, not only Sections 3 and 5.

**Result: complete, no gap found.** It proves Theorem 2 and the Corollary with \(b=(280\sigma-6)/(\sigma-3)\) instead of \(648\sigma/(\sigma-3)\). The text is not self-contained: it quotes formulas from the earlier text `BLIND.md`, which I did not read. I derived or checked every quoted fact myself. In the table these facts are marked "quoted". If this proof is printed, they must be proved there: (3.2), (3.3), the data (4.6) and the formulas (4.1)–(4.4) of `BLIND.md`.

| Place | What I checked | Result |
|---|---|---|
| 2, choice of the parameters | order \(B,J,q,\mu,D,\rho\); (2.2) follows from \(68(\sigma-1)-16\ge120\); both norms; \(\rho^{-4}J\le CJ^{140\sigma-3}\delta^{-4}\), \(J\le CA^{2/(\sigma-3)}\) | correct; also with 60 digits for \(A\le10^{640}\) |
| 3.1 | (3.1) solves the link equations and is linear in each variable, so there is one denominator \(D_0\) | correct |
| (3.2), (3.3), **quoted** | only trivial and chain relations hold identically | correct; own computer proof for all \(J\), see below |
| 3.2, Claim 0, (3.7)–(3.10), Claim E | square roots in \(\mathbb K\); cases A and B; the two maps to \(\{0,\pm a,\pm b\}\) | correct; also by computer for all \(J\) |
| 3.3, Lemma S | larger sieve: at most \((p+3)/2\) classes for \(p\nmid\Delta\); \(1.4\log N\) against \(\log N\); \(\alpha=0\) allowed | correct |
| 3.3, Lemma Q | the case \(f=cw^2\); an odd factor has multiplicity 1; degree of \(\Delta_i\) | correct |
| 3.4 | box (with \(w_j\le\frac34q\), **quoted**, derived again); side lengths at least \(2N\); three exclusions; \(D_0=120\,C_1^2J^{35}\) | correct |
| 4, Lemma V | (4.1)–(4.4), **quoted**, derived again and tested; all constants in (4.2)–(4.6) and 4.4; the factor \(J^3\) in place of \(e^{cJ}\) | correct |
| 5.1, 5.2 | global existence; \(\lVert e\rVert_1\le6(hE)^{1/2}\) and (5.4) | correct |
| **5.3, outer modes** | see below | correct |
| 5.4, 5.5 | inner modes; \(\varepsilon=C_4J^7\rho^2\le\mu/(100J^8)\); the continuity argument closes | correct |

**The energy argument for the outer modes (5.3)** is complete. With one outer index all terms are non-resonant by (d). With two outer indices on the same side there is no resonance by (e). With two on opposite sides the resonant part is Hermitian and drops out exactly. The non-resonant terms are integrated by parts once, with \(\lvert\Omega\rvert\ge1\), and the boundary term vanishes at \(t=0\). With three or more outer indices one factor \(\lVert e\rVert_1\) is small. Its contribution to the first bracket is \(64\cdot23^3\cdot6\cdot10^{-6}/52=0.0898<0.1\), so this bracket is at most \(\frac12\) and can be absorbed. The result \(E_*\le C_3J^8\rho^3\) is far below the bound that was assumed.

**Computer proof of (3.3) and of Claim E for all \(J\)** (`audit-growth-2-time/blind/t1_relations.c`). A tuple of five (four) symbols involves at most 10 (8) of the variables \(n_j\). After a renumbering it is a tuple of the chain with \(J=9\) (\(J=7\)). For \(J=9\) I tested all 573,440,232 five-tuples at one point modulo \(2^{61}-1\): the relation holds there only for the 393,576 trivial and the 108 chain tuples, so no other relation can be an identity. For \(J=7\) I tested all 4,667,328 four-tuples modulo up to 80 primes: exactly the 189,216 trivial and the 84 chain tuples always give a square. Both conclusions are rigorous, because an identity (a square) would pass the test at every point.

**Numerical tests** (`blind/t2_lemmaV.py`): the resonant system against the definition for \(J=1,2,3\) at integer points of the box, odd and even; the identities (4.1), (4.3), (4.4); Lemma V for \(J=20,\dots,160\) with adverse errors up to \(10^{10}\) times larger than allowed: at least \(0.97\,\mu\) arrives in \(j\ge J/12\) (needed: \(0.1\,\mu\)).

**Consequence for the paper.** The two proofs use different chains, different counting lemmas and different transport arguments, so Theorem 2 now has two independent proofs that I checked. The better exponent may be mentioned as in correction 5. It should not replace \(\gamma_\sigma\) in Theorem 2 or in Corollary 3 unless this proof is printed. The remark in the blind text that every \(b>(152\sigma-6)/(\sigma-3)\) is possible is only a sketch, and it should not be used.

## B9. Limits of this second audit

- I read the statements of Sections 2–5 that Section 6 uses, and the proof of Proposition 8 for \(q=2\), but not the other proofs of these sections. I also did not check the text for \(q\ge3\).
- Not read: `AUDIT-GROWTH.md`, `audit-growth/`, `LIT-GROWTH.md`, `lit-growth/`, `GROWTH-3*`, the other `BLIND-*` files, `SHEET-TEXT-GROWTH.md`.
- The constants \(c_*,J_*,c_2\) were computed with my own explicit version of the estimates. The constant \(c_1\) depends on \(\varphi\) and was not computed.
- No human has checked this audit.
