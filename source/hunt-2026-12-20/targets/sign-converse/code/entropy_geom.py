"""Exact pattern entropies (cell lengths as Fractions) of geometric sets {q^j : j < n}; exploratory."""
from math import log
from entropy1d import pattern_measures, entropy

if __name__ == "__main__":
    for q in (3, 5, 7):
        for n in range(2, 12):
            A = [q ** j for j in range(n)]
            if sum(A) > 200000:
                break
            m = pattern_measures(A)
            H = entropy(m)
            print("q =", q, "n =", n, "#patterns =", len(m), "shattered" if len(m) == 2 ** n else "",
                  "H/(n log 2) = %.4f" % (H / (n * log(2))), flush=True)
