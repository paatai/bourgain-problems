"""Recompute the 12 rows of the constructor's table 10(a) with the auditor's code (lemma2_check.py).

The constructor diagonalises on the full product SL(2,p1) x SL(2,p2).  Here the norm on V is computed on
H_1 x (F_p^2 - 0) in the three sectors c in {0, 1, nonsquare} of the right action of U, so the two
computations share no code and no linear algebra.  Last column: is hypothesis (iii) of Lemma 2, d_2 >= 4|H_1|^2, true?
"""
import itertools
import lemma2_check as L

ROWS = [(2, 1, 29, 3, .6000, .9088, .9104), (2, 1, 29, 7, .6000, .9229, .9297), (2, 1, 37, 5, .6000, .8913, .8975),
        (2, 1, 53, 2, .6000, .9385, .9385), (2, 1, 53, 11, .6000, .9013, .9100), (2, 1, 71, 7, .6000, .9226, .9226),
        (3, 1, 29, 3, .7464, .9088, .9139), (3, 2, 37, 5, .7464, .8913, .9128), (5, 1, 7, 3, .8472, .8236, .9133),
        (5, 2, 7, 1, .8000, .8828, .8956), (5, 3, 11, 2, .8000, .9106, .9106), (5, 2, 13, 5, .8000, .8657, .9391)]


def vec_perm(m, p):
    """permutation of F_p^2 - 0 given by the matrix m; a faithful representation of SL(2,p)"""
    pts = [v for v in itertools.product(range(p), repeat=2) if v != (0, 0)]
    pos = {v: i for i, v in enumerate(pts)}
    a, b, c, d = m
    return tuple(pos[((a * x + b * y) % p, (c * x + d * y) % p)] for x, y in pts)


if __name__ == '__main__':
    worst = 0.0
    for p1, t1, p2, t2, c1, c2, cv in ROWS:
        name = f'SL2({p1}),t={t1}'
        L.SMALL[name] = [vec_perm((1, 1, 0, 1), p1), vec_perm((1, 0, t1, 1), p1)]
        r = L.experiment(name, p2, (1, 1, 0, 1), (1, 0, t2, 1), do_returns=False, do_image=p1 < 5)
        dev = max(abs(r['n1'] - c1), abs(r['n2'] - c2), abs(r['nV'] - cv))
        worst = max(worst, dev)
        print(f"p1={p1} t1={t1} p2={p2:2d} t2={t2:2d} |H1|={r['h1']:3d} onto={r['onto']} factor1={r['n1']:.4f} factor2={r['n2']:.4f} "
              f"V={r['nV']:.4f}  table: {c1:.4f} {c2:.4f} {cv:.4f}  max deviation {dev:.1e}  d2={r['d2']} 4|H1|^2={r['thr']} (iii)={r['iii']}",
              flush=True)
    print(f'largest deviation from the table: {worst:.1e}  (the table has 4 decimals)')
