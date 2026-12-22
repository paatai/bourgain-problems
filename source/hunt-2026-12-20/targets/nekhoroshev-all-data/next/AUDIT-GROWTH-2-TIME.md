# Hostile audit of the polynomial time bound (GROWTH-2, Theorem 2 and Corollary)

**WORKING NOTE, NOT YET THE FINAL VERDICT (18:00 UTC).** Preliminary result after a complete reading of sections 0 to 4 with all constants recomputed by hand: no gap found. The table below is the hand check. Scripts and the literature check follow.

Object: `frozen/GROWTH-2-frozen-1709.md`, sha256 704458849a626fb03df81fca6a9888adb828a63b25d989953d8bdb4e221e1673 (checked).

## Step-by-step check (hand)

| No. | Place | Result | Remark |
|---|---|---|---|
| 1 | (1.1)–(1.3) | OK | With \(E_0=u^2\), \(E_1=u^2-t^2\), \(E_2=-t^2-2ut\), \(E_3=-t^2-ut\): \(E_0+2E_3=E_1+E_2\), \(E_0^2+2E_3^2=E_1^2+E_2^2\). |
| 2 | (1.4), transfer of [G, Lemmas 1–3] | OK | only homogeneous relations are transferred; Jacobian positive |
| 3 | (1.5) | OK | at least five non-zero components |
| 4 | (1.6), Lemma 8 | OK | \(n=8J+2\le10J\): \(n^2+n^5+2n^6\le3n^6\); [G, Lemma 4] uses only functions given by five or six entries |
| 5 | Lemma 9 (a) | OK | (i)–(vii), all ten unordered cases of the table; \(E_0=u^2\) needs its own argument and has it |
| 6 | Lemma 9 (b) | OK | \(\kappa=4,2,0\); \(x=-y_i\) is allowed and covered |
| 7 | Lemma 10 | OK | 33 points, 34 intervals, \(33+34+102=169\le170\); constants do not depend on the coefficients |
| 8 | Lemma 11 | OK | Gauss; \(\deg\Delta\le8\) |
| 9 | Proposition 12, step 1 | OK | \(1.52,2.63,1.42\) (3 is allowed) |
| 10 | Proposition 12, step 2 | OK | \((1.02\cdot10^7)^9=1.195\cdot10^{63}\); needed \(L\ge3.6\cdot10^{65}J^{38}(R^2+J)\), available \(10^{66}\) |
| 11 | Proposition 12, step 3 | OK | \(F=0\) is counted; one point serves (C1), (C2), (C3) and both \(\Lambda_*\) |
| 12 | 2.1 | OK | global existence from mass and energy, \(k\ge1\) |
| 13 | 2.2 | OK | \(\lvert\theta_\Omega\rvert\ge1/(\lvert\mu\rvert\varrho^4)\); no small divisors, \(\Omega\) is an integer |
| 14 | 2.3 | OK | (2.10): \(l+l'=1\) excluded by (C1), \(l+l'=2\) has the coefficient 0 by (C3) |
| 15 | 2.4 | OK | all conditions follow from (2.1) |
| 16 | Lemma 14 | OK | \(72-5.50-0.02=66.48\ge66\); \(33/6400-1/200=1/6400\) |
| 17 | 2.6 | OK | \((0.0707107-0.001)^2=0.0048596\ge1/210\) |
| 18 | 3.1 | OK | \(J\le CA^{2/(\sigma-3)}\), \(M_*\le CJ^{81}\), \(W\le CJ^{82}\) |
| 19 | 3.2 | OK | \(220N/212.1\ge N\), \(0.99\cdot2A^2\ge A^2\) |
| 20 | 3.3 | OK | \(b=2\cdot324\sigma/(\sigma-3)\); \(\varrho_*\ge cJ^{-98}\) is only a power of \(A\) |
| 21 | Corollary | OK | the data depend on \(T\) |
| 22 | Theorem 3 | OK | \(A_0\le8J\), \(8^4=4096\), \(G\le\exp(CJ^5)\) |
