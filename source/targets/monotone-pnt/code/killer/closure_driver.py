"""Driver for maxclosure.c (NUMERICAL).

max_closure(weights) returns the maximum-weight up-set of the odd subcube for integer weights
indexed by i <-> x = 2i+1.  Validated against brute force over all up-sets for d <= 5.
"""
import os
import subprocess
import tempfile
import itertools
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
EXE = os.path.join(HERE, 'maxclosure')


def max_closure(w):
    w = np.ascontiguousarray(w, dtype='<i8')
    V = w.shape[0]
    d = V.bit_length() - 1
    assert 1 << d == V
    with tempfile.TemporaryDirectory(dir='/tmp') as td:
        wf = os.path.join(td, 'w.bin')
        mf = os.path.join(td, 'm.bin')
        w.tofile(wf)
        out = subprocess.run([EXE, str(d), wf, mf], capture_output=True, text=True, check=True)
        flow, sumpos, val, size, phases, bad = map(int, out.stdout.split())
        mask = np.fromfile(mf, dtype=np.uint8).astype(bool)
    assert bad == 0, "closure is not an up-set"
    assert val == sumpos - flow, (val, sumpos, flow)
    return mask, val, phases


def brute_force_max_closure(w):
    """Enumerate all up-sets of {0,1}^d (d <= 5) by recursion on the top coordinate."""
    V = len(w)
    d = V.bit_length() - 1

    def upsets(dd):
        if dd == 0:
            return [(), (0,)]
        res = []
        half = 1 << (dd - 1)
        lower = upsets(dd - 1)
        sets = [frozenset(u) for u in lower]
        for a in sets:          # part with top bit 0 (must be contained in the top-bit-1 part)
            for b in sets:      # part with top bit 1
                if a <= b:
                    res.append(tuple(sorted(a)) + tuple(sorted(x + half for x in b)))
        return res

    best = None
    for U in upsets(d):
        s = sum(w[i] for i in U)
        if best is None or s > best:
            best = s
    return best


if __name__ == '__main__':
    rng = np.random.default_rng(7)
    for d in range(1, 6):
        for trial in range(30):
            w = rng.integers(-9, 10, size=1 << d)
            mask, val, ph = max_closure(w)
            bf = brute_force_max_closure(list(w))
            assert val == bf, (d, val, bf)
    print("maxclosure agrees with brute force on 150 random instances (d <= 5)")
