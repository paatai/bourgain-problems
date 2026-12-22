"""Boundary data of g_fixed.py (used by j_degree0.py)."""
import numpy as np
def wrap(t): return (t+np.pi) % (2*np.pi)-np.pi
def ll(t): return np.log(1+np.log(np.pi*np.e/np.maximum(np.abs(wrap(t)), 1e-9)))
def step(t, w):
    x = np.clip(wrap(t)/w+0.5, 0, 1); return 2*np.pi*x*x*(3-2*x)
data = {
 'deg 1: exp(i th)': (1, lambda t: np.exp(1j*t)),
 'deg 2: exp(2i th)': (2, lambda t: np.exp(2j*t)),
 'deg 4: exp(4i th)': (4, lambda t: np.exp(4j*t)),
 'deg 1: step of width 0.5': (1, lambda t: np.exp(1j*step(t, 0.5))),
 'deg 0: steps +-2pi, width 0.5, distance 2': (0, lambda t: np.exp(1j*(step(t, 0.5)-step(t-2.0, 0.5)))),
 'deg 0: exp(4i cos th)': (0, lambda t: np.exp(4j*np.cos(t))),
 'deg 0: exp(6i loglog(1/th))': (0, lambda t: np.exp(6j*ll(t+1e-3))),
 'deg 1: exp(i th + 6i loglog(1/th))': (1, lambda t: np.exp(1j*t+6j*ll(t+1e-3))),
}
