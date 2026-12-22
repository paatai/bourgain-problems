# Own verdict before any comparison (auditor A, 22 December 2026, 17:55 UTC)

Object: `CONSTRUCTOR-4-bulk_frozen.md`, sha256 799255cb68085375335ff09be7ed2bb4f21d3ffa1facf3f43a954406521e21b9.
Read so far: the object, the sheet, the protocol, Sections 1-2 of CONSTRUCTOR.md (E = 0). Not read: `bulk/`, any other audit of this object, any script.

Everything below was derived again by hand.

- 2.1 to 2.3: right. (1+W) has determinant 1. L_* = lambda^2/(16 sin^2 kappa), ell L_* = s^2/4.
- 2.4: right for q even and odd. b_{j-h} - b_j = 2 pi (rj/q - const) if pr = h mod q; so (2.3). (2.2): the square is right.
- 2.5: list of resonances right: at f = -varrho/q only j = -h with (sigma,varsigma) = (1,1),(-1,-1); at f = +varrho/q only j = h with (1,-1),(-1,1); at f = 0 only j = 0, varsigma = 0; needs 0 < 2 varrho < 1. Phases right.
  z^+ + z^- = 2z + chi', chi' = -2 pi r h/q - 2 pi varrho^2 ell/q mod 2 pi. Right, one constant for all cells.
- Orientation: c_{K-1} = c_K + ell. Order inside of a cell: n_+, n_0, n_-. So T_K = (-)(0)(+), next cell K-1. Right. Here varrho > 0 is used.
- Lemma 1: Steps 1 to 3 right. Entry 11 of the paired part: (s^2 eps/4) sum_j [-1 + 1 + (i/2)(cot(theta - f_j) + cot(theta + f_j))], entry 22 is the negative. Real parts cancel. Unpaired: frequencies at distance >= rho/(2q), or second difference 2 eps.
  Constants C_1 do not depend on T, so the order "first T, then eps_0" is possible.
- Lemma 2: right. Standard formula |a|^2 = exp(2 pi V^2/v), V = s/2, sweep v = 2 pi: exp(s^2/4). Contour argument right (arg = -pi at xi_0 < 0 gives e^{pi nu}, nu = s^2/(8 pi)).
- Lemma 3: right (|h(z_b)| >= 1 - e^{-3/4} > 1/2, radius 3.2 contains the rectangle). But the constant is enormous (sinh(13.4) = 3e5 enters the number of zeros).
- Lemma 4: right. Between cells the second term has modulus >= (1 - 4e^{-s^2/4}) e^{1/2} > 1.6, so no tangency there for tau > 0. Inside of the cell f_1.
- Section 5: right.
- Corollary E: right. (a) also needs lambda_0 small depending on rho for the density of states. (c) the set X depends on lambda.

Verdict of the first reading: VALID. I found no error.

Things to look at:
1. A_0 "absolute": the proof gives about s_0 = 5e8, A_0 = 1e9. All numerics of Section 7 are at A = 4 to 12. The text must say that A_0 is not computed.
   It seems that Lemma 3 can be replaced by a direct argument with |f_1| >= c (then the error is O(1/A) and A_0 is moderate).
2. "where the exponent does tend to 0 in this regime" (Section 1, at E = 0): this is for fixed lambda and alpha -> 0, not for A in [A_0,A_1].
3. Ishii-Pastur: end points of the excluded intervals; the statement means "no mass of the a.c. part".
4. Literature: Han-Lemm-Schlag (zero-energy, perturbative), Krueger DCDS Suppl. 2011 (frequencies near 2a/p) are not named in Section 8.

Sharper prediction for a numerical test (own): if the phases are equidistributed, then for large s
   ell L(E) = s^2/4 + mean over Gamma of log|f_1(Gamma)| + O(e^{-cs^2}),  |f_1| = |2 cos(s cos(Gamma + pi/4) - Gamma + c)| up to |kappa_1| = 1 - e^{-s^2/4},
with a constant c that is determined by chi' and the phases in Lemma 1 and 2. This tests (2.6), Lemma 1 and Lemma 2 together, much sharper than L/L_* close to 1.
