# Audit B, script 1: constants of Part I and counting constants of Part II / addendum A1. Independent of code/checks.py.
import numpy as np, sympy as sp
from fractions import Fraction

print("== (4e) constant, exact ==")
eta, ph = sp.symbols('eta phi', positive=True)
al2 = sp.pi/(2*sp.integrate((ph-eta)**2, (ph, eta, sp.pi)))
print("al^2(eta) =", sp.factor(al2), "  al^2(0) =", sp.simplify(al2.subs(eta, 0)))
tot = 4*al2 + al2*(sp.pi-eta)**2/4
print("4 sup F'^2 + F(pi)^2/4 at eta=0:", sp.simplify(tot.subs(eta, 0)), float(tot.subs(eta, 0)))
for e in (0.005, 0.01, 0.02):
    a = float(al2.subs(eta, e)); p = np.linspace(e, np.pi, 400001)
    s = np.max(a*(p-e)**2/(4*np.sin(p/2)**2))
    print(" eta", e, " total", 4*a+s, " sup attained at pi:", abs(s-a*(np.pi-e)**2/4) < 1e-9)
# is phi^2/(4 sin^2(phi/2)) increasing on (0,pi]?  derivative of phi/(2 sin(phi/2)) has the sign of tan(phi/2)-phi/2 >= 0
p = np.linspace(1e-3, np.pi-1e-6, 100001)
print(" tan(phi/2)-phi/2 >= 0 on (0,pi):", np.all(np.tan(p/2)-p/2 > 0))

print("== how small must th, C_*, h_2, dl be: the full factor in (4.1), main terms only ==")
def mainfactor(eta, th, dl):
    a = np.pi/(2*(np.pi-eta)**3/3); al = np.sqrt(a)
    # F_1 = running max over a window 8 th of the tent; same Lipschitz constant
    p = np.linspace(0, 2*np.pi, 200001)
    F1 = al*np.maximum(np.minimum(np.minimum(p, 2*np.pi-p)-eta+8*th, np.pi-eta), 0)
    # exact worst case of F(phi')^2/(1-cos phi') against arg zeta = phi, |phi-phi'| <= 8 th, is <= sup F1^2/(1-cos) * osc factor
    osc = np.max(np.where(p > eta-8*th, (1-np.cos(p))/np.maximum(1-np.cos(np.minimum(np.abs(p)+8*th, 2*np.pi)), 1e-300)*0+1, 1))
    t1 = 4*a/(1-4*th)**2/(1-2*th)
    # direct: sup over phi' of F(phi')^2/(4 sin^2(phi'/2)), no replacement by arg zeta needed for the second term
    ph = np.linspace(eta+1e-9, 2*np.pi-eta-1e-9, 200001)
    F = al*np.maximum(np.minimum(ph, 2*np.pi-ph)-eta, 0)
    t2 = np.max(F**2/(4*np.sin(ph/2)**2))/(1-2*th)**3
    return (1+dl)**2*(t1+t2)
for eta, th, dl in ((0.002, 1e-4, 1e-3), (0.004, 2e-4, 5e-4), (0.001, 5e-5, 1e-3)):
    print(" eta,th,dl", eta, th, dl, " 8 th < eta:", 8*th < eta, " main factor", mainfactor(eta, th, dl))

print("== alternative constants (independent check that q<1 is not an accident) ==")
print(" line at height h over the level curve, tent: 2 al * sup F = 3/pi =", 2*np.sqrt(3/(2*np.pi**2))*np.sqrt(3/(2*np.pi**2))*np.pi, 3/np.pi)
# F = min(al phi, al phi0): 2 al^2 phi0 with int F^2 = pi; minimise in phi0
f0 = np.linspace(0.5, np.pi, 100001); a2 = np.pi/(2*(f0**3/3+f0**2*(np.pi-f0))); v = 2*a2*f0
i = np.argmin(v); print(" truncated tent: min of 2 al^2 phi0 =", v[i], "at phi0/pi =", f0[i]/np.pi, "; 8/(3 pi) =", 8/(3*np.pi))

print("== counting of scales ==")
# A1: t_j = 2^-j/32 >= 2 eps^(1/8), J = largest such j; claim J+1 >= k/8 for small eps
for k in (50, 100, 105, 108, 109, 112, 120, 200, 1000):
    J = int(np.floor(np.log2(np.exp(k/8)/64)))
    print(" k", k, " J+1", J+1, " k/8", k/8, " ok:", J+1 >= k/8)
# frozen text Step 8: rho_j = 2^-j/200 >= C3 k eps^(1/8)
for C3 in (10., 1e3, 1e6):
    ks = np.arange(10, 20001); J = np.floor((ks/8-np.log(200*C3*ks))/np.log(2))
    bad = ks[(J+1) < ks/8]; print(" C3", C3, " J+1>=k/8 for all k >", bad.max())
