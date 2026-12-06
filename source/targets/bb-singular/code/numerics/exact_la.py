"""Exact rational linear algebra (no floating point anywhere).

All matrices are lists of lists of fractions.Fraction (or int).  Used by the
certifier (certify.py), the witness-free branch-and-bound (bnb_check.py) and the
constructions (construct.py).
"""
from fractions import Fraction
from math import gcd

ZERO = Fraction(0)
ONE = Fraction(1)


def Q(x):
    """Exact rational from int / Fraction / string ('p/q', '-3', '7/2').  Floats are rejected."""
    if isinstance(x, bool):
        raise TypeError("bool is not a rational")
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return Fraction(x)
    if isinstance(x, str):
        s = x.strip()
        if any(ch in s for ch in "eE."):
            raise TypeError("only integer or p/q strings are accepted: %r" % x)
        return Fraction(s)
    raise TypeError("non-exact entry of type %s: %r" % (type(x).__name__, x))


def qstr(x):
    x = Fraction(x)
    return str(x.numerator) if x.denominator == 1 else "%d/%d" % (x.numerator, x.denominator)


def mat(rows):
    return [[Q(v) for v in row] for row in rows]


def mat_to_json(A):
    return [[qstr(v) for v in row] for row in A]


def zeros(m, n):
    return [[ZERO] * n for _ in range(m)]


def eye(n):
    return [[ONE if i == j else ZERO for j in range(n)] for i in range(n)]


def shape(A):
    return (len(A), len(A[0]) if A else 0)


def transpose(A):
    return [list(col) for col in zip(*A)]


