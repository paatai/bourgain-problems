# Case (ii) of Theorem 3: l_m = eta R_m, R_m = A0 R_{m-1}. Proportion of shell modes, counted by the centres x_n
# (number of centres in a large region = volume up to boundary terms). Shell modes: centres with R_{m-1}-l_{m-1} <= |x| <= R_{m-1}+l_m.
# (1) among all modes with |x| <= R_m (more exactly S_m: without the outer layer), (2) among the modes with |x| <= R_{m-1}+l_m.
def vol(r,d): return (2*r)**d
def shell(m,d,eta,A):   # centres in the layers around R_1..R_{m-1}
    s=0
    for q in range(2,m+1):
        R1=A**(q-1); s+=vol(R1+eta*A*R1,d)-vol(R1-eta*R1,d)
    return s
for p,A in ((1,600020000.),(2,15360040000.)):
    for d in (1,2,3):
        for eta in (1/20,1e-3,1e-6):
            m=4; R=A**(m-1)*A
            a=shell(m,d,eta,A)/vol(R*(1-eta),d); r=A**(m-1)*(1+eta*A)
            b=shell(m,d,eta,A)/vol(r,d)
            print(f"p={p} d={d} eta={eta:g}: in S_m {a:.3e};  in |x|<=R_(m-1)+l_m {b:.6f}")
