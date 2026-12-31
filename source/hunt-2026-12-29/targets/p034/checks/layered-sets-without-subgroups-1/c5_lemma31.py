"""Lemma 3.1(b): how large can q(X+H)/(q(X)+q(H)) be for small sets?  (The lemma claims an absolute bound.)
Random search with hill climbing in Z, Z^2, Z/2^k x .., exact values of q."""
import random, sys, time
from qlib import q_exact, make
random.seed(11)
t0 = time.time()
budget = float(sys.argv[1]) if len(sys.argv) > 1 else 40
groups = {'Z': (None,), 'Z^2': (None, None), 'Z^3': (None,) * 3, '(Z/2)^6': (2,) * 6, '(Z/3)^4': (3,) * 4, 'Z/64': (64,), 'Z x Z/2 x Z/2': (None, 2, 2)}
res = {}
for name, mod in groups.items():
    add = make(mod)
    R = {1: 60, 2: 6, 3: 3}.get(len(mod), 3)

    def rnd():
        return tuple(random.randrange(m) if m else random.randint(-R, R) for m in mod)

    def ratio(X, H):
        s = {add(a, b) for a in X for b in H}
        qh, qx = q_exact(H, mod)[0], q_exact(X, mod)[0]
        if qh == 0:
            return 0, None
        q = q_exact(s, mod, 200000)[0]
        return q / (qx + qh), (q, qx, qh)
    best = (0, None, None, None)
    tend = time.time() + budget / len(groups)
    while time.time() < tend:
        X = [rnd() for _ in range(random.randint(1, 4))]
        H = [rnd() for _ in range(random.randint(1, 4))]
        try:
            v = ratio(X, H)
        except RuntimeError:
            continue
        for _ in range(60):
            if time.time() > tend:
                break
            X2, H2 = list(X), list(H)
            (X2 if random.random() < .5 else H2).__setitem__(0, rnd())
            random.shuffle(X2), random.shuffle(H2)
            try:
                w = ratio(X2, H2)
            except RuntimeError:
                continue
            if w[0] >= v[0]:
                X, H, v = X2, H2, w
        if v[0] > best[0]:
            best = (v[0], v[1], X, H)
    print(f'{name:>16}: max ratio {best[0]:.3f} with (q(X+H),q(X),q(H)) = {best[1]}   X={sorted(best[2])} H={sorted(best[3])}')
print('time', round(time.time() - t0, 1))
