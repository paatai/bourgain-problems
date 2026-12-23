# Lemma 3': adversarial search.  For every s', beta: ALL tau of the interval with (7.7), not only one.
# min |f1| over Gamma, margin in (7.6), Step 2, all by fine grids in w (|f1| from (7.5), which x2 verified).
import numpy as np
rng = np.random.default_rng(11)
iota = 1e-6
def f1abs2(sp, tau, beta, w):
    D = 2 * sp * np.sinh(tau) * np.sin(w) + 2 * tau + iota
    th = 2 * sp * np.cosh(tau) * np.cos(w) - 2 * w + beta
    return np.exp(-2 * tau - iota) * (2 * np.cosh(D) + 2 * np.cos(th)), D, th
def taus(sp, beta, lo, hi):
    P = 0.0 if np.cos(beta) >= 0 else np.pi
    a, b = 2 * sp * np.cosh(lo), 2 * sp * np.cosh(hi)
    k = np.arange(np.ceil((a - P) / (2 * np.pi)), np.floor((b - P) / (2 * np.pi)) + 1)
    return np.arccosh((P + 2 * np.pi * k) / (2 * sp))
res = {'a': [9, None], 'b': [9, None]}; m76 = [9, None]; m2 = [9, None]; none = {'a': 0, 'b': 0}; N = 0; mean_c = [-9, None]
def grid(sp):
    # dense near sin w = 0, coarse elsewhere
    h = min(0.6, 12 / sp**0.5)
    g = np.linspace(-h, h, 6001)
    return np.concatenate([g, g + np.pi, np.linspace(0, 2 * np.pi, 4001)])
sps = np.concatenate([np.linspace(33, 36, 61), np.linspace(36, 80, 60), np.exp(rng.uniform(np.log(80), np.log(5000), 60))])
for sp in sps:
    w = grid(sp); u = sp**-.5
    wm = (np.arange(200000) + .5) * 2 * np.pi / 200000 if sp < 80 else None
    for beta in np.concatenate([np.linspace(-np.pi, np.pi, 25)[:-1], [np.pi / 2 - 1e-9, np.pi / 2 + 1e-9, -np.pi / 2 + 1e-9, -np.pi / 2 - 1e-9]]):
        for key, lo, hi in (('a', .25, .5), ('b', u, 2.7 * u)):
            tt = taus(sp, beta, lo, hi)
            if len(tt) == 0: none[key] += 1; continue
            for tau in (tt if key == 'b' or len(tt) < 6 else tt[[0, 1, -2, -1]]):
                N += 1
                v, D, th = f1abs2(sp, tau, beta, w); x = np.sqrt(v.min())
                if x < res[key][0]: res[key] = [x, (sp, beta, tau)]
                if key == 'b':
                    ok = np.abs(D) < 30
                    mar = .5 * np.log(2 * np.cosh(D[ok]) + 2 * np.cos(th[ok])) - .5 * np.abs(D[ok]) + 1.25 * np.exp(-np.abs(D[ok]))
                    if mar.min() < m76[0]: m76 = [mar.min(), (sp, beta, tau)]
                    if wm is not None:
                        v, D, _ = f1abs2(sp, tau, beta, wm); B = sp * np.sinh(tau)
                        m = .5 * np.log(v).mean(); lb = 2 * B / np.pi - tau - iota / 2 - .50125 / B
                        if m - lb < m2[0]: m2 = [m - lb, (sp, beta, tau)]
                        c = np.exp(-np.abs(D)).mean() * B
                        if c > mean_c[0]: mean_c = [c, (sp, beta, tau)]
print('lines tested', N, ' no tau in the interval:', none)
print("(a) min|f1| =", res['a']); print("(b) min|f1| =", res['b'])
print('(7.6) smallest margin', m76); print('Step 2: smallest m(tau) - lower bound', m2); print('B * mean exp(-|D|): largest', mean_c, '(claimed <= .401)')
