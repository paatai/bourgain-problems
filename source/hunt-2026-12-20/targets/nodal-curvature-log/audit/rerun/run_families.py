"""Total curvature K of {Re f = 0} in the unit disc against 1+N+n log(2+n), hard families.
Uses scripts/trace.c (compiled to /tmp/trace and /tmp/aud257/bin/trace_ld). Run: python3 run_families.py [family ...]"""
import subprocess, sys, math, cmath, time
import numpy as np

rng = np.random.default_rng(20261222)

def problem(z, lam, th, zb):
    s = f"{len(z)} {float(lam)!r} {float(th)!r} {float(zb.real)!r} {float(zb.imag)!r}\n"
    return s + "".join(f"{float(w.real)!r} {float(w.imag)!r}\n" for w in z)

def run(probs, exe="/tmp/aud257/bin/trace_ld", eps=0.08):
    out = subprocess.run(["timeout", "1100", exe, str(eps)], input="".join(probs), capture_output=True, text=True).stdout
    return [list(map(float, l.split())) for l in out.splitlines()]

def rdisc(k, R=1.0):
    return R * np.sqrt(rng.random(k)) * np.exp(2j * np.pi * rng.random(k))

def fam_uniform():
    for n in (3, 5, 10, 20, 40, 80, 160):
        for _ in range(8 if n <= 40 else 3):
            yield n, rdisc(n), 0.0, 2 * math.pi * rng.random(), rdisc(1, .9)[0]

def fam_geom():                      # moduli 10^(-d j/n): one critical point per scale step
    for n, d in ((6, 6.), (10, 4.), (15, 3.), (20, 2.), (30, 1.4), (40, 1.)):
        for _ in range(6):
            r = .9 * 10 ** (-d * np.arange(n) / n)      # .9: no critical point on |z| = 1
            z = r * np.exp(2j * np.pi * rng.random(n))
            yield n, z, 0.0, 2 * math.pi * rng.random(), z[-1] * (1 + rdisc(1)[0])

def fam_multi():                     # multiple critical points at a few scales
    for m, L, q in ((2, 4, .1), (3, 3, .15), (5, 3, .3), (8, 3, .4), (12, 2, .3), (20, 2, .5)):
        for _ in range(6):
            z = np.concatenate([np.full(m, .9 * q ** l * cmath.exp(2j * math.pi * rng.random())) for l in range(L)])
            yield len(z), z, 0.0, 2 * math.pi * rng.random(), z[-1] * (1 + .5 * rdisc(1)[0])

def tree(L, q, b):
    z = np.zeros(1, complex)
    for l in range(L):
        z = (z[:, None] + (1 - q) * q ** l * np.exp(2j * np.pi * (np.arange(b) + rng.random()) / b)[None, :]).ravel()
    return z

def fam_tree():
    for L, q, b in ((2, .3, 3), (3, .3, 3), (2, .25, 4), (3, .4, 4), (4, .5, 3), (5, .5, 2), (6, .5, 2)):
        for _ in range(4):
            z = tree(L, q, b)
            yield len(z), z, 0.0, 2 * math.pi * rng.random(), z[rng.integers(len(z))] + rdisc(1, q ** L)[0]

def fam_sing():                      # level through a point very close to a critical point
    for n in (5, 10, 20, 40):
        for d in (1e-2, 1e-4, 1e-6):
            for _ in range(3):
                z = rdisc(n)
                yield n, z, 0.0, 2 * math.pi * rng.random(), z[0] + d * cmath.exp(2j * math.pi * rng.random())

def fam_lac():                       # lacunary f = sum c_k z^(2^k) (or 3^k), terms balanced at radii r_k
    for b, L in ((2, 3), (2, 4), (2, 5), (3, 2), (3, 3), (4, 2)):
        for _ in range(5):
            e = [b ** k for k in range(L + 1)]
            r = np.sort(rng.uniform(.15, .95, L))
            c = [1.0 + 0j]
            for k in range(L):
                c.append(abs(c[-1]) * r[k] ** (e[k] - e[k + 1]) * cmath.exp(2j * math.pi * rng.random()))
            p = np.zeros(e[-1], complex)
            for ek, ck in zip(e, c):
                p[ek - 1] += ek * ck
            z = np.roots(p[::-1])
            z = z[np.abs(z) < 2]
            if len(z) < e[-1] - 1:
                continue
            yield len(z), z, 0.0, 2 * math.pi * rng.random(), rdisc(1, .5)[0]

def grid(n):
    s = math.sqrt(math.pi / n)
    k = np.arange(-40, 41)
    z = (s * (k[:, None] + 1j * k[None, :]) + s * (.31 + .17j)).ravel()
    return z[np.abs(z) < 1]

def fam_field():                     # grid of critical points in a strong field e^{lam z}
    for n in (4, 9, 16, 25):
        for mult in (1., 3., 8.):
            if mult * n > 32: continue           # the level needs a relative precision e^{-2 lam}
            z = grid(n)
            for _ in range(3 if n < 60 else 1):
                yield len(z), z, mult * n, 2 * math.pi * rng.random(), rdisc(1, .9)[0]

FAM = dict(uniform=fam_uniform, geom=fam_geom, multi=fam_multi, tree=fam_tree, sing=fam_sing, lac=fam_lac, field=fam_field)
QUAD = {"geom", "multi", "field"}           # the others run in long double

if __name__ == "__main__":
    names = sys.argv[1:] or list(FAM)
    for name in names:
        t = time.time(); items = list(FAM[name]())
        rows = run([problem(z, lam, th, zb) for _, z, lam, th, zb in items], "/tmp/aud257/bin/trace" if name in QUAD else "/tmp/aud257/bin/trace_ld")
        best = 0; tab = {}
        for r in rows:
            n, lam, N, arcs, K, L, I1, I2, viol, steps, bad = r
            B = 1 + N + n * math.log(2 + n)
            tab.setdefault((int(n), lam), []).append((K / B, K / (math.pi * max(n, 1)), K, N, arcs, L / (1 + N), viol, bad, I1, I2))
        print(f"== {name}: {len(rows)}/{len(items)} runs, {time.time()-t:.0f} s")
        print("   n   lam |  max K/(1+N+n log(2+n)) | max K/(pi n) |   K     N   arcs | max L/(1+N) | max viol (5.5) | bad arcs | I1/(n log(2+n)) I2/(n log(2+n))")
        for (n, lam), v in tab.items():
            a = max(v, key=lambda x: x[0]); nl = n * math.log(2 + n)
            print(f"{n:4d} {lam:6.0f} | {a[0]:8.4f} | {max(x[1] for x in v):7.4f} | {a[2]:9.3f} {a[3]:8.2f} {int(a[4]):4d} | {max(x[5] for x in v):7.4f} | {max(x[6] for x in v):10.3g} | {int(sum(x[7] for x in v))} | {max(x[8] for x in v)/nl:7.3f} {max(x[9] for x in v)/nl:7.3f}")
        sys.stdout.flush()
