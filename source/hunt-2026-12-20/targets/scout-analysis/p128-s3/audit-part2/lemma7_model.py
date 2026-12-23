"""Stress test of the light-arc argument, Section 5 of PART2.md, in its purest dyadic form (audit).

Model: every dyadic arc Q of generation <= N carries one Whitney arc W_Q with C(W_Q) = {Q, Q^(1), ..., T}.
    s^+-(Q) = sum_{l>=0} 4^{-l} sigma(Q^(l))^+-      ( = |Q|^2 S^+-(W_Q) ),
    F(sigma) = sum of s^+(Q)+s^-(Q) over all Q with s^+ + s^- <= K min(s^+, s^-)      (this is (5.4)).
Section 5 claims F <= C(K) ||sigma|| with C(K) independent of the depth N. Without the condition F is as large as
2(N+1)||sigma||. The script maximizes F/||sigma|| by hill climbing over signed measures on the 2^N leaves.
usage: K  N1,N2,...  seconds per depth
"""
import numpy as np, sys, time


def ratio(s, N, K):
    S = [None] * (N + 1); S[N] = s
    for j in range(N - 1, -1, -1):
        S[j] = S[j + 1].reshape(-1, 2).sum(axis=1)
    p = np.maximum(S[0], 0); m = np.maximum(-S[0], 0); F = 0.0
    for j in range(N + 1):
        if j:
            p = np.repeat(p, 2) / 4 + np.maximum(S[j], 0); m = np.repeat(m, 2) / 4 + np.maximum(-S[j], 0)
        ok = np.ones(len(p), bool) if np.isinf(K) else (p + m) <= K * np.minimum(p, m)
        F += (p + m)[ok].sum()
    return F / np.abs(s).sum()


def climb(N, K, rng, tl):
    t0 = time.time(); n = 2 ** N; best = (0, None)
    while time.time() - t0 < tl:
        kind = rng.integers(3)
        if kind == 0: s = rng.standard_normal(n)
        elif kind == 1:                                    # multiplicative cascade with signs
            s = np.array([1.0])
            for j in range(N):
                u = rng.choice([-.5, 1.5, .5, .25, 1.25, -1.0, 2.0], size=len(s))
                s = np.column_stack([s * u, s * (1 - u)]).ravel()
        else:
            s = np.zeros(n); s[rng.integers(n, size=max(2, n // 8))] = rng.standard_normal(max(2, n // 8))
        r = ratio(s, N, K); stall = 0; step = 1.0
        while time.time() - t0 < tl and stall < 1500:
            q = s.copy(); j = rng.integers(0, N + 1); k = rng.integers(2 ** j); L = n >> j
            mv = rng.integers(4)
            if mv == 0: q[k * L:(k + 1) * L] *= rng.choice([-1, 0, .5, 2, 1.1, .9])
            elif mv == 1: q[rng.integers(n)] += step * rng.standard_normal() * np.abs(s).sum() * 2.0 ** -j
            elif mv == 2: q[k * L:(k + 1) * L] += step * rng.standard_normal() * np.abs(s).sum() * 2.0 ** -N * 2.0 ** rng.integers(-3, 4)
            else:                                          # move mass between two leaves
                i1, i2 = k * L + rng.integers(L), rng.integers(n); d = rng.standard_normal() * np.abs(s).sum() * 2.0 ** -j
                q[i1] += d; q[i2] -= d
            v = np.abs(q).sum()
            if v == 0: continue
            rq = ratio(q, N, K)
            if rq > r + 1e-12: s, r, stall = q / v, rq, 0
            else: stall += 1
        if r > best[0]: best = (r, s.copy())
    return best


if __name__ == "__main__":
    K = float(sys.argv[1]); Ns = [int(v) for v in sys.argv[2].split(",")]; tl = float(sys.argv[3])
    rng = np.random.default_rng(3)
    print("K = %g: depth N, best F/||sigma|| found by hill climbing, value without the condition for sigma >= 0" % K)
    prev = None
    for N in Ns:
        b = climb(N, K, rng, tl)
        if prev is not None:                               # continue from the best shallower measure, refined by splitting
            s = prev.copy()
            while len(s) < 2 ** N: s = np.column_stack([s, np.zeros_like(s)]).ravel()
            r = ratio(s, N, K)
            if r > b[0]: b = (r, s)
        prev = b[1]
        print("  %2d   %.3f    %.1f" % (N, b[0], ratio(np.ones(2 ** N), N, np.inf)), flush=True)
