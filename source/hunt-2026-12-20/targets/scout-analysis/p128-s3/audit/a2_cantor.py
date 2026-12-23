"""Corollary B and Theorem A on symmetric Cantor sets and on Examples 18, 19 of the paper. One core.
 Exact formula used:  int_l dist(t,E) kappa_x'(t) dt = -2 log(1 - sin^2(|l|/4)/sin^2((x-c_l)/2))  for a gap l with midpoint c_l, x not in cl l.
 All positions are kept as offsets from x (and from y), so that there is no loss of accuracy near x and y.
 Arcs far from x and y (distance >= 24 lengths) are treated as one lump.
"""
import math, random
random.seed(11)
sin, log, pi = math.sin, math.log, math.pi
def kp0(u): return 0.5/sin(u/2)**2
def G(mid, length): return -2*math.log1p(-(sin(length/4)/sin(mid/2))**2)     # mid = c - x
def Gdiff(mx, my, l):                                                          # int_l dist |kappa_x'-kappa_y'|, exact
    # kappa_x'-kappa_y' changes its sign only at the two midpoints (x+y)/2, (x+y)/2+pi; s = t - c
    sc = [-(mx+my)/2+k*pi for k in range(-6, 7)]; sc = [v for v in sc if -l/2 < v < l/2]
    if not sc: return abs(G(mx, l)-G(my, l))
    AL = lambda m, v: -(v+l/2)*math.cos((m+v)/2)/sin((m+v)/2)+2*log(abs(sin((m+v)/2)))   # antiderivative of (v+l/2)/(2 sin^2((m+v)/2))
    AR = lambda m, v: -(l/2-v)*math.cos((m+v)/2)/sin((m+v)/2)-2*log(abs(sin((m+v)/2)))   # antiderivative of (l/2-v)/(2 sin^2((m+v)/2))
    r = 0
    for A, lo, hi in ((AL, -l/2, 0.0), (AR, 0.0, l/2)):
        p = [lo]+sorted(v for v in sc if lo < v < hi)+[hi]
        r += sum(abs((A(mx, q)-A(mx, o))-(A(my, q)-A(my, o))) for o, q in zip(p, p[1:]))
    return r

class Cantor:
    def __init__(s, eps, L0=2.0, jmax=44):
        s.jmax = jmax; s.e = [None]+[eps(j) for j in range(1, jmax+400)]; s.L = [L0]
        for j in range(1, jmax+400): s.L.append(0.5*(1-s.e[j])*s.L[-1])
        n = len(s.L)-1; s.S = [0.0]*(n+1)
        for i in range(n-1, -1, -1): s.S[i] = (s.e[i+1]*s.L[i])**2/4+2*s.S[i+1]
    def suffix(s, w):            # w word of length >= jmax; d[i] = x - left end of I_i(x)
        d = [0.0]*(s.jmax+1); d[s.jmax] = s.L[s.jmax]/2
        for j in range(s.jmax, 0, -1): d[j-1] = d[j]+(s.L[j-1]-s.L[j] if w[j-1] else 0.0)
        return d
    def run(s, words, A=24):     # returns list of contributions per generation; two words -> D_E, one word -> int dist kappa_x'
        ds = [s.suffix(w) for w in words]; L0 = s.L[0]; by = [0.0]*(s.jmax+1)
        val = (lambda m, l: G(m[0], l)) if len(words) == 1 else (lambda m, l: Gdiff(m[0], m[1], l))
        out = 2*pi-L0
        by[0] = val([-d[0]+L0+out/2 for d in ds], out)
        stack = [(0, tuple(-d[0] for d in ds), tuple(True for _ in ds))]
        while stack:
            i, off, inside = stack.pop(); l = s.L[i]
            dist = min(0 if ins else (o if o > 0 else -o-l) for o, ins in zip(off, inside))
            if dist >= A*l:
                v = [kp0(o+l/2) for o in off]; v = v[0] if len(v) == 1 else abs(v[0]-v[1])
                for j in range(i+1, s.jmax+1): by[j] += 2**(j-i-1)*(s.e[j]*s.L[j-1])**2/4*v
                continue
            if i == s.jmax: continue
            q = s.L[i+1]; by[i+1] += val([o+l/2 for o in off], l-2*q)
            for side in (0, 1):
                no, ni = [], []
                for w, d, o, ins in zip(words, ds, off, inside):
                    if ins and w[i] == side: no.append(-d[i+1]); ni.append(True)
                    else: no.append(o+(l-q if side else 0.0)); ni.append(False)
                stack.append((i+1, tuple(no), tuple(ni)))
        return by

def word_X(k, n, prefix=()):
    w = list(prefix)
    while len(w) < k: w.append(random.randint(0, 1))
    while len(w) < n:
        c = random.randint(0, 1); w += [c, 1-c]
    return w[:n]
