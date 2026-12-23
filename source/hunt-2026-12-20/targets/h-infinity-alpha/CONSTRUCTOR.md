# P022: alpha(n) cannot be replaced by a constant in Theorem 3 of "H^infinity is a Grothendieck space"

Status of this file: CLAIM. Not audited yet, not reconstructed yet.

## 1. The question, from the source

Source: J. Bourgain, "H^infinity is a Grothendieck space", Studia Math. 75 (1983), 193-216.
Read from the public archive copy of the journal scan (sm75115.pdf), pages 193, 194, 214 and 215.

Notation of the paper (p. 193). Pi is the circle, m its Haar (probability) measure. H^1_0 is the space of
integrable f on Pi with f^(n) = 0 for n <= 0. q : L^1 -> L^1/H^1_0 is the quotient map. The duality
<f, phi> = int f phi dm identifies (L^1/H^1_0)^* with H^infinity.

Theorem 3 (p. 194), quoted:

> For each delta > 0, there exist delta_1 > 0 and a function alpha(n) satisfying lim_{n->infinity} (alpha(n)/n) = 0,
> so that the following property holds:
> Let f_1, ..., f_n be disjointly supported functions in L^1(Pi) such that
> (i) 1 >= ||f_m||_1 >= ||q(f_m)|| >= delta (1 <= m <= n).
> Then there exist H^infinity-functions phi_m, psi_m (1 <= m <= n) fulfilling
> (ii) |phi_m| + |psi_m| <= 1 for each m,
> (iii) sum |1 - psi_m| <= alpha(n),
> (iv) <f_m, phi_m> = delta_1 for each m.

Remark 2 (p. 215) states a variant. Its hypotheses are: f_1, ..., f_n in L^1(Pi) are "delta-Rademacher l^1", that is
int || sum eps_k c_k f_k ||_1 d eps >= delta sum |c_k| ||f_k||_1, and ||q(f_k)|| >= (1 - delta_1) ||f_k||_1.
Its conclusions are |phi_k| + |psi_k| <= 1, sum |phi_k| <= 1, sum |1 - psi_k| <= alpha(n),
<f_k, phi_k> = delta_1 ||f_k||_1.

Remark 3 (p. 215), quoted:

> 3. Our methods provides [sic] estimates of the form alpha(n)/n < (log n)^{-1/2+delta}. Is it possible to replace alpha(n)
> by a constant?

## 2. The answer

**Theorem.** No. For every n >= 2 there are disjointly supported f_1, ..., f_n in L^1(Pi) with
||f_m||_1 = ||q(f_m)|| = 1 such that the following holds. Let delta_1 > 0 and let phi_m, psi_m in H^infinity
(1 <= m <= n) satisfy |phi_m| + |psi_m| <= 1 almost everywhere on Pi and |<f_m, phi_m>| >= delta_1 for each m. Then

    || sum_m |1 - psi_m| ||_infinity >= int sum_m |1 - psi_m| dm >= delta_1 (log n - log(1 + pi)) / (pi/2 + log 2).

So any function alpha(n) that is admissible in Theorem 3 (for any delta in (0, 1] and any delta_1 > 0) satisfies
alpha(n) >= c delta_1 (log n - log(1 + pi)) with c = 1/(pi/2 + log 2). In particular alpha(n) is not bounded. The same f_m satisfy the
hypotheses of Remark 2 with every delta <= 1, so alpha(n) cannot be a constant there either.

(The value of the constants is of no interest. They are written out only so that every step can be checked.)

## 3. Lemma

**Lemma.** Let n >= 2, let I be an arc of Pi with m(I) = 1/n, and let h in H^infinity satisfy Re h >= 0 almost everywhere on Pi. Then

    (log n - log(1 + pi)) int_I Re h dm <= (pi/2 + log 2) int_Pi |h| dm.

*Proof.* By rotation we may assume that I is centred at the point 1, so I = {e^{i theta} : |theta| <= pi/n}. Put r = 1 - 1/n and

    F(z) = -log(1 - r z) = sum_{k >= 1} r^k z^k / k        (principal branch).

F is analytic in |z| < 1/r. So it is bounded and analytic on the closed unit disc, and F(0) = 0. Write F = A + iB on Pi, with A and B real.

(a) Re(1 - r z) > 0 for |z| <= 1. So B = -arg(1 - r z) takes values in (-pi/2, pi/2).

(b) |1 - r z| <= 1 + r < 2 on Pi. So A = -log|1 - r z| >= -log 2 on Pi.

(c) For |theta| <= pi/n we have |1 - r e^{i theta}| <= (1 - r) + r |1 - e^{i theta}| <= 1/n + |theta| <= (1 + pi)/n.
So A >= log n - log(1 + pi) on I.

Write h = u + iv on Pi, with u = Re h >= 0. The product hF is in H^infinity, and its value at 0 is h(0) F(0) = 0. So int hF dm = 0. The real part of this identity is

    int u A dm = int v B dm <= (pi/2) int |v| dm.

On the other side, (b), (c) and u >= 0 give

    int u A dm >= (log n - log(1 + pi)) int_I u dm - (log 2) int_{Pi \ I} u dm.

Since |v| <= |h| and 0 <= u <= |h|, the lemma follows. QED

## 4. Proof of the theorem

Let I_1, ..., I_n be the n consecutive half-open arcs of measure 1/n, and let f_m = n 1_{I_m}. The supports are disjoint, and
||f_m||_1 = 1. The constant function 1 is in the unit ball of H^infinity = (L^1/H^1_0)^*, and <f_m, 1> = 1. So
1 <= ||q(f_m)|| <= ||f_m||_1 = 1.

Let phi_m, psi_m be as in the theorem, and put h_m = 1 - psi_m in H^infinity. Almost everywhere on Pi,

    Re h_m = 1 - Re psi_m >= 1 - |psi_m| >= |phi_m| >= 0.

Therefore

    int_{I_m} Re h_m dm >= int_{I_m} |phi_m| dm >= |int_{I_m} phi_m dm| = |<f_m, phi_m>| / n >= delta_1 / n.

If log n <= log(1 + pi), the claimed lower bound is <= 0 and there is nothing to prove. Otherwise the lemma, applied to h_m and I_m, gives

    int_Pi |1 - psi_m| dm >= (delta_1 / n) (log n - log(1 + pi)) / (pi/2 + log 2).

Sum over m = 1, ..., n. Since m is a probability measure, the essential supremum of sum_m |1 - psi_m| is at least its integral. QED

Remark 2: the f_m are disjointly supported, so || sum eps_k c_k f_k ||_1 = sum |c_k| ||f_k||_1 for all signs and scalars, and
||q(f_k)|| = ||f_k||_1. The hypotheses of Remark 2 hold with every delta in (0, 1]. The conclusions of Remark 2 include |phi_k| + |psi_k| <= 1
and <f_k, phi_k> = delta_1, so the lower bound applies.

## 5. What is not claimed

Nothing is claimed about the true order of growth of the best alpha(n). The bound here is alpha(n) >= c delta_1 log n for large n, and Bourgain's
upper bound is n (log n)^{-1/2 + delta}.
