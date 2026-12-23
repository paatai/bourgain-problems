# Lemma 3 for d = 1, m = 2, s = (1,-1), eps = 1, done independently and completely.
# psi_2 = tau psi_1 with signs tau_1..tau_L. At an interior site x (2 <= x <= L-1) the difference of the two equations is
#     (1 - tau_x tau_{x+1}) r_x + (1 - tau_x tau_{x-1}) / r_{x-1} = e_1 - e_2 =: 2c != 0,       r_x = psi_1(x+1)/psi_1(x).
# Call the edge (x,x+1) of type C if tau changes there, else N. Every interior site has at least one C edge. For given c the C-ratios next to
# an N edge are fixed (r = c on the left end of a chain, 1/r = c on its right end); a chain of n C-edges between two N-edges needs U_{n+1}(c) = 0
# (U_0 = 1, U_1 = X), so c is in a finite set. v_x = e_1 - r_x - 1/r_{x-1}; with mu = e_1 - c:
#     v_x = mu (C,C),   v_x = mu - r_x (C,N),   v_x = mu - 1/r_{x-1} (N,C);   v_1 and v_L are free (psi_j(0), psi_j(L+1) are free).
# Result to test: D has interior points exactly for L <= 6. So a relation psi_1^2 = psi_2^2 CAN hold on 6 neighbouring sites for every
# potential, and Lemma 3 (which takes L = 35 here) is not a statement about small boxes.
import itertools, random, math
from fractions import Fraction as F
random.seed(5)

def chains(pattern):
    """lengths of the C-chains with an N edge on both sides"""
    out, i = [], 0
    n = len(pattern)
    while i < n:
        if pattern[i] == 'C':
            j = i
            while j < n and pattern[j] == 'C':
                j += 1
            if i > 0 and j < n:
                out.append(j - i)
            i = j
        else:
            i += 1
    return out

def common_c(ns):
    """is there c != 0 with U_{n+1}(c) = 0 and U_k(c) != 0 (1 <= k <= n) for all n in ns?  roots c = 2 cos(pi j/(n+2))"""
    if not ns:
        return True
    n0 = ns[0]
    for j in range(1, n0 + 2):
        ok = True
        if 2 * j == n0 + 2:
            continue                                   # c = 0
        for n in ns:                                   # theta = pi j/(n0+2); need sin((n+2) theta) = 0, sin((k+1) theta) != 0 for k <= n
            if (j * (n + 2)) % (n0 + 2) != 0:
                ok = False
            if any((j * (k + 1)) % (n0 + 2) == 0 for k in range(1, n + 1)):
                ok = False
        if ok:
            return True
    return False

def rank(M):
    M = [r[:] for r in M]; rk = 0
    if not M: return 0
    for c in range(len(M[0])):
        p = next((i for i in range(rk, len(M)) if M[i][c] != 0), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and M[i][c] != 0:
                f = M[i][c] / M[rk][c]; M[i] = [x - f * y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk

def dim_image(pattern, L):
    """rank of the map (mu, r of the N edges) -> (v_2..v_{L-1}) at a random point, plus 2 for v_1, v_L"""
    N = [i for i, t in enumerate(pattern) if t == 'N']          # edge i joins the sites i+1, i+2
    r = {i: F(random.randint(2, 50), random.randint(1, 9)) for i in N}
    J = []
    for x in range(2, L):                                       # interior sites
        left, right = x - 2, x - 1                              # edges
        row = [F(1)] + [F(0)] * len(N)
        if right in r: row[1 + N.index(right)] = F(-1)
        if left in r: row[1 + N.index(left)] = 1 / r[left] ** 2
        J.append(row)
    return 2 + rank(J)

def dim_D(L):
    best, arg = -1, None
    for pat in itertools.product('CN', repeat=L - 1):
        if any(pat[i] == pat[i + 1] == 'N' for i in range(L - 2)): continue
        if not common_c(chains(pat)): continue
        dm = dim_image(pat, L)
        if dm > best: best, arg = dm, ''.join(pat)
    return best, arg

print("L : dimension of D(2,(1,-1)) for d = 1, best pattern of edges")
for L in range(3, 16):
    dm, arg = dim_D(L)
    print("%2d : %2d  %s  %s" % (L, dm, arg, "interior points" if dm == L else "null set"))
    assert (dm == L) == (L <= 6)

# explicit check for L = 6: for random v solve for mu, r and verify all equations in floating point (relative error printed)
worst = 0.0
for _ in range(1000):
    v = [random.uniform(-3, 3) for _ in range(6)]
    # pattern N C N C N, c = 1 (e_1 - e_2 = 2): (v_3 - mu)(v_4 - mu) = 1, r_1 = 1/(mu - v_2), r_3 = mu - v_3, r_5 = mu - v_5, r_2 = r_4 = 1
    s, p = v[2] + v[3], v[2] * v[3]
    mu = (s + math.sqrt(s * s - 4 * (p - 1))) / 2
    r = {1: 1 / (mu - v[1]), 2: 1.0, 3: mu - v[2], 4: 1.0, 5: mu - v[4]}
    e1, e2 = mu + 1, mu - 1
    psi1 = {1: 1.0}
    for x in range(1, 6): psi1[x + 1] = psi1[x] * r[x]
    tau = {1: 1, 2: 1, 3: -1, 4: -1, 5: 1, 6: 1}
    psi2 = {x: tau[x] * psi1[x] for x in psi1}
    for ps, e in ((psi1, e1), (psi2, e2)):                       # psi(0), psi(7) from the equations at 1 and 6
        ps[0] = (e - v[0]) * ps[1] - ps[2]; ps[7] = (e - v[5]) * ps[6] - ps[5]
        for x in range(1, 7):
            scale = max(abs(ps[x - 1]), abs(ps[x + 1]), abs((e - v[x - 1]) * ps[x]), 1e-300)
            worst = max(worst, abs(ps[x + 1] + ps[x - 1] + (v[x - 1] - e) * ps[x]) / scale)
    assert all(ps != 0 for ps in list(psi1.values())[:6])
print("L = 6: for 1000 random v an exact pair with E_1 - E_2 = 2 and psi_1^2 = psi_2^2 on the 6 sites; largest relative residual %.1e" % worst)
