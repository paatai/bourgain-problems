"""Referee check F: the sentence of Section 1.2 "for d = 1 and alpha = 1/2 our estimates need more than L = 10^20".

d = 1, alpha = 1/2.  All sites j of S^(1) have the strip width s_1 = (1/100) log(1/r_1) = R_1^alpha/50, r_1 = beta_1^2,
and in stage m the loss sigma_j^(m) = s_1/(100 m^2), Section 5.2 of the paper.  In

    L_m = sup_k (1+|k|)^2 varpi_k^6 exp(-sigma^(m).|k|)

take k_j = 1 for the sites j of S^(1) with R_1/4 <= |j| <= R_1/2 (at least R_1/8 of them are good if the density of the
good sites there is at least 1/4).  This gives the lower bound

    log L_m >= (R_1/8) * (6 log(1+(2+R_1/4)^2) - sigma_j^(m)).

Lemma 8 claims log L_m <= R_m^(alpha/2).  Proposition 7 needs less: its proof uses A(Q L/sigma)^A <= beta^(-1/100)
with A >= 1 (formula (4.7)), so log L_m <= R_m^alpha/100 is necessary.
The script looks for the stages m in which these two inequalities are violated.
"""
from mpmath import mp, mpf, log, sqrt

mp.dps = 40
al = mpf(1)/2


def lower(L, m):
    R1 = 2*L
    sig = R1**al/50/(100*m*m)
    return (R1/8)*(6*log(1+(2+R1/4)**2) - sig)


def violated(L, power, factor=1, M=3000):
    bad = []
    for m in range(1, M):
        if lower(L, m) > factor*(2**m*L)**power:
            bad.append(m)
    return bad


for x in range(6, 31):
    L = mpf(10)**x
    b44, b8 = violated(L, al, mpf(1)/100), violated(L, al/2)
    f = lambda b: "holds in every stage" if not b else f"fails for m = {b[0]}..{b[-1]}"
    print(f"L = 10^{x:2d}:  (4.7) {f(b44):28s}  Lemma 8 {f(b8)}")
assert violated(mpf(10)**20, al, mpf(1)/100) and violated(mpf(10)**20, al/2)
print("OK: L = 10^20 is not large enough, neither for (4.7) nor for Lemma 8")
