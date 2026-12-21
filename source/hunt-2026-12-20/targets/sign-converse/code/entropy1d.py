"""Pattern distribution of (sign sin(2 pi a y))_{a in A}, y uniform on [0,1): exact cell lengths (Fractions),
Shannon entropy H (printed as float) compared with |A| ln 2.  Illustration for Proposition E (numerical only)."""
from fractions import Fraction
from math import gcd, log
from signs1d import Q


def pattern_measures(A):
    flips = {}
    for j, a in enumerate(A):
        q0 = 2 * a
        for k in range(1, q0):
            g = gcd(k, q0)
            key = (k // g, q0 // g)
            flips[key] = flips.get(key, 0) | (1 << j)
    assert max(A) < 10 ** 6
    keys = sorted(flips, key=lambda pq: pq[0] / pq[1])
    meas = {}
    mask = 0
    prev = Fraction(0)
    for key in keys:
        x = Fraction(key[0], key[1])
        meas[mask] = meas.get(mask, Fraction(0)) + (x - prev)
        mask ^= flips[key]
        prev = x
    meas[mask] = meas.get(mask, Fraction(0)) + (1 - prev)
    # after the 2a - 1 interior breakpoints of each a, every sine is negative on the last interval
    assert mask == (1 << len(A)) - 1 and sum(meas.values()) == 1
    return meas


def entropy(meas):
    return -sum(float(m) * log(float(m)) for m in meas.values() if m > 0)


def collision(meas):
    """exact sum of squared pattern measures; Renyi-2 entropy is -log of it"""
    return sum(m * m for m in meas.values())


if __name__ == "__main__":
    examples = [
        [1, 2, 4, 8, 16, 32, 64, 128],
        [1, 1000, 1001],
        [1, 11, 12, 13, 85, 98, 99, 197],
        [179, 247, 426, 673, 920, 1593, 2445],
        [294, 299, 593, 892, 1191, 1203, 1502],
        # lowest-entropy shattered sets found by search_entropy.py (n = 6, 7, 8)
        [126, 252, 630, 756, 1640, 1766],
        [18, 162, 342, 486, 780, 810, 1104],
        [169, 507, 736, 1979, 2127, 2208, 2465, 2546],
        [3 ** j for j in range(11)],
    ]
    for A in examples:
        m = pattern_measures(A)
        n = len(A)
        H = entropy(m)
        H2 = -log(float(collision(m)))
        print(A, "n =", n, "#patterns =", len(m), "H/(n ln 2) = %.4f" % (H / (n * log(2))),
              "H2/(n ln 2) = %.4f" % (H2 / (n * log(2))),
              "max pattern measure * 2^n = %.3f" % (float(max(m.values())) * 2 ** n),
              "log(1/Q)/(n ln 2) = %.4f" % (log(1 / float(Q(A))) / (n * log(2))), flush=True)
