"""List of all exponentials of a distance, a length ell or a weight in Sections 11-13 (question 1):
every e^{...} (balanced braces) and exp(...) (balanced parentheses) whose argument contains ell, R_, |x, h(, d^, diam, sp, dist.
"""
import sys
T = ("ell", "|x", "h(", "d^", "diam", "sp(", "dist", "R_")
def grab(l, key, o, c):
    out, i = [], 0
    while True:
        i = l.find(key, i)
        if i < 0: return out
        j, d = i+len(key), 1
        while j < len(l) and d:
            d += (l[j] == o)-(l[j] == c); j += 1
        a = l[i:j]
        if any(t in a for t in T): out.append(a)
        i += len(key)
for f in sys.argv[1:]:
    print("===", f)
    for n, l in enumerate(open(f), 1):
        s = list(dict.fromkeys(grab(l, "e^{", "{", "}")+grab(l, "exp(", "(", ")")))
        s = [x for x in s if "^beta" not in x or "ell" in x]
        if s: print("%4d  %s" % (n, "   ".join(s)))
