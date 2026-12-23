#!/usr/bin/env python3
"""More levels for packing.py: the small disc in case (B) (its constant still grows between L=5 and L=8), and case (F) for L=6, 7."""
import numpy as np, time
from packing import best_B, best_F, families, per

for L in (8, 9, 10):
    for name, U in families(L, np.random.default_rng(1)):
        if name in ("disc", "small disc"):
            t = time.time(); print(f"(B) L={L} {name:24s} Per={per(U):7.3f} best constant={best_B(U):.4f} time={time.time()-t:.1f}s", flush=True)
for L in (6, 7):
    for name, U in families(L, np.random.default_rng(1)):
        t = time.time(); print(f"(F) L={L} {name:24s} Per={per(U):7.3f} best constant={best_F(U):.4f} time={time.time()-t:.1f}s", flush=True)
