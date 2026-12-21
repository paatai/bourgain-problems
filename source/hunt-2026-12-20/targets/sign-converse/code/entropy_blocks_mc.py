"""Monte Carlo estimate (NUMERICAL EVIDENCE ONLY, not exact) of the Haar sign-pattern entropy of the project's
certified shattered blocks E2, E3, E4 subset {-1,0,1}^D (sidon-signs CONSTRUCTOR sec. 9)."""
import numpy as np
from math import log

E2 = [(1, 0), (0, 1), (1, 1), (1, -1)]
E3 = [(0, 1, -1), (0, 1, 0), (0, 1, 1), (1, -1, -1), (1, -1, 1), (1, 0, -1), (1, 0, 1), (1, 1, -1)]
E4 = [(0, 0, 0, 1), (0, 0, 1, -1), (0, 1, -1, -1), (0, 1, 0, -1), (1, -1, -1, 1), (1, -1, 0, -1), (1, 0, -1, -1),
      (1, 0, 0, 0), (1, 0, 1, 1), (1, 1, -1, 1), (1, 1, 1, -1), (1, 1, 1, 0)]


def estimate(E, samples, seed=0, batch=2_000_000):
    rng = np.random.default_rng(seed)
    F = np.array(E, dtype=np.float64)
    n, d = F.shape
    weights = (1 << np.arange(n)).astype(np.int64)
    counts = np.zeros(1 << n, dtype=np.int64)
    done = 0
    while done < samples:
        b = min(batch, samples - done)
        u = rng.random((b, d)) * 2.0          # theta = pi * u, u uniform in [0, 2)^d
        w = u @ F.T                           # <f, u>
        bits = (np.floor(w).astype(np.int64) & 1)  # 1 iff sin(pi <f,u>) < 0
        codes = bits @ weights
        counts += np.bincount(codes, minlength=1 << n)
        done += b
    p = counts[counts > 0] / samples
    H = float(-(p * np.log(p)).sum())
    H2 = float(-log((p * p).sum()))
    return n, int((counts > 0).sum()), H / (n * log(2)), H2 / (n * log(2))


if __name__ == "__main__":
    for name, E, N in (("E2", E2, 4_000_000), ("E3", E3, 20_000_000), ("E4", E4, 40_000_000)):
        n, seen, h, h2 = estimate(E, N)
        print(name, "n =", n, "patterns seen =", seen, "of", 2 ** n, "samples =", N,
              "H/(n log 2) ~ %.4f" % h, "H2/(n log 2) ~ %.4f" % h2, flush=True)
