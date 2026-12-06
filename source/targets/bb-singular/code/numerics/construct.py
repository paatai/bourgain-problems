#!/usr/bin/env python3
"""Build the exact certificates certs/r_n<n>.json (n = 2..10) for r(n) <= r.

Constructions (all exact, integer / rational):
 n = 2, 4, 8 (r = n+1): V = span(L_{e_0},...,L_{e_{n-1}}, E_11), L = left multiplication in C, H, O.
     Singular basis: E_11, E_11 - I, 2E_11 - I + L_{e_i} (i >= 1); det(E_11 + L_c) = |c|^{n-2}(|c|^2 + c_0).
 n = 5, 6 (r = 8): octonion product restricted to subspaces U1 x U2 with rational orthonormal bases
     (one Pythagorean vector (3e_0 + 4e_7)/5); exactly normed and already spanned by singular elements.
 n = 9 (r = 16): coordinate restriction (drop xi_0, eta_2) of the normed [10,10,16] map
     f((a,al),(b,be)) = (ab - conj(be) al, be a + al conj(b)); exactly normed, spanned by singular elements.
 n = 3, 7 (r = 4, 8): quaternion (resp. octonion) product on Im x Im, plus ONE entry perturbed by -1/2.
 n = 10 (r = 16): the [10,10,16] map plus ONE entry perturbed by -1/2.
For the last three, P^s = N^s + E^s with a single nonzero entry -1/2 in E, so sum E^T E = (1/4) e_q e_q^T
and the perturbation bound of certify.py holds with margin 3/4.
"""
import json
import os
import sys

from exact_la import (Q, ZERO, ONE, eye, zeros, sub, lin_comb, matvec, rank, flatten, inverse,
                      primitive_integer_vector, mat_to_json, qstr, det)
from algebras import restricted_product, left_mult_matrices, map_10_10_16, restrict_matrices, unit
from singular_tools import kernel_coefficients, small_vectors, random_int_vectors

HERE = os.path.dirname(os.path.abspath(__file__))
CERTS = os.path.join(HERE, "certs")


def integer_scale_matrix(Mt):
    """Positive rational kappa with kappa*Mt a primitive integer matrix."""
    flat = flatten(Mt)
    prim = primitive_integer_vector(flat)
    # primitive_integer_vector may flip the sign; recover kappa from a nonzero entry
    for a, p in zip(flat, prim):
        if a != 0:
            kappa = Q(p) / a
            break
    if kappa < 0:
        kappa = -kappa
    return kappa


def singular_basis(P, r, xs):
    """Greedy: from kernel vectors xs pick r singular elements of span(P) with independent coefficients."""
    chosen, coeffs = [], []
    for x in xs:
        for c in kernel_coefficients(P, x):
            if rank(coeffs + [c]) > len(coeffs):
                coeffs.append(c)
                chosen.append((x, c))
                if len(chosen) == r:
                    return chosen
    raise RuntimeError("singular elements do not span (found %d of %d)" % (len(chosen), r))


def cert_from_family(name, n, P, N, provenance, perturbation=None, xs=None):
    """P spans V (P^s = N^s + E^s); N is the exactly normed reference."""
    r = len(P)
    if xs is None:
        xs = small_vectors(n) + random_int_vectors(n, 200, seed=12345 + n)
    chosen = singular_basis(P, r, xs)
    Ms, Crows, kvs = [], [], []
    for x, c in chosen:
        Mt = lin_comb(c, P)
        kappa = integer_scale_matrix(Mt)
        Ms.append([[a * kappa for a in row] for row in Mt])
        Crows.append([Q(ci) * kappa for ci in c])
        kvs.append(list(x))
    W = inverse(Crows)  # sum_t W[s][t] M^t = sum_t W[s][t] sum_u C[t][u] P^u = P^s
    cert = {
        "name": name,
        "claim": "r(%d) <= %d" % (n, r),
        "n": n,
        "r": r,
        "M": [mat_to_json(m) for m in Ms],
        "kernel_vectors": kvs,
        "witness": {
            "type": "normed_reference_perturbation",
            "N": [mat_to_json(m) for m in N],
            "A": None,
            "B": None,
            "W": mat_to_json(W),
        },
        "provenance": provenance,
    }
    if perturbation is not None:
        cert["perturbation"] = perturbation
    return cert


