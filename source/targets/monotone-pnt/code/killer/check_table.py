"""KILLER check 2 (NUMERICAL, floating point).

For n in the argument list:
  * level-<=2 table of hat(U Lam), hat(D Lam) against the claimed values
      U: (n-1)/2, -(n-1)/2, -1/2 (S={j}), +1/2 (S={0,j}), 0 (S={j,k}, j,k>=1)
      D: (n+1)/2, -(n-3)/2, +1/2, -1/2, 0
  * Walsh mass of Lam by level k (excluding S = {} and {0}) -- the quantity in Prop. 2 --
    compared with a Cramer-type random model (odd x 'prime' with prob 2/log x, weight log x);
  * normalized L^2 norms ||U Lam||_2 / n, ||D Lam||_2 / n (pair-sieve input (C)) and the
    mass of U Lam above level m.
Usage: python3 check_table.py 20 22 24 26
"""
import sys
import numpy as np
from common import walsh, popcount_array, up_shadow, down_shadow, von_mangoldt

rng = np.random.default_rng(2026)


def cramer_lambda(n):
    N = 1 << n
    x = np.arange(N, dtype=np.float64)
    lg = np.log(np.maximum(x, 2.0))
    prob = np.where((np.arange(N) & 1) == 1, np.minimum(1.0, 2.0 / lg), 0.0)
    prob[1] = 0.0
    hit = rng.random(N) < prob
    lam = np.where(hit, lg, 0.0)
    return lam


def level_masses(hat, pc, kmax):
    out = []
    for k in range(kmax + 1):
        m = pc == k
        out.append(float(np.sum(hat[m] ** 2)))
    return out


def table(n):
    N = 1 << n
    pc = popcount_array(n)
    lam, isp = von_mangoldt(n)
    hL = walsh(lam)
    print(f"\n=== n = {n} ===")
    print(f"hatLam({{}}) = {hL[0]:.6f}   hatLam({{0}}) = {hL[1]:.6f}   "
          f"(PNT: 1 + small, -hatLam({{}}) + 2(n-1)log2/2^n = {-hL[0] + 2*(n-1)*np.log(2)/N:.6f})")
    lv = level_masses(hL, pc, 8)
    lv[1] -= hL[1] ** 2
    cr = cramer_lambda(n)
    hC = walsh(cr)
    lvc = level_masses(hC, pc, 8)
    lvc[1] -= hC[1] ** 2
    print("level k : mass of hatLam at level k (S != {}, {0})  |  Cramer model  |  ratio")
    for k in range(1, 9):
        print(f"   {k}: {lv[k]:.3e}  |  {lvc[k]:.3e}  |  {lv[k]/lvc[k]:.3f}")
    top = np.argsort(-np.abs(hL[(pc >= 1) & (pc <= 4) & (np.arange(N) != 1)]))[:5]
    idx = np.nonzero((pc >= 1) & (pc <= 4) & (np.arange(N) != 1))[0][top]
    print("largest |hatLam(S)|, 1<=|S|<=4, S!={0}: " +
          ", ".join(f"S={[j for j in range(n) if s >> j & 1]}:{hL[s]:+.2e}" for s in idx))
    del hC, cr
    for name, op, pred in (("U", up_shadow, ((n - 1) / 2, -(n - 1) / 2, -0.5, 0.5)),
                           ("D", down_shadow, ((n + 1) / 2, -(n - 3) / 2, 0.5, -0.5))):
        G = op(lam, n)
        h = walsh(G)
        js = np.arange(1, n)
        single = h[1 << js]
        pair0 = h[(1 << js) | 1]
        pairs = [h[(1 << j) | (1 << k)] for j in range(1, n) for k in range(j + 1, n)]
        norm2 = np.sqrt(np.mean(G ** 2))
        print(f"{name}Lam: hat({{}})={h[0]:.5f} (pred {pred[0]:.2f}), hat({{0}})={h[1]:.5f} "
              f"(pred {pred[1]:.2f})")
        print(f"      hat({{j}}) in [{single.min():+.5f},{single.max():+.5f}] (pred {pred[2]:+.2f}); "
              f"hat({{0,j}}) in [{pair0.min():+.5f},{pair0.max():+.5f}] (pred {pred[3]:+.2f}); "
              f"max|hat({{j,k}})|={np.max(np.abs(pairs)):.2e} (pred 0)")
        tail = [float(np.sum(h[pc > m] ** 2)) for m in (2, 4, 6, 8)]
        print(f"      ||{name}Lam||_2/n = {norm2/n:.4f}, ||{name}Lam||_1/n = {np.mean(G)/n:.4f}, "
              f"mass above level m=2,4,6,8 (/n^2): " + ", ".join(f"{t/n**2:.3f}" for t in tail))
        del G, h


if __name__ == '__main__':
    for a in sys.argv[1:]:
        table(int(a))
        sys.stdout.flush()
