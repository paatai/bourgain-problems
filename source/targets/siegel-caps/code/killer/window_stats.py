#!/usr/bin/env python3
"""Summarize ncount outputs: per file, mean/min/max of N5/lam^1.5 and rank4/lam^1.5, overall and by lam mod 8.
Usage: python3 window_stats.py file1 [file2 ...]"""
import sys, os, statistics as st

BOX = {}
if os.path.exists('box_counts.txt'):
    for line in open('box_counts.txt'):
        d = dict(t.split('=') for t in line.split())
        BOX[int(d['s'])] = int(d['box'])

def parse(fn):
    rows = []
    for line in open(fn):
        if not line.startswith('n=5'):
            continue
        d = {}
        for tok in line.split():
            k, _, v = tok.partition('=')
            d[k] = v
        lam = int(d['lam'])
        s = int(d['smax']); s -= s % 2
        rows.append(dict(lam=lam, N=float(d['N5/lam^1.5']), R4=float(d['rank4/lam^1.5']),
                         T3=float(d['T3/r5']) * float(d['r5']) / lam ** 1.5, smax=int(d['smax']),
                         AB=int(d['rank4']) / BOX[s] if s in BOX else float('nan')))
    return rows

def summ(xs):
    return f"mean={st.mean(xs):7.1f} min={min(xs):7.1f} max={max(xs):7.1f}"

for fn in sys.argv[1:]:
    rows = parse(fn)
    if not rows:
        continue
    lo, hi = min(r['lam'] for r in rows), max(r['lam'] for r in rows)
    print(f"== {fn}: {len(rows)} values, lam in [{lo},{hi}], smax {sorted(set(r['smax'] for r in rows))}")
    print(f"   N5/lam^1.5    {summ([r['N'] for r in rows])}")
    print(f"   rank4/lam^1.5 {summ([r['R4'] for r in rows])}")
    print(f"   T3/lam^1.5    {summ([r['T3'] for r in rows])}")
    print(f"   rank4/box     {summ([r['AB'] for r in rows])}   (mean of A(I_5,L') over the integer cap box)")
    for c in range(8):
        sub = [r for r in rows if r['lam'] % 8 == c]
        if sub:
            print(f"   lam={c} mod 8 (n={len(sub):3d}): N5 mean {st.mean(r['N'] for r in sub):7.1f}   rank4 mean {st.mean(r['R4'] for r in sub):6.2f}"
                  f"   rank4/box mean {st.mean(r['AB'] for r in sub):7.1f}")
