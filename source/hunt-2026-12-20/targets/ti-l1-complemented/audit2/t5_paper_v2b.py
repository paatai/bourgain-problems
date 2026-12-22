#!/usr/bin/env python3
"""More tests for the paper of 14:35 UTC (sha256 5195edb7...).

Part 1.  Last step of Proposition 7 ("p is in [B]").  For Gamma = direct sum of Z/m, m prime, and sets B = {x : cell(x) in D} one can decide
by hand whether Lambda is quasi-Cohen: this holds iff for every value c of the coordinate sum either "large support" cells of the class c are not in
B, or Lambda meets the class c in a finite set.  For all quasi-Cohen Lambda outside the coset ring every point p that the proof of Proposition 7 can
pick (every point of maximal rank of the final [E]) must be in [B].
Part 2.  Lambda = Z \\ {3^j : 1<=j<=n}: measure mu with (1.1) and ||mu||<=4; norm of the smallest projection.
Part 3.  B = 2Z u {3^j} (Remark 14(1)) and B = {3^i+3^j}, B = {3^i-3^j}: (4.2) in the finite cyclic group.
"""
import itertools, random, sys, time
import numpy as np
from t4_paper_v2 import M2


def part1():
    random.seed(77)
    for name, spec, cnt in [("Z2, K=3", [(2, 3)], None), ("Z2, K=5", [(2, 5)], None), ("Z3, K=2", [(3, 2)], None),
                            ("Z3, K=3", [(3, 3)], None), ("Z5, K=2", [(5, 2)], None), ("Z5, K=3", [(5, 3)], 3000),
                            ("Z7, K=2", [(7, 2)], 3000)]:
        t0 = time.time()
        M = M2(spec)
        n = M.n
        cells = [e[0] for e in M.elems]
        m = spec[0][0]
        it = ((tuple((k >> i) & 1 for i in range(n)) for k in range(1, 2 ** n)) if cnt is None else
              (tuple(1 if random.random() < q else 0 for _ in range(n)) for q in (random.choice((0.1, 0.25, 0.5)) for _ in range(cnt))))
        st = {}
        for D in it:
            if not any(D):
                continue
            qc = True
            for c in range(m):
                large = [D[i] for i, e in enumerate(cells) if e[0] == c and e[1] is None]
                lam_inf = any(D[i] == 0 and e[1] is not None and sum(e[1]) > 0 for i, e in enumerate(cells) if e[0] == c)
                if any(large) and lam_inf:
                    qc = False
            r = M.test(list(D), False)
            key = (qc, r[0], r[2])
            st[key] = st.get(key, 0) + 1
            if qc and r[0] == 'out':
                assert r[2] == (1,), ("Prop. 7, last step", D, r)
        print(f"{name}: |M|={n}, {time.time() - t0:.1f} s")
        for k in sorted(st, key=str):
            print("     (Lambda quasi-Cohen, in ring / out, values 1_B(p)) =", k, ":", st[k])
        sys.stdout.flush()


def part2():
    print("Part 2: Lambda = Z minus {3^j, 1<=j<=n}")
    for n in range(1, 11):
        N = 3 ** (n + 1)
        t = np.arange(N)
        A = [np.exp(2j * np.pi * ((3 ** j) % N) * t / N) for j in range(1, n + 1)]
        K = n + 2
        P = np.zeros(N, complex)
        for k in range(K):
            th = 2 * np.pi * k / K
            R = np.ones(N)
            for a in A:
                R = R * (1 + (np.exp(1j * th) * a).real)
            P += 2 * np.exp(-1j * th) * R / K
        c = np.fft.fft(P) / N                      # Fourier coefficients, index = frequency mod N
        idx = [3 ** j for j in range(1, n + 1)]
        mask = np.ones(N, bool)
        mask[idx] = False
        muhat = 4 / 3 * (1 - c)
        nm = 4 / 3 * (1 + np.abs(P).mean())         # norm of mu = 4/3 (delta_0 - P dm)  (delta_0 singular, P dm absolutely continuous)
        g = sum(A)
        print(f"  n={n:2d}: ||mu|| = {nm:.3f} (<= 4), max|mu^| on the complement of Lambda = {np.abs(muhat[idx]).max():.1e}, "
              f"min|mu^| on Lambda = {np.abs(muhat[mask]).min():.3f}; norm of the projection >= {1 + np.abs(g).mean():.3f}, "
              f"1+sqrt(n/2) = {1 + (n / 2) ** .5:.3f}")


def part3():
    print("Part 3: (4.2) in Z_N, N = 3^10 or 2*3^9; random a")
    rng = np.random.default_rng(3)
    N1, N2 = 3 ** 10, 2 * 3 ** 9
    pw1 = [3 ** j for j in range(10)]
    sets = {
        "B = 2Z u {3^j}, x_j = 3^j": (N2, set(range(0, N2, 2)) | {3 ** j for j in range(1, 9)}, [3 ** j for j in range(1, 7)]),
        "B = {3^i + 3^j, i<j}, x_j = 3^(2j)+3^(2j+1)": (N1, {pw1[i] + pw1[j] for i in range(10) for j in range(i)}, [pw1[2 * j] + pw1[2 * j + 1] for j in range(4)]),
        "B = {3^i - 3^j, i!=j}, x_j = 3^(2j+1)-3^(2j)": (N1, {(pw1[i] - pw1[j]) % N1 for i in range(10) for j in range(10) if i != j}, [pw1[2 * j + 1] - pw1[2 * j] for j in range(4)]),
    }
    for name, (N, B, xs) in sets.items():
        t = np.arange(N)
        A = [np.exp(2j * np.pi * x * t / N) for x in xs]
        n = len(xs)
        worst = err = 0.0
        Bl = np.array(sorted(B))
        for trial in range(30):
            a = np.exp(2j * np.pi * rng.random(n)) * (1 if trial % 2 else rng.random(n))
            K = n + 2
            P = np.zeros(N, complex)
            for k in range(K):
                th = 2 * np.pi * k / K
                R = np.ones(N)
                for aj, e in zip(a, A):
                    R = R * (1 + (np.exp(1j * th) * aj * e).real)
                P += 2 * np.exp(-1j * th) * R / K
            c = np.fft.fft(P) / N
            want = np.zeros(N, complex)
            for aj, x in zip(a, xs):
                want[x % N] = aj
            err = max(err, np.abs(c[Bl] - want[Bl]).max())
            worst = max(worst, np.abs(P).mean())
        assert all(x % N in B for x in xs)
        print(f"  {name}: max ||P_a||_1 = {worst:.4f} (<= 2), max error of the coefficients of P_a on B = {err:.1e}")


if __name__ == "__main__":
    part1()
    part2()
    part3()
    print("no assertion failed")