def add(A, B):
    return [[a + b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def sub(A, B):
    return [[a - b for a, b in zip(ra, rb)] for ra, rb in zip(A, B)]


def scal(c, A):
    c = Q(c)
    return [[c * a for a in row] for row in A]


def matmul(A, B):
    Bt = transpose(B)
    return [[sum((a * b for a, b in zip(row, col)), ZERO) for col in Bt] for row in A]


def matvec(A, x):
    return [sum((a * b for a, b in zip(row, x)), ZERO) for row in A]


def lin_comb(coeffs, mats):
    """sum_t coeffs[t] * mats[t]."""
    m, n = shape(mats[0])
    out = zeros(m, n)
    for c, X in zip(coeffs, mats):
        c = Q(c)
        if c == 0:
            continue
        for i in range(m):
            oi, xi = out[i], X[i]
            for j in range(n):
                if xi[j]:
                    oi[j] += c * xi[j]
    return out


def flatten(A):
    return [v for row in A for v in row]


def is_zero_matrix(A):
    return all(v == 0 for row in A for v in row)


def rref(A):
    """Reduced row echelon form over Q.  Returns (R, pivot_columns)."""
    R = [[Q(v) for v in row] for row in A]
    m, n = shape(R)
    piv = []
    r = 0
    for c in range(n):
        if r >= m:
            break
        p = None
        for i in range(r, m):
            if R[i][c] != 0:
                p = i
                break
        if p is None:
            continue
        R[r], R[p] = R[p], R[r]
        inv = 1 / R[r][c]
        R[r] = [v * inv for v in R[r]]
        for i in range(m):
            if i != r and R[i][c] != 0:
                f = R[i][c]
                R[i] = [a - f * b for a, b in zip(R[i], R[r])]
        piv.append(c)
        r += 1
    return R, piv


def rank(A):
    if not A:
        return 0
    return len(rref(A)[1])


def nullspace(A):
    """Basis (list of vectors) of {x : A x = 0} over Q."""
    m, n = shape(A)
    R, piv = rref(A)
    free = [c for c in range(n) if c not in piv]
    basis = []
    for f in free:
        x = [ZERO] * n
        x[f] = ONE
        for i, pc in enumerate(piv):
            x[pc] = -R[i][f]
        basis.append(x)
    return basis


def solve_left(C, Y):
    """Return X with X C = Y (C square invertible), i.e. X = Y C^{-1}."""
    return transpose(solve(transpose(C), transpose(Y)))


def solve(A, B):
    """Solve A X = B for square invertible A (exact).  B is a matrix."""
    n = len(A)
    aug = [list(map(Q, A[i])) + list(map(Q, B[i])) for i in range(n)]
    R, piv = rref(aug)
    if piv[:n] != list(range(n)):
        raise ValueError("singular system")
    return [row[n:] for row in R[:n]]


def inverse(A):
    return solve(A, eye(len(A)))


def primitive_integer_vector(v):
    """Scale a rational vector to a primitive integer vector (first nonzero entry positive)."""
    v = [Q(a) for a in v]
    den = 1
    for a in v:
        den = den * a.denominator // gcd(den, a.denominator)
    w = [int(a * den) for a in v]
    g = 0
    for a in w:
        g = gcd(g, abs(a))
    if g == 0:
        return w
    w = [a // g for a in w]
    for a in w:
        if a != 0:
            if a < 0:
                w = [-b for b in w]
            break
    return w


def integer_scale_rows(A):
    """Return (Aint, scales) with Aint[i] = scales[i] * A[i] integral, scales > 0."""
    out, sc = [], []
    for row in A:
        den = 1
        for a in row:
            a = Q(a)
            den = den * a.denominator // gcd(den, a.denominator)
        out.append([int(Q(a) * den) for a in row])
        sc.append(den)
    return out, sc


def bareiss_det_int(M):
    """Exact determinant of an integer square matrix (fraction-free Bareiss, row pivoting)."""
    M = [list(row) for row in M]
    n = len(M)
    if n == 0:
        return 1
    sign = 1
    prev = 1
    for k in range(n - 1):
        if M[k][k] == 0:
            for i in range(k + 1, n):
                if M[i][k] != 0:
                    M[k], M[i] = M[i], M[k]
                    sign = -sign
                    break
            else:
                return 0
        pk = M[k][k]
        for i in range(k + 1, n):
            Mi, Mk = M[i], M[k]
            mik = Mi[k]
            for j in range(k + 1, n):
                q, rem = divmod(Mi[j] * pk - mik * Mk[j], prev)
                assert rem == 0
                Mi[j] = q
        prev = pk
    return sign * M[n - 1][n - 1]


def det(A):
    """Exact determinant of a rational square matrix."""
    Ai, sc = integer_scale_rows(A)
    d = Fraction(bareiss_det_int(Ai))
    for s in sc:
        d /= s
    return d


def leading_minors_int(S):
    """Leading principal minors of an integer square matrix via Bareiss without pivoting.

    Returns the list [D_1, ..., D_k] where computation stops early (after a
    non-positive minor) since then positive definiteness already fails."""
    M = [list(row) for row in S]
    n = len(M)
    out = []
    prev = 1
    for k in range(n):
        pk = M[k][k]
        out.append(pk)
        if pk <= 0:
            return out
        for i in range(k + 1, n):
            Mi, Mk = M[i], M[k]
            mik = Mi[k]
            for j in range(k + 1, n):
                q, rem = divmod(Mi[j] * pk - mik * Mk[j], prev)
                assert rem == 0
                Mi[j] = q
        prev = pk
    return out


def common_denominator(A):
    den = 1
    for row in A:
        for a in row:
            a = Q(a)
            den = den * a.denominator // gcd(den, a.denominator)
    return den


def is_symmetric(S):
    n = len(S)
    return all(Q(S[i][j]) == Q(S[j][i]) for i in range(n) for j in range(i + 1, n))


def is_positive_definite(S):
    """Exact test of S > 0 (S rational symmetric) by Sylvester's criterion."""
    if not is_symmetric(S):
        raise ValueError("matrix not symmetric")
    D = common_denominator(S)
    Si = [[int(Q(a) * D) for a in row] for row in S]
    mins = leading_minors_int(Si)
    return len(mins) == len(S) and all(m > 0 for m in mins)


def frob2(A):
    return sum((a * a for row in A for a in row), ZERO)


def trace(A):
    return sum((A[i][i] for i in range(len(A))), ZERO)


def fmt_dec(x, digits=6):
    """Decimal display of a rational using only integer arithmetic (display only)."""
    x = Fraction(x)
    if x == 0:
        return "0"
    s = "-" if x < 0 else ""
    x = abs(x)
    e = 0
    while x >= 10:
        x /= 10
        e += 1
    while x < 1:
        x *= 10
        e -= 1
    m = round(x * 10 ** (digits - 1))
    if m >= 10 ** digits:
        m //= 10
        e += 1
    ms = str(m)
    mant = ms[0] + ("." + ms[1:] if len(ms) > 1 else "")
    return "%s%se%+d" % (s, mant, e)
