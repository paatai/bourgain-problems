"""Normal form of Section 10.7 for p = 2 in a small model with exact polynomial algebra (own script).

Variables: theta,y (one mode l of S_m), q1,q2 (shell modes, old), q3 (new bulk mode), q4 (active), q5 (inactive) of O_+.
K = K_old + K_new.  K_old = [terms allowed by (c1)-(c3)] o Rot:
  degree 3,4,5, |l|<=1 : Z_4 = rho * (functions of the actions) + Err_D (all gauge invariant monomials, size eta)
  degree 4,5,  |l|>=2 : arbitrary terms of size 1 (nothing is claimed about them in (c1))
  degree 6            : (lam/3) sum |v|^6 - A_2 + 3 lam y sum psi_l^2 |v|^4 - A_1 + arbitrary theta-dependent terms of size 1
K_new = (lam/3) sum_{x in B_{m+1}} |sum psi_n(x) q_n|^6.
Steps D = 3,...,6 with chi_D as in the text, all terms up to degree 6 are kept.
Checked: Prop. nfp (b), (e), size of chi_3..chi_5 proportional to eta, and the role of (c1) (control run).
"""
import itertools, math, random
random.seed(3)
NQ = 5
OLD, ACT = (0, 1), (0, 1, 2, 3)
DEG = 6
lam = 1.0
om = 0.7310585786
Om = [-0.4142135, 0.2718281, 1.1447298, -0.9159655, 0.5772156]


def deg(m): return 2 * m[1] + sum(m[2]) + sum(m[3])

def add(P, m, c):
    if c == 0: return
    v = P.get(m, 0) + c
    if v == 0: P.pop(m, None)
    else: P[m] = v

def plus(*Ps):
    R = {}
    for s, P in Ps:
        for m, c in P.items(): add(R, m, s * c)
    return R

def dec(t, i): return t[:i] + (t[i] - 1,) + t[i + 1:]
def summ(a, b): return tuple(x + y for x, y in zip(a, b))

def bracket(F, G):
    R = {}
    G = [(m, c, deg(m)) for m, c in G.items()]
    for (k, l, a, b), c in F.items():
        d = deg((k, l, a, b))
        for (k2, l2, a2, b2), c2, d2 in G:
            if d + d2 - 2 > DEG: continue
            cc = c * c2
            s = 1j * (k * l2 - l * k2)
            if s: add(R, (k + k2, l + l2 - 1, summ(a, a2), summ(b, b2)), cc * s)
            for i in range(NQ):
                # i (d_zbar F d_z G - d_z F d_zbar G)
                s = 1j * (b[i] * a2[i] - a[i] * b2[i])
                if s: add(R, (k + k2, l + l2, dec(summ(a, a2), i), dec(summ(b, b2), i)), cc * s)
    return R