families = {"eps_j=1/(2(j+1)log(j+1))": lambda j: 1/(2*(j+1)*log(j+1)), "eps_j=1/(j+1)": lambda j: 1/(j+1),
            "eps_j=2/(j+2)": lambda j: 2/(j+2), "eps_j=1/8 for j<=20, then 1/(j-12)": lambda j: 1/8 if j <= 20 else 1/(j-12)}
def firstk(C): return next(j for j in range(0, 60) if all(C.e[i] <= 1/8+1e-15 for i in range(j+1, 400)))

print("C1 inequality (1): min over 600 random x in X and all j >= k of dist(x, boundary of I_j(x))/L_j; printed bound (7/16)^3 = %.4f" % ((7/16)**3))
for name, eps in families.items():
    C = Cantor(eps); k = firstk(C); worst = 9
    for _ in range(600):
        d = C.suffix(word_X(k, C.jmax+2))
        for j in range(k, C.jmax-12): worst = min(worst, d[j]/C.L[j], 1-d[j]/C.L[j])
    print(f"   {name:36s} k={k:2d}  min = {worst:.4f}")

print("C2 contribution of the generation j to M_E(x) divided by eps_j^2: max over 12 random x in X and j > k")
s2 = (sin(1.0)/2.0)**2
bound = ((16/7)**8+2*sum((m-9/16)**-2 for m in range(1, 200000)))/(4*s2)
for name, eps in families.items():
    C = Cantor(eps); k = firstk(C); mx = 0; ms = []
    for _ in range(12):
        g = C.run([word_X(k, C.jmax+2)])
        mx = max([mx]+[2*g[j]/C.e[j]**2 for j in range(k+1, C.jmax-3)]); ms.append(2*sum(g))
    print(f"   {name:36s} max = {mx:6.1f}  (bound from the printed proof {bound:.0f});  M_E(x), generations <= 44: {min(ms):.2f} ... {max(ms):.2f};  tail sum eps_j^2, j>44: {sum(C.e[j]**2 for j in range(45,440)):.4f}")

print("C3 D_E(x,y), x and y in X with a common word of length n, then different letters (generations <= 44)")
for name, eps in list(families.items())[:3]:
    C = Cantor(eps); k = firstk(C); print("  ", name)
    for n in range(k, 37, 4):
        w = word_X(k, n); u = word_X(n, C.jmax+2, w+[0, 1]); v = word_X(n, C.jmax+2, w+[1, 0])
        dx, dy = C.suffix(u), C.suffix(v)
        D = sum(C.run([u, v])); eta = sum(C.e[j]**2 for j in range(n+1, C.jmax+1))
        print(f"      n={n:2d}  |x-y|={abs(dx[n]-dy[n]):.2e}  D_E={D:.5f}  D_E/sum_(n<j<=44)eps_j^2={D/eta:.2f}")

print("D  Examples 18 and 19 of the paper (c = 1)")
def example(b, zeta, pair, imax=6000):
    x, y = b[pair[0]], b[pair[1]]
    f = lambda a, c: Gdiff((a+c)/2-x, (a+c)/2-y, c-a)
    tot = big = f(1.0, 2*pi)
    def run(p, sign, tau, z):
        r = 0; t = tau
        for i in range(imax):
            t2 = t-min(t/2, z*t*t/4); l = t-t2; m = sign*(t+t2)/2
            r += Gdiff(p-x+m, p-y+m, l); t = t2
            if t < 1e-9: break
        return r
    tot += run(b[1], 1, 1-b[1], zeta(0))
    for j in range(1, len(b)-1):
        tau = (b[j]-b[j+1])/2
        if b[j] < 1e-3*min(x, y): break
        tot += run(b[j+1], 1, tau, zeta(j))+run(b[j], -1, tau, zeta(j))
    return big, tot
b18 = [None]+[2.0**-k for k in range(1, 40)]
for k in (1, 3, 6, 9, 12):
    g, t = example(b18, lambda j: 1.0, (k, k+1))
    print(f"   Ex.18 (in S_3):      D_E(b_{k},b_{k+1}) = {t:.4f}, part of the gap (1,2pi): {g:.4f};  2 log 2 = {2*log(2):.4f}")
b19 = [None]
for i in range(1, 40): b19 += [2.0**-i, 2.0**-i*(1-1/(8*i))]
for i in (1, 2, 4, 8, 16, 24):
    g, t = example(b19, lambda j: 1/(j+1), (2*i-1, 2*i))
    print(f"   Ex.19 (not in S_3):  i={i:2d}: D_E(b,b*) = {t:.4f}, part of the gap (1,2pi): {g:.4f};  -2 log(1-1/(8i)) = {-2*log(1-1/(8*i)):.4f}")
