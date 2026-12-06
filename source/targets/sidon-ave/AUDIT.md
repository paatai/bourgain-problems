# sidon-ave: AUDIT RECORD (coordinator)

Problem: J. Bourgain, M. Lewko, 'Sidonicity and variants of Kaczmarz's problem', Ann. Inst. Fourier 67 (2017),
arXiv:1504.05290, Problem 10.3 (pro:Ave): can the Rademacher majorization inequality (eq:radMaj) for uniformly bounded
orthonormal psi_2(C) systems be reversed (constant depending only on C, M; all normed spaces X)?

| Check | Agent | Object | Verdict | Date (PT) |
|---|---|---|---|---|
| Killer | bc-5affae6e-fc3b-5f7c-9eea-18400e367232 | STATUS argument | C1 SURVIVES; reverse holds in Hilbert spaces and finite-cotype lattices; K <= 2C^2 sqrt(ln 2N) on l_inf^N | 12-05 13:05 |
| Hostile audit 1 | bc-41643852-0637-52e6-891e-04fd14fc6a78 | CONSTRUCTOR.md | all items VALID or VALID WITH FIXES (11 minor; no fatal/serious) | 12-05 14:50 |
| Blind reconstruction 1 | bc-559a5c73-0a91-596a-a079-8c5d85835607 | claim from the paper only | VALID (own construction: conditioned Gaussian blocks, Walsh-Hadamard test, c = 0.166); Thm A, Cor A', Prop A, Cor A1 VALID | 12-05 14:31 |

## Status: PROVED
- Theorem A / Corollary A': for every n there is a real orthonormal system of n functions, bounded by sqrt2, psi_2 with
  constant 4/sqrt3 (real; sqrt(128/15) complex), with reverse constant >= 0.08385 sqrt(log_2 n) >= 0.1007 sqrt(ln n)
  (fix M1). Literal Problem 10.3 has a NEGATIVE answer.
- Prop A / Cor A1 (qualitative route via BL's thm:CE); Prop D (failure inside systems Sidon with constant 1 for real
  coefficients; pi/2 complex).
- C2: reverse inequality holds with K <= sqrt2 C^2 in Hilbert spaces / L^p (p <= 2) / scalars; K <= 2C^2 sqrt(ln 2m) on
  l_inf^m (sharp order by Thm A); general K_n(C,M) <= min(M sqrt n, 2C^2 sqrt((n+1) ln 2)) (real; 4C^2 complex);
  Theorem B: K <= 16 sqrt L for the Theorem A family; stopped-walk bounds. Conjecture: K_n ~ sqrt(log n).
- C3: precise formulations V1/V2 of the intended weaker converse (open); the Note's tensor deduction rests on the
  (false) literal statement.

## Fixes (AUDITOR1.md)
M1 constant 0.08385; M2 Prop D 'B <= A_* for L >= 16' (verified in interval arithmetic; state with proof or cite the
check); M3 'Sidon constant 1' real only; M4 stopped walks are O(1) for fixed m; M5 not an equivalence; M6 Orlicz vs
Luxemburg norm factor; M7 quotes; M8 psi_2 ratios; M9 nontrivial only for L >= 36 (exact: 1.146 at L = 6); M10
centering remark; M11 'real systems' qualifier. Killer: scope remark (finite cotype lattices) -- include.
