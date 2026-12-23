"""Exact check (rational arithmetic) of the numerical constants and exponents in Sections 3-7."""
from fractions import Fraction as F

ok = True
def t(name, cond):
    global ok
    ok &= bool(cond)
    print(("ok   " if cond else "FAIL ") + name)

# (3.4), Step 2: 1 + (7/8) * int_1^oo tau^{-1/8-1+1/16} dtau
e = F(-1, 8) - 1 + F(1, 16)
t("Step 2: 1 + 7/8 * 1/(-(e+1)) = 15", 1 + F(7, 8) / (-(e + 1)) == 15)
# (3.6): h(t) <= 2 D(R) R^{-1/16} t^{-15/16};  7/8 t^{-7/8} int_t^oo s^{-1/8} 2 D R^{-1/16} s^{-15/16} ds
a = F(-1, 8) - F(15, 16)                       # exponent of s
t("(3.6): total factor 2 + 28 = 30", 2 + F(7, 8) * 2 / (-(a + 1)) == 30)
t("(3.6): power of t is -15/16", F(-7, 8) + a + 1 == F(-15, 16))
# Step 4: powers of L
t("Step 4: 1/2 - 15/16 = -7/16", F(1, 2) - F(15, 16) == F(-7, 16))
t("Step 4: (1/2)(-1/4) + (1/2)(1/16) = -3/32", F(1, 2) * F(-1, 4) + F(1, 2) * F(1, 16) == F(-3, 32))
t("Step 4: sum over i converges, -1/4 + 1/16 < 0", F(-1, 4) + F(1, 16) < 0)
# Step 5/6
t("Step 6: (7/8)/2 = 7/16", F(7, 8) / 2 == F(7, 16))
t("Step 6: 1 - 4*7/16 = -3/4 <= -1/2", 1 - 4 * F(7, 16) == F(-3, 4) and F(-3, 4) <= F(-1, 2))
t("Step 6: 4(1-q) <= 1/16 for q >= 63/64", 4 * (1 - F(63, 64)) <= F(1, 16))
t("Step 5: 63/64 >= 7/8", F(63, 64) >= F(7, 8))
# 4.3
q0 = 1 - F(1, 192)
t("4.3: 1/192 <= 1/64", F(1, 192) <= F(1, 64))
t("4.3: 4/192 = 1/48", F(4, 192) == F(1, 48))
t("4.3: 1/2 + 1/48 <= 9/16", F(1, 2) + F(1, 48) <= F(9, 16))
t("4.3: 9/(16 q) <= 4/7 at q = 191/192 (worst case)", F(9, 16) / q0 <= F(4, 7))
t("4.3: 9/(16 q) <= 4/7 is equivalent to q >= 63/64", F(9, 16) / F(63, 64) == F(4, 7))
t("4.3: 7/4 = 1/(4/7) > 1", 1 / F(4, 7) == F(7, 4))
# 5.3: 4(1-q)(1+2r') <= 12 r'(1-q) = 12/(192(1+log H)) <= 1/16
t("5.3: 12/192 = 1/16", F(12, 192) == F(1, 16))
t("5.3: 1 + 2r' <= 3r' for r' >= 1", all(1 + 2 * F(k, 7) <= 3 * F(k, 7) for k in range(7, 200)))
t("5.3: 4r'/(192 r') = 1/48", F(4, 192) == F(1, 48))
# Lemma 3
t("Lemma 3: 7/4*3/7 - 1/8 = 5/8 (units of pi)", F(7, 4) * F(3, 7) - F(1, 4) * F(1, 2) == F(5, 8))
t("Lemma 3: 7/4*1/2 + 1/8 = 1", F(7, 4) * F(1, 2) + F(1, 4) * F(1, 2) == 1)
t("Lemma 3: 7/4 + 1/4 = 2", F(7, 4) + F(1, 4) == 2)
# 1-(1-eta)^4 = eta(4 - 6 eta + 4 eta^2 - eta^3), |.| <= 4+6+4+1 = 15
t("Lemma 3: 4 + 6 + 4 + 1 = 15", 4 + 6 + 4 + 1 == 15)
# second proof: q^2/4 >= 1/6 for q >= 7/8;  q/(1-q/2) > 1
t("second proof: (7/8)^2/4 >= 1/6", F(7, 8) ** 2 / 4 >= F(1, 6))
t("second proof: q/(1-q/2) >= 14/9 at q = 7/8", F(7, 8) / (1 - F(7, 16)) == F(14, 9))
print("ALL OK" if ok else "SOME CHECK FAILED")
