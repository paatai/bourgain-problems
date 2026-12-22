"""Auditor A: interval arithmetic for every numerical constant in the section "A direct proof of Lemma 3 and explicit constants" of AUDIT-4-bulk-A.md."""
from mpmath import iv, mp
iv.dps = 40; mp.dps = 40
R = lambda x: iv.mpf(x); I = lambda a, b: iv.mpf([a, b])
ok = True
def chk(name, lhs, rel, rhs):
    global ok
    lhs, rhs = iv.mpf(lhs), iv.mpf(rhs); good = (lhs.b <= rhs.a) if rel == "<=" else (lhs.a >= rhs.b); ok &= good
    print("  %-78s %s %s %s   %s" % (name, mp.nstr(mp.mpf(lhs.mid), 10), rel, mp.nstr(mp.mpf(rhs.mid), 10), "ok" if good else "FAILS"))
def asin(x):                       # arcsine for 0 <= x < 1/2 by its series with a remainder bound; x interval
    s = R(0); c = R(1)
    for k in range(60): s += c * x**(2 * k + 1) / (2 * k + 1); c = c * (2 * k + 1) / (2 * k + 2)
    return s + I(0, 1) * x**121
def cosh(x): return (iv.exp(x) + iv.exp(-x)) / 2
def sinh(x): return (iv.exp(x) - iv.exp(-x)) / 2
pi = iv.pi; iota = I(0, "1e-6"); S0 = R(33); s0 = R(35); half = R(1) / 2; q4 = R(1) / 4

print("7.0  choice of T: |2 log|a| - s^2/4| <= 1/100, ||F_T| - 1| <= 1/100, s >= 35")
chk("s' >= 0.99 * 35", R("0.99") * 35, ">=", 33)
chk("iota <= 2|a|^-2 <= 2 e^{0.01 - s^2/4} at s = 35", 2 * iv.exp(R("0.01") - s0**2 / 4), "<=", R("1e-132"))
chk("s' sinh(1/2) <= 0.53 s", R("1.01") * sinh(half), "<=", R("0.53"))

print("7.2  Lemma 3'")
chk("(a) 2*33*(cosh(1/2) - cosh(1/4)) > 2 pi", 2 * S0 * (cosh(half) - cosh(q4)), ">=", 2 * pi)
chk("(b) 2.7^2 - 1 > 2 pi", R("2.7")**2 - 1, ">=", 2 * pi)
chk("2 cosh 1 - 2 >= 1.086", 2 * cosh(R(1)) - 2, ">=", R("1.086"))
chk("(a) |D|>=1: e^{-1-iota}(2cosh1-2) >= 9/25", iv.exp(-1 - iota) * (2 * cosh(R(1)) - 2), ">=", R(9) / 25)
u0 = 1 / iv.sqrt(S0); tb = R("2.7") * u0
chk("(b) 2.7 u0 <= 0.4701", tb, "<=", R("0.4701"))
chk("(b) 2 * 2.7 u0 <= 1 (Lemma 1 is needed at height 2 tau)", 2 * tb, "<=", 1)
chk("(b) |D|>=1: e^{-2 tau - iota}(2cosh1-2) >= 1/4", iv.exp(-2 * tb - iota) * (2 * cosh(R(1)) - 2), ">=", R(1) / 4)
x = iv.exp(R(-1)); chk("-log(1-x)/x at x = 1/e <= 5/4", -iv.log(1 - x) / x, "<=", R(5) / 4)
ta = (R("1.5") + iota) / (2 * sinh(q4)); chk("(a) (1.5+iota)/(2 sinh(1/4)) <= 2.97", ta, "<=", R("2.97"))
chk("(a) 2.97/33 <= 0.09", R("2.97") / S0, "<=", R("0.09") + R("1e-30"))
da = asin(R("0.09")) / R("0.09"); chk("(a) 2.97 * arcsin(.09)/.09 <= 2.975", R("2.97") * da, "<=", R("2.975"))
ra = cosh(half) * R("2.975")**2 + 2 * R("2.975"); chk("(a) cosh(1/2)*2.975^2 + 2*2.975 <= 15.94", ra, "<=", R("15.94"))
chk("(a) 2 - 2 sin(15.94/33) >= 1.07", 2 - 2 * iv.sin(R("15.94") / S0), ">=", R("1.07"))
chk("(a) |D|<1: e^{-1-iota}*1.07 >= 9/25", iv.exp(-1 - iota) * R("1.07"), ">=", R(9) / 25)
tu = u0 / 2 + u0**2 + iota * u0 / 2; du = asin(tu); rb = cosh(tb) * (du / u0)**2 + 2 * du
chk("(b) delta <= 0.1177", du, "<=", R("0.1177")); chk("(b) r <= 0.7432", rb, "<=", R("0.7432"))
sb = 2 * iv.sin(R("0.7432")); chk("(b) 2 sin(0.7432) <= 1.3535", sb, "<=", R("1.3535"))
chk("(b) |D|<1: e^{-2tau-iota}(2 - 1.3535) >= 1/4", iv.exp(-2 * tb - iota) * (2 - R("1.3535")), ">=", R(1) / 4)
for a, b in (("0", "0.5"), ("0.5", "0.75"), ("0.75", "1")):
    chk("(b) (7.3) for |D| in [%s,%s]: (1/2)log(2cosh a - 1.3535) - b/2 + (5/4)e^{-b} >= 0" % (a, b), iv.log(2 * cosh(R(a)) - R("1.3535")) / 2 - R(b) / 2 + R(5) / 4 * iv.exp(-R(b)), ">=", 0)

