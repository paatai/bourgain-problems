"""Equal-area partition of S^2 in the way of Bourgain-Lindenstrauss, Lemma 1 (n = 3), and
clusters with exact barycentre.  Coordinates: longitude phi, z = sin(latitude); the
normalised area is dphi dz / (4 pi).  Used by the other scripts of this folder."""
import numpy as np


def partition(M, ratio=3.5):
    """M even.  Returns arrays phi0, u, z0, w, good: cell = [phi0-u,phi0+u] x [z0-w,z0+w]."""
    assert M % 2 == 0
    side = np.sqrt(4 * np.pi / M)
    cells, z, used = [], 0.0, 0
    while True:
        lat = np.arcsin(z)
        k = max(1, int(round(2 * np.pi * np.cos(lat) / side)))
        z1 = z + 2.0 * k / M
        if used + k > M // 2 or z1 >= 1:
            break
        if (np.pi / 2 - lat) / (np.pi / 2 - np.arcsin(z1)) >= ratio:
            break
        cells += [(2 * np.pi * (i + 0.5) / k, np.pi / k, (z + z1) / 2, (z1 - z) / 2, True) for i in range(k)]
        used += k
        z = z1
    k = M // 2 - used                      # polar cap, k sectors, not GSP
    cells += [(2 * np.pi * (i + 0.5) / k, np.pi / k, (z + 1) / 2, (1 - z) / 2, False) for i in range(k)]
    up = np.array([c[:4] for c in cells], float)
    good = np.array([c[4] for c in cells])
    lo = up.copy()
    lo[:, 2] *= -1
    P = np.vstack([up, lo])
    return P[:, 0], P[:, 1], P[:, 2], P[:, 3], np.concatenate([good, good])


def point(phi, z):
    r = np.sqrt(np.clip(1 - z * z, 0, None))
    return np.stack([r * np.cos(phi), r * np.sin(phi), z], -1)


def barycentre(phi0, u, z0, w):
    F = lambda t: 0.5 * (t * np.sqrt(np.clip(1 - t * t, 0, None)) + np.arcsin(np.clip(t, -1, 1)))
    r = (F(z0 + w) - F(z0 - w)) / (2 * w)
    s = np.sin(u) / u
    return np.array([r * s * np.cos(phi0), r * s * np.sin(phi0), z0])


def cluster(cell, L, rng, tries=2000):
    """L points of the cell whose mean is exactly the barycentre of the cell (Newton correction)."""
    phi0, u, z0, w = cell
    b = barycentre(*cell)
    for _ in range(tries):
        t = rng.uniform(-1, 1, (L, 2))
        for _ in range(12):
            phi, z = phi0 + u * t[:, 0], z0 + w * t[:, 1]
            if np.abs(z).max() >= 1:
                break
            Y = point(phi, z)
            e = Y.mean(0) - b
            if np.abs(e).max() < 1e-15:
                break
            r = np.sqrt(1 - z * z)
            dphi = np.stack([-r * np.sin(phi), r * np.cos(phi), 0 * phi], -1) * u / L
            dz = np.stack([-z / r * np.cos(phi), -z / r * np.sin(phi), 1 + 0 * z], -1) * w / L
            J = np.concatenate([dphi, dz]).T            # 3 x 2L
            t = t - np.linalg.lstsq(J, e, rcond=None)[0].reshape(2, L).T
        if np.abs(t).max() <= 1 and np.abs(e).max() < 1e-14:
            return Y
    raise RuntimeError('no cluster found')


def pairs(M, S, L, rng):
    """Returns Y (cells*S, 2, L, 3), centres, good, index of the cell."""
    phi0, u, z0, w, good = partition(M)
    out, idx = [], []
    for p in range(M):
        c = (phi0[p], u[p], z0[p], w[p])
        for _ in range(S):
            if good[p]:
                out.append(np.stack([cluster(c, L, rng), cluster(c, L, rng)]))
            else:
                t = rng.uniform(-1, 1, (2, 2))
                q = point(phi0[p] + u[p] * t[:, 0], z0[p] + w[p] * t[:, 1])
                out.append(np.repeat(q[:, None, :], L, 1))
            idx.append(p)
    return np.array(out), point(phi0, z0), good, np.array(idx)


if __name__ == '__main__':
    for M in (16, 64, 256, 1024, 4096, 16384):
        phi0, u, z0, w, good = partition(M)
        D = M ** -0.5
        area = (2 * u) * (2 * w) / (4 * np.pi)
        corner = point(np.stack([phi0 - u, phi0 + u, phi0 - u, phi0 + u]), np.stack([z0 - w, z0 - w, z0 + w, z0 + w]))
        diam = max(np.linalg.norm(corner[a] - corner[b], axis=-1).max() for a in range(4) for b in range(4))
        print(f'M={M:6d}  cells={len(u)}  max|area*M-1|={np.abs(area*M-1).max():.1e}  diam/D={diam/D:.2f}  bad cells={(~good).sum()}')
