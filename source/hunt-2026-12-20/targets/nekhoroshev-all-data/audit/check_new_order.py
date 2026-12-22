#!/usr/bin/env python3
"""
Theorem 4 in the stronger form (time eps^{-4-delta}): complete instances of the new order of the choices, s = 1.

For given (theta, B, delta):  first r with 4/(r-2) < delta, then J, then a rational point (zeta, xi_1..xi_J) near xi_j = 1 + r M_{j-1}.
At this rational point EVERYTHING that the proof needs is checked without rounding (s = 1, so all numbers are rational):
  region (8.6), gamma = (1+zeta) - 2(L0+zeta) > 0, G = theta(M_J+zeta) - (1+zeta) > (B+2) gamma, 4(L0+zeta) < delta*gamma,
  and (K1), (K2) by complete enumeration (instance_modp.c).  Only the choice of J and the test of M_J(r)^2 >= 1 + 2J/(r(1+r)) for the
  ideal chain use floating point; the proof does not need them at the rational point.
Proposition 15 then gives ||u(t)||_{theta a} >= eps^{-B} for some t <= eps^{-4-delta} and all small eps, for these (theta, B, delta),
every a > 0, every p and every phi with phi''(0) != 0.
"""
import random, subprocess, sys, time
from fractions import Fraction as Fr
random.seed(20261222)

def ideal_J(r, theta, B):
    """least J with theta*M_J(r) - 1 > (B+2)(1-2/r), with a small margin; floating point, only used to choose J"""
    r = float(r); M = 1.0; J = 0; goal = (1 + (float(B) + 2) * (1 - 2 / r)) / float(theta) * 1.004
    while M <= goal: J += 1; M += 1 / (r * (1 + r * M))
    return J, M

def instance(theta, B, delta, r, zeta, D):
    theta, B, delta, r, zeta = map(Fr, (theta, B, delta, r, zeta))
    assert 4 / (r - 2) < delta
    J, Mf = ideal_J(r, theta, B)
    M = [Fr(1)]; xis = []; al = []; be = []
    for j in range(J):
        xi = Fr(round((1 + r * M[-1]) * D) + random.randrange(0, 12), D)
        xis.append(xi); al.append(M[-1] / (xi - 1)); be.append(-M[-1] / xi); M.append(M[-1] + al[-1] + be[-1])
    L0 = max(al); gam = 1 + zeta - 2 * (L0 + zeta); G = theta * (M[-1] + zeta) - 1 - zeta
    checks = {"region": 0 <= zeta < Fr(1, 10) and min(xis) > 1 and L0 < Fr(1, 2), "|beta_j|<alpha_j": all(-b < a for a, b in zip(al, be)),
              "gamma>0": gam > 0, "G>(B+2)gamma": G > (B + 2) * gam, "4(L0+zeta)<delta*gamma": 4 * (L0 + zeta) < delta * gam,
              "M_j^2=M_{j-1}^2+a^2+b^2": all(M[j + 1] ** 2 == M[j] ** 2 + al[j] ** 2 + be[j] ** 2 for j in range(J)),
              "ideal M_J^2>=1+2J/(r(1+r))": Mf ** 2 >= 1 + 2 * J / float(r * (1 + r))}
    print("theta=%s B=%s delta=%s: r=%s, J=%d, zeta=%s, denominators of xi_j divide %d" % (theta, B, delta, r, J, zeta, D))
    print("   L0=%.5f gamma=%.5f G=%.5f M_J=%.4f; exponent in the time %.4f < %s; exponent of the norm %.4f > %s"
          % (L0, gam, G, M[-1], 4 + 4 * (L0 + zeta) / gam, 4 + delta, G / gam - 1, B))
    print("   exact inequalities:", "all true" if all(checks.values()) else checks)
    inp = "%d %d %d\n" % (J, zeta.numerator, zeta.denominator) + "".join("%d %d\n" % (x.numerator, x.denominator) for x in xis)
    t = time.time(); p = subprocess.run(["./instance_modp"], input=inp, capture_output=True, text=True)
    print("   " + p.stdout.replace("\n", "\n   ").rstrip() + "\n   exit status %d (0 = (K1), (K2) hold), %.0f s" % (p.returncode, time.time() - t)); sys.stdout.flush()
    return all(checks.values()) and p.returncode == 0

if __name__ == "__main__":
    subprocess.run(["gcc", "-O3", "-march=native", "-o", "instance_modp", "instance_modp.c"], check=True)
    ok = True
    # odd and even data (zeta > 0), short chains
    ok &= instance("19/20", "1/10", 4, "61/20", "1/997", 1000)
    ok &= instance("9/10", "1/2", 4, "61/20", "1/997", 1000)
    # periodic case
    ok &= instance("9/10", 1, 4, "61/20", 0, 1000)
    ok &= instance("1/2", "1/2", 4, "61/20", 0, 1000)
    ok &= instance("1/2", 1, 4, "61/20", 0, 1000)
    ok &= instance("19/20", "1/10", 1, "61/10", 0, 1000)
    # odd and even data, half of the strip
    ok &= instance("1/2", "1/2", 4, "61/20", "1/997", 1000)
    print("ALL INSTANCES COMPLETE" if ok else "SOMETHING FAILED")