print("7.3  first version")
X = iv.exp(half - iota); chk("(X-1)/sqrt(1+X) at X = e^{1/2-iota} >= 0.398", (X - 1) / iv.sqrt(1 + X), ">=", R("0.398"))
e_ = iv.sqrt(1 + X); chk("|e| >= 1.627", e_, ">=", R("1.627"))
chk("log(0.39 * 0.6 * 1.627) - 0.01 >= -0.98", iv.log(R("0.39") * R("0.6") * R("1.627")) - R("0.01"), ">=", R("-0.98"))
chk("relative error 12 e^{0.53 s} |a|^-2 at s = 35", 12 * iv.exp(R("0.53") * 35 + R("0.01") - s0**2 / 4), "<=", R("1e-120"))
c1 = R("0.01") + 2 * iv.log(2 * cosh(R(1))); chk("upper bound at height 1: 0.01 + 2 log(2 cosh 1) <= 2.265", c1, "<=", R("2.265"))
chk("1.01 sinh 1 <= 1.187", R("1.01") * sinh(R(1)), "<=", R("1.187"))
chk("upper bound at height 0: 0.01 + 2 log 2 <= 1.397", R("0.01") + 2 * iv.log(R(2)), "<=", R("1.397"))
chk("0.98 * 2 + 2.27 <= 4.23", 2 * R("0.98") + R("2.27"), "<=", R("4.23") + R("1e-30"))
chk("16.92/35 + 4.748 <= 5.24", 4 * R("4.23") / 35 + 4 * R("1.187"), "<=", R("5.24"))
chk("2 * 5.24 <= 10.5", 2 * R("5.24"), "<=", R("10.5"))
chk("4 * 1.397/s^2 <= 0.33/A for A >= 70, s >= A/2: 16*1.397/70 <= 0.33", 16 * R("1.397") / 70, "<=", R("0.33"))
chk("error 1: sqrt(1+e)/(0.39*0.6) <= 8.3", iv.sqrt(1 + iv.exp(R(1))) / (R("0.39") * R("0.6")), "<=", R("8.3"))
chk("error 2: 1.01/0.6 <= 1.7", R("1.01") / R("0.6"), "<=", R("1.7"))
chk("error 3: 0.01/(0.39*0.6) <= 0.1", R("0.01") / (R("0.39") * R("0.6")), "<=", R("0.1"))
chk("|l_+| <= sqrt(1+e) <= 2", iv.sqrt(1 + iv.exp(R(1))), "<=", 2)

print("7.4  second version")
chk("mean of e^{-|D|}: 2/(sqrt(3) pi) + (2/3) e B e^{-B} at B = sqrt(33) <= 0.401", 2 / (iv.sqrt(R(3)) * pi) + R(2) / 3 * iv.exp(R(1)) * iv.sqrt(S0) * iv.exp(-iv.sqrt(S0)), "<=", R("0.401"))
t = R("0.4701"); chk("tau - log cosh 2 tau at tau = 0.4701 >= 0", t - iv.log(cosh(2 * t)), ">=", 0)
g = 4 / pi * S0 * sinh(tb) * (cosh(tb) - 1); chk("(4/pi) s' sinh tau (cosh tau - 1) at s' = 33, tau = 2.7 u0 <= 2.305", g, "<=", R("2.305"))
chk("total loss 0.01 + 2.305 + 2.5*0.401*u0 + 2 log 2 <= 3.88", R("0.01") + R("2.305") + R("2.5") * R("0.401") * u0 + 2 * iv.log(R(2)), "<=", R("3.88"))
chk("100 (1/tau) e^{0.53 s}|a|^-2 <= e^{-s^2/8} at s = 35", 100 * iv.sqrt(R("1.01") * 35) * iv.exp(R("0.53") * 35 + R("0.01") - s0**2 / 4 + s0**2 / 8), "<=", 1)
chk("100 e^{-s^2/8}/tau at s = 35 <= 1e-60", 100 * iv.sqrt(R("1.01") * 35) * iv.exp(-s0**2 / 8), "<=", R("1e-60"))
chk("Step 1: e^{0.4701} <= 1.61 (second component of e_{K+1})", iv.exp(R("0.4701")), "<=", R("1.61"))
chk("Step 1: sqrt(1 + e^{0.9402}) + 1e-50 <= 2 (norm of v/mu)", iv.sqrt(1 + iv.exp(R("0.9402"))) + R("1e-50"), "<=", 2)
chk("Step 1: 1.01 sinh(0.4701) <= 0.53", R("1.01") * sinh(R("0.4701")), "<=", R("0.53"))
chk("Step 1: 0.01 * 2 / 0.49 <= 0.05", R("0.02") / R("0.49"), "<=", R("0.05"))
chk("Step 2: 2 tau + iota <= 1", R("0.9402") + iota, "<=", 1)
chk("4 * 4 * 3.88 <= 63", 16 * R("3.88"), "<=", 63); chk("16 * 1.397 <= 23", 16 * R("1.397"), "<=", 23)
chk("63/70^2 <= 0.013", R(63) / 4900, "<=", R("0.013"))
print("ALL OK" if ok else "SOMETHING FAILS")