def monos(d, var):
    """gauge invariant monomials of degree d in y, theta and q_i (i in var), |k| <= 3"""
    for l in range(d // 2 + 1):
        r = d - 2 * l
        for ja in range(r + 1):
            for A in itertools.combinations_with_replacement(var, ja):
                for B in itertools.combinations_with_replacement(var, r - ja):
                    k = (r - ja) - ja          # gauge: k + |a| - |b| = 0
                    if abs(k) <= 3:
                        yield (k, l, tuple(A.count(i) for i in range(NQ)), tuple(B.count(i) for i in range(NQ)))

def real(P):
    R = {}
    for (k, l, a, b), c in P.items():
        add(R, (k, l, a, b), c / 2); add(R, (-k, l, b, a), complex(c).conjugate() / 2)
    return R

def power_form(psi, var, half, coef, l=0, keep=None):
    """coef * y^l |sum_{i in var} psi_i q_i|^{2 half}"""
    R = {}
    L = {}
    for A in itertools.combinations_with_replacement(var, half):
        a = tuple(A.count(i) for i in range(NQ)); mult = math.factorial(half)
        pr = 1.0
        for i in range(NQ): mult //= math.factorial(a[i]); pr *= psi[i] ** a[i]
        L[a] = mult * pr
    for a, x in L.items():
        for b, y in L.items():
            if keep is None or keep(a, b): add(R, (0, l, a, b), coef * x * y)
    return R

def rotate(P, eps):
    """z1 = cos q1 + sin q2, z2 = -sin q1 + cos q2"""
    c, s = math.cos(eps), math.sin(eps)
    E = ((c, s), (-s, c))
    R = {}
    for (k, l, a, b), co in P.items():
        part = {((0,) * NQ, (0,) * NQ): co}
        for which, t in ((0, a), (1, b)):
            for i in OLD:
                for _ in range(t[i]):
                    new = {}
                    for (x, y), v in part.items():
                        for j in OLD:
                            e = tuple(1 if n == j else 0 for n in range(NQ))
                            key = (summ(x, e), y) if which == 0 else (x, summ(y, e))
                            new[key] = new.get(key, 0) + v * E[i][j]
                    part = new
        for (x, y), v in part.items(): add(R, (k, l, x, y), v)
    return R

E0 = {(0, 1, (0,) * NQ, (0,) * NQ): om}
for i in range(NQ):
    e = tuple(1 if n == i else 0 for n in range(NQ)); E0[0, 0, e, e] = Om[i]

SITES_OLD = 3
psi_l = [random.uniform(-1, 1) for _ in range(SITES_OLD)]
psi_old = [[random.uniform(-1, 1), random.uniform(-1, 1), 0, 0, 0] for _ in range(SITES_OLD)]
psi_new = [[random.uniform(-1, 1) for _ in range(NQ)] for _ in range(3)]
U = lambda m: random.uniform(-1, 1) + 1j * random.uniform(-1, 1)


def run(rho, eta, eps, bad=0.0):
    random.seed(17)
    K = {}
    for D in (3, 4, 5, 6):
        for m in monos(D, OLD):
            k, l, a, b = m
            if D <= 5 and l <= 1:
                if k == 0 and a == b: add(K, m, rho * random.uniform(-1, 1))
                add(K, m, eta * U(m))
                if D == 4 and l == 0 and k == 0 and a != b: add(K, m, bad * U(m))
            elif D <= 5: add(K, m, U(m))
            elif k != 0 or l >= 2: add(K, m, U(m))
    K = real(K)
    same = lambda a, b: a == b
    for x in range(SITES_OLD):                       # (c2), (c3): complete forms minus A_1, A_2 (all old modes are active)
        K = plus((1, K), (1, power_form(psi_old[x], OLD, 3, lam / 3, 0, same)), (1, power_form(psi_old[x], OLD, 2, 3 * lam * psi_l[x] ** 2, 1, same)))
    K = rotate(K, eps)
    Knew = {}
    for x in range(3): Knew = plus((1, Knew), (1, power_form(psi_new[x], range(NQ), 3, lam / 3)))
    K = plus((1, K), (1, Knew))
    sizes = {}
    for D in (3, 4, 5, 6):
        KD = {m: c for m, c in K.items() if deg(m) == D and m[1] <= 1 and (m[0] != 0 or m[2] != m[3]) and all(m[2][i] == m[3][i] == 0 for i in range(NQ) if i not in ACT)}
        chi = {}
        for (k, l, a, b), c in KD.items():
            div = 1j * (-k * om + sum((a[i] - b[i]) * Om[i] for i in range(NQ)))
            chi[k, l, a, b] = -c / div
        sizes[D] = max([abs(c) for c in chi.values()] or [0])
        T = plus((1, E0), (1, K)); R = dict(T)
        for j in range(1, 8):
            T = bracket(T, chi)
            if not T: break
            R = plus((1, R), (1.0 / math.factorial(j), T))
        K = plus((1, R), (-1, E0))
        K = {m: c for m, c in K.items() if abs(c) > 1e-15}
    newvar = lambda m: any(m[2][i] or m[3][i] for i in range(2, NQ))
    # (b)
    r = {}
    r["(b) new variables in degree <= 5"] = max([abs(c) for m, c in K.items() if deg(m) <= 5 and newvar(m)] or [0])
    r["(b) non-averaged active terms, |l|<=1"] = max([abs(c) for m, c in K.items() if m[1] <= 1 and (m[0] or m[2] != m[3]) and all(m[2][i] == m[3][i] == 0 for i in range(NQ) if i not in ACT)] or [0])
    # last statement of (e)
    dev = 0
    keys = {m for m in K if deg(m) == 6 and newvar(m)} | {m for m in Knew if newvar(m)}
    for m in keys:
        act = all(m[2][i] == m[3][i] == 0 for i in range(NQ) if i not in ACT)
        want = 0 if (act and m[2] != m[3]) else Knew.get(m, 0)
        dev = max(dev, abs(K.get(m, 0) - want))
    r["(e) degree 6 with new variables: deviation"] = dev
    # C_{n n0}
    c_, s_ = math.cos(eps), math.sin(eps)
    psib = [[p_[0] * c_ - p_[1] * s_, p_[0] * s_ + p_[1] * c_, 0, 0, 0] for p_ in psi_old]
    worst = 0
    for n0 in ACT:
        for n in ("l",) + ACT:
            i = [0] * NQ; i[n0] += 2
            if n == "l":
                got = K.get((0, 1, tuple(i), tuple(i)), 0)
                want = 3 * lam * sum(psi_l[x] ** 2 * psib[x][n0] ** 4 for x in range(SITES_OLD))
            else:
                i[n] += 1
                got = K.get((0, 0, tuple(i), tuple(i)), 0) * i[n]
                want = lam * (3 - 2 * (n == n0)) * sum(p_[n] ** 2 * p_[n0] ** 4 for p_ in psib + psi_new)
            worst = max(worst, abs(got - want))
    r["(e) max |C - lam(p+1-p d)T|"] = worst
    return sizes, r


for title, args in [("rho=1e-3, eta=1e-6, eps=1e-6", (1e-3, 1e-6, 1e-6)), ("rho=1e-3, eta=1e-9, eps=1e-9", (1e-3, 1e-9, 1e-9)),
                    ("control: a non-averaged degree-4 part of size rho (forbidden by (c1))", (1e-3, 1e-9, 1e-9, 1e-3))]:
    s, r = run(*args)
    print("==", title)
    print("  max coefficient of chi_D:", ", ".join(f"D={D}: {v:.1e}" for D, v in s.items()))
    for k, v in r.items(): print(f"  {k}: {v:.1e}")
