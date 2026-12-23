"""Extremal search for the local bound (harmonic model).  Variables: critical points zeta_1..zeta_n,
lam, phase theta and base point zb (Re f(zb) = 0) of f' = e^{i theta} e^{lam z} prod (z - zeta_j).
Maximises  J1 = K/(1+N+n log(2+n))  or  J2 = K/(1+N)  by a (1+1) evolution strategy with restarts.
The best configurations are retraced in quadruple precision with a finer step.

Run: python3 search.py seconds_per_run n [n ...]      (needs /tmp/trace_ld and /tmp/trace, see trace.c)
"""
import math, subprocess, sys, time
import numpy as np

rng = np.random.default_rng(int(time.time()))


class Tracer:
    def __init__(self, exe="/tmp/trace_ld", eps=0.3):
        self.args = [exe, str(eps)]
        self.p = None

    def __call__(self, x):
        n, z, lam, th, zb = x
        if self.p is None:
            self.p = subprocess.Popen(self.args, stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        s = f"{n} {float(lam)!r} {float(th)!r} {float(zb.real)!r} {float(zb.imag)!r}\n"
        s += "".join(f"{float(w.real)!r} {float(w.imag)!r}\n" for w in z)
        self.p.stdin.write(s); self.p.stdin.flush()
        return list(map(float, self.p.stdout.readline().split()))

    def close(self):
        if self.p: self.p.kill(); self.p = None


def rdisc(k, R=1.0):
    return R * np.sqrt(rng.random(k)) * np.exp(2j * np.pi * rng.random(k))


def start(n):
    kind = rng.integers(6)
    if kind == 0: z = rdisc(n, 1.0)
    elif kind == 1: z = rdisc(n, .3) + rdisc(1, .5)[0]
    elif kind == 2: z = 10 ** (-1.5 * rng.random(n)) * np.exp(2j * np.pi * rng.random(n))
    elif kind == 3: z = .7 * np.exp(2j * np.pi * (np.arange(n) + .3 * rng.random(n)) / n)
    elif kind == 4: z = np.linspace(-.9, .9, n) + 1j * .1 * rng.standard_normal(n)
    else:
        m = max(1, int(math.sqrt(n))); c = rdisc(m, .8); z = c[rng.integers(m, size=n)] + rdisc(n, .1)
    z = np.where(np.abs(z) > 1.9, z / np.abs(z), z)
    return [n, z, float(rng.choice([0., 0., n * rng.random()])), 2 * math.pi * rng.random(), rdisc(1, .8)[0]]


def mutate(x, sig):
    n, z, lam, th, zb = x
    z = z.copy()
    if rng.random() < .3:
        z = z + sig * (rng.standard_normal(n) + 1j * rng.standard_normal(n)) / math.sqrt(2)
    else:
        k = rng.integers(n, size=max(1, int(rng.integers(1, 4))))
        z[k] += 3 * sig * (rng.standard_normal(len(k)) + 1j * rng.standard_normal(len(k)))
    z = np.where(np.abs(z) > 1.9, 1.9 * z / np.abs(z), z)
    if rng.random() < .3: lam = abs(lam + sig * n * rng.standard_normal())
    if rng.random() < .5: th += 3 * sig * rng.standard_normal()
    if rng.random() < .5: zb += sig * (rng.standard_normal() + 1j * rng.standard_normal())
    if abs(zb) > .95: zb *= .95 / abs(zb)
    if np.min(np.abs(np.abs(z) - 1)) < 1e-6: z = z * (1 - 1e-5)
    return [n, z, lam, th, zb]


def value(r, n, obj):
    if len(r) != 11 or r[10] > 0 or not all(map(math.isfinite, r)): return -1.0
    K, N = r[4], r[2]
    return K / (1 + N + n * math.log(2 + n)) if obj == 1 else K / (1 + N)


if __name__ == "__main__":
    secs = float(sys.argv[1])
    print("obj    n |  J (search)  J (quad, step .06) |     K        N    lam | K/(1+N)  K/(1+N+n log(2+n))  K/(pi n) | viol of (5.5)  bad | evaluations")
    for n in map(int, sys.argv[2:]):
        for obj in (1, 2):
            tr = Tracer(); t0 = time.time(); best = (-1, None); ev = 0
            while time.time() - t0 < secs:
                x = max((start(n) for _ in range(6)), key=lambda y: value(tr(y), n, obj)); ev += 6
                f = value(tr(x), n, obj); sig = .1; stall = 0
                while time.time() - t0 < secs and stall < 60 + 12 * n and sig > 1e-4:
                    y = mutate(x, sig); g = value(tr(y), n, obj); ev += 1
                    if g > f: x, f, sig, stall = y, g, min(.3, sig * 1.3), 0
                    else: sig *= .97; stall += 1
                    if sig < 2e-3: sig = .05 * rng.random() + 2e-3
                if f > best[0]: best = (f, x)
            tr.close()
            q = Tracer("/tmp/trace", .06); r = q(best[1]); q.close()
            K, N = r[4], r[2]
            print(f"J{obj} {n:5d} | {best[0]:9.4f} {value(r, n, obj):12.4f}         | {K:9.3f} {N:8.2f} {best[1][2]:6.2f} | {K/(1+N):7.4f} {K/(1+N+n*math.log(2+n)):10.4f} {K/(math.pi*n):15.4f}      | {r[8]:10.3g} {int(r[10]):4d}  | {ev}", flush=True)
            z = best[1][1]
            print("      zeta:", " ".join(f"{w.real:.3f}{w.imag:+.3f}i" for w in z[:12]), "..." if n > 12 else "", flush=True)
