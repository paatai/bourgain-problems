#!/usr/bin/env python3
"""Summary of runs/*.out (output of nls_ifrk4.c): for every run the source mode and the target mode at the final time,
the maximum of the target over the run, and the largest relative drift of mass and energy."""
import re
R=[("A_K1_rho05",12,13),("A2_K1_rho05_halfdt",12,13),("D_lamminus",12,13),("C_K2_rho05",12,13),("P_phases",12,13),
   ("E_control_unequal",12,13),("E0_control_cubic",12,13),("H4_rho05_eta4",12,13),("H8_rho05_eta8",12,13),("H8_rho03_eta8",12,13),
   ("G_odd",65,69),("X_xi3",6,7),("X_xi3_lamminus",6,7),("X_xi3_lam0",6,7),("X_xi3_cubic",6,7),("T_fourmode_lam0",3,4),("T_fourmode_lam1",3,4),
   ("Chain_36_42_49",36,49),("Chain_72_84_91",72,91)]
for name,src,tgt in R:
    try: L=open("runs/%s.out"%name).read().split("\n")
    except OSError: print(name,"missing"); continue
    head=[x for x in L if x.startswith("# t ")][0]; cols=[int(x) for x in re.findall(r"\|U_(-?\d+)\|",head)]
    rows=[[float(y) for y in x.split()] for x in L if x and not x.startswith("#")]
    i,j=1+cols.index(src),1+cols.index(tgt); s0=rows[0][i]
    m=max(rows,key=lambda r:r[j]); f=rows[-1]
    print("%-20s t_end=%8.0f  |u_%d|: %.4e -> %.4e   |u_%d| at the end %.4e (%.1f %% of the start value of the source), max %.4e (%.1f %%) at t=%.0f   drift mass %.1e energy %.1e"
          %(name,f[0],src,s0,f[i],tgt,f[j],100*f[j]/s0,m[j],100*m[j]/s0,m[0],max(abs(r[-2]) for r in rows),max(abs(r[-1]) for r in rows)))
    if name.startswith("Chain"): print("      all listed modes at the end:"," ".join("%d:%.4e"%(c,f[1+k]) for k,c in enumerate(cols)))
