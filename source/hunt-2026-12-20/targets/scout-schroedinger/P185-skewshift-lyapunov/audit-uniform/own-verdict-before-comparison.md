# Own verdict before any comparison (auditor A, 22 December 2026, 19:45 UTC system clock)

Object: `CONSTRUCTOR-5-uniform.md`, frozen as `frozen-1945.md` (state of 19:28), sha256 e5fc04b228783d97fdd67005cb3deaf39ee4fff45bb5b37f65b64c9f9a927381.
Read: the object once, line by line; `NOTES-uniform-q.md`. Not read: `uniform/` (scripts and output of the author), `ATTEMPTS.md`.

Every formula below was derived again by hand.

Section 1
- Fact 1.1: right (also i = 0, a_1 = 1, i+1 = k with Delta_k = 0).
- Lemma 1.2: right up to one slip: |h eps| <= 1/(16q) is NOT <= Delta/2 when L > 8q (Delta >= 1/(9q) gives Delta/2 >= 1/(18q)). Harmless: eta <= 1/72, or count with 2 Delta.
- Lemma 1.3: right for all L < q, i = 0 included (F_{j+1} >= phi^{j-1}; 1 + 2.08^2 <= 6).
- Normalization: "replace alpha by alpha - floor(alpha), so 0 <= p/q < 1" can fail (p/q < 0 when alpha < eps). Must be alpha - floor(p/q).
- Reduction eps < 0 -> alpha -> -alpha maps p/q to 1 - p/q. The last partial quotients do not change, the first one is changed (a_1, a_2 -> 1, a_1 - 1, a_2 or a_2 + 1). So C_M goes to C_{M+1}. Must be said.
- Large enough: natural extension of the Gauss map. P(a_{-j} <= M(1+j)^2 for all j >= 0) >= 1 - (pi^2/6)/(M log 2) > 0 for M >= 3, quasi-independence of a_1 from the past gives positive probability together with a_1 >= R, ergodicity gives infinitely many k. The one-sided condition (j <= k-1) is weaker. So the two demands are compatible.

Part A
- A.1: right. A.2: right. A.3: right (also N = 1, l_0 = 0). A.4: right in all cases (c1), (c2), (c3), b, a. A.5: right.
- Slips: a(L) is defined for integer L only; Lambda(D) for D <= q only (D goes up to 2N <= 2q; for D > q put Lambda = 1, a = 1); Lemma 1.2 with Delta = 2^t/D needs L >= D, so ceil(D).

Part B
- (B.1) and Lemma B.1: right. No unitarity is used. Letter p is used twice (fraction and exponent).

Verdict of the first reading: Section 1, Part A, Lemma B.1 VALID with trivial fixes.
