"""Driver for lyap.c (auditor's own program). Potentials are dicts of real or complex coefficients."""
import subprocess, os, cmath, math
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))


def lyap(A, f, lam, energies, N=1000000, ns=4, seed=1):
    """A: (a,b,c,d). f: {k: c_k} with c_{-k} = conj c_k. energies: list or (nE, Emin, Emax)."""
    terms = []
    const = 0.0
    done = set()
    for k, c in f.items():
        if k == (0, 0):
            const = float(c) * lam
            continue
        if k in done:
            continue
        done.add(k)
        done.add((-k[0], -k[1]))
        z = complex(c) * lam
        terms.append((k[0], k[1], 2 * abs(z), cmath.phase(z)))
    s = "%d %d %d %d\n%d\n" % (*A, len(terms))
    for t in terms:
        s += "%d %d %.17g %.17g\n" % t
    s += "%.17g\n" % const
    if isinstance(energies, tuple):
        s += "%d %.17g %.17g\n" % energies
    else:
        s += "0 %d\n" % len(energies) + " ".join("%.17g" % e for e in energies) + "\n"
    s += "%d %d %d\n" % (N, ns, seed)
    out = subprocess.run([os.path.join(HERE, "lyap")], input=s, capture_output=True, text=True, check=True).stdout
    return np.array([[float(x) for x in l.split()] for l in out.splitlines()])


def supnorm_bound(f, lam):
    return abs(lam) * sum(abs(complex(c)) for c in f.values())


def minimum(A, f, lam=1.0, step=0.01, N=300000, N2=2000000, ns=4, seed=1, Emax=None):
    """Coarse grid on [-B-2, B+2] (there is no spectrum outside), then two refinements around the
    three lowest local minima. Returns (Emin, L, err)."""
    B = supnorm_bound(f, lam) + 2.0 if Emax is None else Emax
    n = int(2 * B / step) + 1
    r = lyap(A, f, lam, (n, -B, B), N, 1, seed)
    L = r[:, 1]
    loc = [i for i in range(n) if (i == 0 or L[i] <= L[i - 1]) and (i == n - 1 or L[i] <= L[i + 1])]
    loc.sort(key=lambda i: L[i])
    best = None
    for i in loc[:3]:
        E0, h = r[i, 0], step
        for _ in range(2):
            rr = lyap(A, f, lam, (41, E0 - 1.5 * h, E0 + 1.5 * h), N2 // 2, 2, seed + 7)
            j = int(np.argmin(rr[:, 1]))
            E0 = rr[j, 0]
            h = h * 3 / 40
        fin = lyap(A, f, lam, [E0], N2, ns, seed + 100)
        c = (fin[0, 0], fin[0, 1], fin[0, 2])
        if best is None or c[1] < best[1]:
            best = c
    return best


if __name__ == "__main__":
    cat = (2, 1, 1, 1)
    f = {(1, 0): 0.5, (-1, 0): 0.5}
    for lam in (0.5, 1, 1.5, 2, 2.5):
        print("cat, lambda cos 2 pi x1, lambda =", lam, " min L = %.6f at E = %.4f (+- %.6f)" % (
            minimum(cat, f, lam)[1], minimum(cat, f, lam)[0], minimum(cat, f, lam)[2]), flush=True)
    v = {}
    for k in ((1, 0), (0, 1), (2, 1), (3, 2)):
        v[k] = 1.0
        v[(-k[0], -k[1])] = 1.0
    for lam in (0.9, 0.95, 1.0, 1.05, 1.1):
        m = minimum(cat, v, lam)
        print("cat, lambda v, lambda =", lam, " min L = %.6f at E = %.4f (+- %.6f)" % (m[1], m[0], m[2]), flush=True)
