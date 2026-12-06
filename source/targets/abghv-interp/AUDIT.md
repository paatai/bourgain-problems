# abghv-interp: AUDIT RECORD (coordinator)

Claim: the conjecture b_0(E) ~ log(1/por E) of Aleksandrov-Bourgain-Giesecke-Havin-Vymenets (GAFA 5 (1995) 529-571,
Sec. 1.5.1 'We believe that b_0(E) ~ log(1/por(E))'; Sec. 3.4; Vymenets 1995) is FALSE.

| Check | Agent | Object | Verdict | Date (PT) |
|---|---|---|---|---|
| Killer | bc-81df754a-9c22-5e30-bfb6-fff4d3032e93 | STATUS sketches | no break; exact porosities proved; sharper ||h||_1 bound; LP duality check | 12-05 13:40 |
| Hostile audit 1 | bc-5a161deb-2fcf-5faf-a161-2a69cd268df4 | CONSTRUCTOR.md | Lemma 1, Prop 4.1, Thm A, Prop C, 'conjecture false', Vymenets corollary, Thm E VALID; Thm B, Thm D VALID WITH FIXES (trivial '=' -> '>=') | 12-05 14:25 |
| Blind reconstruction 1 | bc-637cb2d1-35e8-59f6-bfb8-8028b7d8e0f8 | claim from the paper only | VALID; Thms A, B, D, E VALID; own sets with sharper constants | 12-05 14:23 |

## Status: PROVED
- Theorem A (two-sided geometric grids): por in [1/(8N), 1/(4N+2)] (killer: = 1/(4N+2) exactly), b >= 4N log 2.
- Theorem B (Cantor-filled dyadic blocks): por ~ delta (killer: = delta/6), b >= log2/delta^2, so b >= (log2/400) por^{-2}.
- Proposition C (multi-scale lower bound b >~ min(L, L/Q)).
- Conjecture false; Vymenets' gamma_{A^1} <= C/por false.
- Theorem D: sets containing the n-th roots of unity with porosity exactly 1/n and b >= (log2/400) n^2: no psi ~ Psi
  in Sec. 0.3.2.
- Theorem E: b(E_n) = (2/pi) log n + O(log log n) for the n-th roots of unity (upper bound for b_0, b_1 uses the cited
  b_0 = b_1 = b_2, ABGHV (3)); novelty of the constant 2/pi not checked against the literature (flag).

## Fixes (AUDITOR1.md)
1. c_*(C_delta) '=' -> '>=' (true value delta/4 for delta <= 1/2). 2. drop the '31.2 vs 23.1' figure from an older
script (use (6.1): 19.64; exact 28.49). 3. '8N log 2' exact certificate is asymptotic. 4. script constant -1.57 vs
text -1.55. 5. H Lambda(1/sqrt2) < 0.5611 margin 1.5e-7: state precisely. 6. Cor 10.4 for k=1 can avoid b_0=b_1=b_2.
7. novelty of 2/pi unchecked. 8. notation clash f~_2. 9. finite-subset porosities are upper bounds only.
Optional improvements (BLIND1, not separately audited): geometric-sequence sets with exact porosity
delta/(2(1+delta)) giving b ~ 2/por; Cantor constant 0.035 -> log2/18.