def cert_enlarged_division_algebra(n):
    """n in (2, 4, 8): V = span(L_{e_0..e_{n-1}}, E_11)."""
    L = left_mult_matrices(n)
    E11 = zeros(n, n)
    E11[0][0] = ONE
    I = eye(n)
    Ms = [E11, sub(E11, I)]
    kvs = [[0, 1] + [0] * (n - 2), [1] + [0] * (n - 1)]
    for i in range(1, n):
        Ms.append([[2 * E11[p][q] - I[p][q] + L[i][p][q] for q in range(n)] for p in range(n)])
        x = [0] * n
        x[0], x[i] = 1, 1
        kvs.append(x)
    r = n + 1
    W = []
    W.append([1, -1] + [0] * (r - 2))             # L_{e_0} = I = M^0 - M^1
    for i in range(1, n):
        row = [-1, -1] + [0] * (r - 2)            # L_{e_i} = M^{i+1} - M^0 - M^1
        row[i + 1] = 1
        W.append(row)
    return {
        "name": "enlarged %s: span(L_e0..L_e%d, E11)" % ({2: "C", 4: "H", 8: "O"}[n], n - 1),
        "claim": "r(%d) <= %d" % (n, r),
        "n": n,
        "r": r,
        "M": [mat_to_json(m) for m in Ms],
        "kernel_vectors": kvs,
        "witness": {
            "type": "normed_reference_perturbation",
            "N": [mat_to_json(m) for m in L],
            "A": None,
            "B": None,
            "W": [[qstr(Q(v)) for v in row] for row in W],
        },
        "provenance": "V = span of left multiplications L_{e_p} of the %d-dim Cayley-Dickson algebra and E_11; "
                      "singular basis E_11, E_11 - I, 2E_11 - I + L_{e_i}; (N) inherited from the normed "
                      "subfamily L_{e_p} (W M = L exactly)." % n,
    }


def perturbed(N, entries, delta):
    P = [[row[:] for row in Ns] for Ns in N]
    for s, i, j, sg in entries:
        P[s][i][j] += sg * delta
    return P


def build_all():
    certs = {}
    for n in (2, 4, 8):
        certs[n] = cert_enlarged_division_algebra(n)

    half = Q("1/2")
    # n = 3
    ImH = [unit(k, 4) for k in (1, 2, 3)]
    N3 = restricted_product(4, ImH, ImH)
    ent3 = [(2, 0, 1, -1)]
    certs[3] = cert_from_family(
        "quaternion product on Im H x Im H, one entry perturbed", 3, perturbed(N3, ent3, half), N3,
        "N^s: f(xi,eta) = xi*eta (quaternions), xi, eta in Im H = <e1,e2,e3>; P = N with P[2][0][1] -= 1/2",
        perturbation={"entries(s,row,col,sign)": ent3, "delta": "1/2"})

    # n = 5, 6
    pyth = [Q(0)] * 8
    pyth[0], pyth[7] = Q("3/5"), Q("4/5")
    for n in (5, 6):
        U1 = [unit(k, 8) for k in range(n)]
        U2 = [unit(k, 8) for k in range(1, n)] + [pyth]
        Nn = restricted_product(8, U1, U2)
        certs[n] = cert_from_family(
            "octonion product on U1 x U2 (rational orthonormal bases), unperturbed", n, Nn, Nn,
            "f(xi,eta) = (U1 xi)(U2 eta) in O; U1 = <e0..e%d>, U2 = <e1..e%d, (3e0+4e7)/5>" % (n - 1, n - 1))

    # n = 7
    ImO = [unit(k, 8) for k in range(1, 8)]
    N7 = restricted_product(8, ImO, ImO)
    ent7 = [(5, 1, 3, -1)]
    certs[7] = cert_from_family(
        "octonion product on Im O x Im O, one entry perturbed", 7, perturbed(N7, ent7, half), N7,
        "N^s: f(xi,eta) = xi*eta (octonions), xi, eta in Im O; P = N with P[5][1][3] -= 1/2",
        perturbation={"entries(s,row,col,sign)": ent7, "delta": "1/2"})

    # n = 9, 10
    N10 = map_10_10_16()
    keep_xi = [k for k in range(10) if k != 0]
    keep_eta = [k for k in range(10) if k != 2]
    N9 = restrict_matrices(N10, keep_xi, keep_eta)
    certs[9] = cert_from_family(
        "[10,10,16] normed map restricted to coordinates (drop xi_0, eta_2), unperturbed", 9, N9, N9,
        "f((a,al),(b,be)) = (ab - conj(be) al, be a + al conj(b)), a,b in O, al,be in <e0,e1>; "
        "xi coordinate 0 and eta coordinate 2 set to zero")
    ent10 = [(10, 2, 6, -1)]
    certs[10] = cert_from_family(
        "[10,10,16] normed map, one entry perturbed", 10, perturbed(N10, ent10, half), N10,
        "f((a,al),(b,be)) = (ab - conj(be) al, be a + al conj(b)), a,b in O, al,be in <e0,e1>; "
        "P = N with P[10][2][6] -= 1/2",
        perturbation={"entries(s,row,col,sign)": ent10, "delta": "1/2"})
    return certs


def main():
    os.makedirs(CERTS, exist_ok=True)
    certs = build_all()
    for n in sorted(certs):
        path = os.path.join(CERTS, "r_n%02d.json" % n)
        with open(path, "w") as f:
            json.dump(certs[n], f, indent=1)
        hmax = max(abs(Q(v)) for m in certs[n]["M"] for row in m for v in row)
        print("wrote %s  (n=%d, r=%d, max |entry of M| = %s)" % (path, n, certs[n]["r"], hmax))


if __name__ == "__main__":
    main()
