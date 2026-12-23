#!/usr/bin/env python3
"""
Growth of the weighted norms ||(e^{a|n|} u_n)||_{l^p} (p = 1, 2, infinity) between t = 0 and the last
time of a run of nls_ifrk4, from the line '# final |U_j| ...' of the output.

Usage: norm_growth.py file "n:amp,n:amp,..." K N [exp(aK) values]
The weights are e^{a|n|} with exp(aK) given (default 1.25 1.5 2 3).
"""
import sys, re, math

def norms(U, a):
    w = [math.exp(a * abs(n)) * v for n, v in U.items()]
    return sum(w), math.sqrt(sum(x * x for x in w)), max(w)

def main():
    fn, ini, K, N = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    vals = [float(x) for x in sys.argv[5:]] or [1.25, 1.5, 2.0, 3.0]
    U0 = {int(a): abs(float(b)) for a, b in (s.split(':') for s in ini.split(','))}
    line = [l for l in open(fn) if l.startswith('# final')][0]
    U1 = {int(a): float(b) for a, b in re.findall(r'(-?\d+):([0-9.eE+-]+)', line)}
    tl = [l for l in open(fn) if not l.startswith('#')][-1].split()[0]
    print(fn, '| final time', tl)
    for g in vals:
        a = math.log(g) / K
        n0, n1 = norms(U0, a), norms(U1, a)
        low = math.exp(a * N) * U1.get(N, 0.0)
        print('  e^{aK} = %-5g ' % g + ' '.join('%s: %.4g -> %.4g (x %.2f)' % (nm, x, y, y / x) for nm, x, y in zip(('l1', 'l2', 'sup'), n0, n1))
              + ' | w_N|u_N| / ||u_0||_1 = %.2f' % (low / n0[0]))

main()
