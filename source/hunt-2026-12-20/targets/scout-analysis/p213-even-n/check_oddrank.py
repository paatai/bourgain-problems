# Sanity check for Theorem B in NOTE.md (not a part of the proof):
# V = V0 + R M, V0 from quaternion/octonion multiplication (so V satisfies (N)), M random of odd rank m < n.
# We find singular elements A + t M (A random in V) by root finding and check that they span V.
import numpy as np
rng = np.random.default_rng(5)

def cd(a, b):
    n = len(a)
    if n == 1:
        return np.array([a[0] * b[0]])
    h = n // 2
    a1, a2, b1, b2 = a[:h], a[h:], b[:h], b[h:]
    conj = lambda x: np.concatenate([[x[0]], -x[1:]]) if len(x) > 1 else x
    return np.concatenate([cd(a1, b1) - cd(conj(b2), a2), cd(b2, a1) + cd(a2, conj(b1))])

def restricted_space(N, n):
    # bilinear map R^n x R^n -> R^N, (xi, eta) -> xi*eta, restricted to random n-dimensional subspaces of the division algebra
    U = np.linalg.qr(rng.standard_normal((N, n)))[0]
    W = np.linalg.qr(rng.standard_normal((N, n)))[0]
    B = np.zeros((N, n, n))
    for i in range(n):
        for j in range(n):
            B[:, j, i] = cd(U[:, i], W[:, j])
    return [B[s] for s in range(N)]

def min_pairing(V, k=20000):
    xi = rng.standard_normal((k, V.shape[1])); xi /= np.linalg.norm(xi, axis=1)[:, None]
    et = rng.standard_normal((k, V.shape[1])); et /= np.linalg.norm(et, axis=1)[:, None]
    vals = np.einsum('ki,sij,kj->ks', et, V, xi)
    return np.min(np.linalg.norm(vals, axis=1))

def singular_directions(V, M, samples=400):
    pts = [M / np.linalg.norm(M)]
    d = V.shape[0]
    for _ in range(samples):
        c = rng.standard_normal(d)
        A = np.tensordot(c, V, axes=(0, 0))
        ts = np.linspace(-50, 50, 2001)
        vals = np.array([np.linalg.slogdet(A + t * M)[0] * np.exp(np.linalg.slogdet(A + t * M)[1]) for t in ts])
        s = np.sign(vals)
        idx = np.where(s[:-1] * s[1:] < 0)[0]
        for i in idx[:1]:
            lo, hi = ts[i], ts[i + 1]
            flo = vals[i]
            for _ in range(80):
                mid = (lo + hi) / 2
                fm = np.linalg.det(A + mid * M)
                if fm * flo > 0:
                    lo = mid
                else:
                    hi = mid
            X = A + lo * M
            pts.append(X / np.linalg.norm(X))
    return np.array(pts)

ok = True
for (N, n) in [(4, 4), (8, 5), (8, 6), (8, 7)]:
    for m in range(1, n, 2):
        V0 = np.array(restricted_space(N, n))
        M = rng.standard_normal((n, m)) @ rng.standard_normal((m, n))
        V = np.concatenate([V0, M[None]])
        d = np.linalg.matrix_rank(V.reshape(len(V), -1))
        basis = np.linalg.svd(V.reshape(len(V), -1), full_matrices=False)[2][:d].reshape(d, n, n)
        mp = min_pairing(basis)
        P = singular_directions(basis, M)
        r = np.linalg.matrix_rank(P.reshape(len(P), -1), tol=1e-6)
        ok &= (r == d)
        print(f'n={n} rank M={m} dim V={d} min|pairing| (sampled)={mp:.3f} span of singular elements={r}')
print('ALL SPANNED' if ok else 'PROBLEM')
