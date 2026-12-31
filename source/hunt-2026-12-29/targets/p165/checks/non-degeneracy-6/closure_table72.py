#!/usr/bin/env python3
"""Max-plus closure for Table 7.2 of NOTE-NON-DEGENERACY-ODD-POWERS.md (sixth audit).
Every norm is M^x; x is an exact rational number for a concrete hierarchy of the small constants.
The vertex bounds are the ones which I derived myself (Lemma 2.2, (2.6), (h1), (h2), 7.1 (A),(B)); the program
iterates  x = max(source, vertex + x)  and compares the fixed point with the entries of Table 7.2.
The factors M^{C c''} (lesssim_+) are NOT included; the entries of the table contain a reserve M^{c_5}, c_5 = C_6 c''.
This checks the bookkeeping, not the vertex bounds."""
from fractions import Fraction as F
p=5
c3=F(1,100*p); c1=c3/20; b=c1/20; c=b/40; c5=c/100
one=F(1); h=F(1,2)
cpp=c5/50
Mm=1-cpp; Mp=1+cpp; L6=2-2*c1
n=16
S=[b+(Mm-b)*i/F(n) for i in range(n+1)]            # exponents of k in s_k
FF=[Mp+(L6-Mp)*i/F(n) for i in range(n+1)]         # exponents of k in f_k
blocks=['U','V']+[('s',k) for k in S]+['L']+[('f',k) for k in FF]
# U = window U_i (start), V = N \ U_i
def fr(B):
    if B in('U','V'): return one
    if B=='L': return b
    return B[1]
def opA(src,dst):
    """op norm of G A : X -> X (for L: sup_t L^2, output contains n_1^{-3})"""
    ks,kd=fr(src),fr(dst)
    if src=='L' and dst=='L': return -3*b
    if src=='L': return F(0) if kd<=b else -kd/2     # L -> k : amplitude of a wave >= ck
    if dst=='L': return -3*b+(F(0) if ks<=b else -ks/2)
    if src in('U','V') and dst in('U','V'):
        return -F(1,4) if src==dst else -one          # small transitions stay in the block, large ones cost M^{-1}
    if ks==kd: return -ks/4
    return -(ks+kd)/2
def closure(source,vert):
    x=dict(source)
    for B in blocks: x.setdefault(B,None)
    while True:
        ch=False
        for d in blocks:
            for s in blocks:
                if x[s] is None: continue
                v=vert(s,d)
                if v is None: continue
                y=x[s]+v
                if x[d] is None or y>x[d]: x[d]=y; ch=True
        if not ch: return x
def report(name,x,table):
    bad=0; worst=None
    for B in blocks:
        t=table(B)
        if t is None: continue
        m=t-x[B]                                     # reserve (must be >= 0; > 0 or = 0 with c_5 in the table)
        if m<0: bad+=1; print('   VIOLATION',name,B,float(x[B]),float(t))
        if worst is None or m<worst[0]: worst=(m,B)
    print(f'{name:14s} violations {bad}; smallest reserve {float(worst[0]):.3e} at {worst[1]}   (c5={float(c5):.1e}, c={float(c):.1e}, b={float(b):.1e})')
# ---- xi, zeta (op)
xi=closure({'U':F(0)},opA)
def t_xi(B):
    if B=='U': return F(0)
    if B=='V': return -1+c5
    if B=='L': return -h+c5-2*b
    if B[0]=='s': return -h+c5-B[1]/2
    return -(B[1]+1)/2+c5
report('xi,zeta op',xi,t_xi)
# ---- omega (op): source G^*[B zeta]
def opB(src,dst):
    """op norm of B (coefficient with Z, |x-x_Q| <= R_M), my own list"""
    ks,kd=fr(src),fr(dst)
    big=max(ks,kd)
    if src in('U','V') and dst in('U','V'): return -h if src==dst else -one
    if src=='L' and dst=='L': return b/2-3*b+F(0)
    if src=='L': return b/2-kd/2                      # |F_L| <= n_1^{1/2}||F_L||, times ||Z_k|| + ||u_k Z|| <= k^{-1/2} (k = output frequency)
    if dst=='L':
        if src in('U','V'): return -3*b-h
        return -3*b-(ks/2 if src[0]=='s' else ks/2-(ks-1)/2)
    if src in('U','V') or dst in('U','V'):
        o=dst if src in('U','V') else src
        if o[0]=='s': return -one
        return -h-o[1]/2+((o[1]-1)/2 if src==o else 0) # f_k source: larger region (k/M)^{1/2}
    if src[0]=='s' and dst[0]=='s': return -ks/2 if ks>=kd else -kd/2 if kd>ks else -ks/2
    if src[0]=='f' : return -ks/2+(ks-1)/2
    return -big/2-ks/2 if ks<=1 else -big/2
srcw={}
for d in blocks:
    srcw[d]=max(xi[s]+opB(s,d) for s in blocks)
om=closure(srcw,opA)
def t_om(B):
    if B=='U': return -h
    if B=='V': return -1+c5
    if B=='L': return -h+c5-3*b
    if B[0]=='s': return -h+c5-b
    return -h+2*c5-B[1]/2
report('omega op',om,t_om)
# ---- e tilde
eta=-c/2; a=-h-c/2
et=closure({'U':eta},opA)
report('e tilde',et,lambda B:(max(eta+t_xi(B),-L6) if B not in('U',) else eta))
# ---- Delta Z : source B'_{e tilde} Z
def srcDZ(d):
    kd=fr(d); L=[]
    if d=='U': return max(eta-h, et['V']-h, a-one)
    if d=='V':
        # e_U Z u_b , e_U Z_b non resonant M^{-3/2}; two big waves M^{-1} a ; e_V Z ; e_s, e_L with Z_b or u_b Z
        L=[-one-h, -one+a, et['V']-h]
        L+=[et[('s',k)]+k/2-h for k in []]
        L+=[max(et[('s',k)] -h , et[('s',k)]-h) for k in S]     # e_s Z_b in L^4 L^4
        L+=[et['L']+b/2-h]
        return max(L)
    if d=='L':
        L=[et[('s',k)]-k/2 for k in S]+[et['L']+b/2, a-h]
        return max(L)-3*b
    if d[0]=='s':
        # e_{s_k'} Z -> s_k: (2.2) for Z_{<= k/8}, L^4 L^4 for Z_y, y >= k/8, amplitude k^{-1/2} for u_y: always max(k,k')^{-1/2}
        L=[et[('s',k)]-max(k,kd)/2 for k in S]
        L+=[et['L']+b/2-kd/2, a-h]
        return max(L)
    return a-kd/2
dz=closure({d:srcDZ(d) for d in blocks},opA)
def t_dz(B):
    if B=='U': return a
    if B=='V': return a-h+c5-b/2
    if B=='L': return a+c5-F(7,2)*b
    if B[0]=='s': return max(a+c5-(B[1]+b)/2,a-h)
    return max(a+c5-B[1]/2,-L6+(B[1]-1)/2)
report('Delta Z',dz,t_dz)

# =====================  Hilbert-Schmidt entries  ==========================
# blocks: U ; V1 = part of N \ U_i that can be reached without a big wave (-U_i, ...) ; V2 = N_i' ; s_k ; L ; f_k
B2=['U','V1','V2']+[('s',k) for k in S]+['L']+[('f',k) for k in FF]
def w(B): return 'V' if B in('V1','V2') else B
def opA2(s,d):
    if s in('V1','V2') and d in('V1','V2') and s!=d: return -one       # only large transitions connect them
    return opA(w(s),w(d))
def hsA(s,d):
    """HS norm of the vertex A (G included; output L: sup_t, factor n_1^{-3}); (h1),(h2)"""
    ks,kd=fr(w(s)),fr(w(d))
    if s=='L':                       # (h2): n_1^{1/2} |coefficient|_{L^2(R_M)}; coefficient = u_b, b>=c kd, ||u_b||<= (M/b)^{1/2}
        v=b/2+ (h if kd<=b else (1-kd)/2 if kd<=1 else (1-kd)/2)
        return v-(3*b if d=='L' else 0)
    if d=='L':                       # output <= 2 n_1: n_1^{1/2} ||u_b||
        return b/2+(1-ks)/2-3*b
    if s in('U','V1','V2') and d in('U','V1','V2'):
        if s==d=='U': return F(0)
        if d=='V2' or s=='V2': return -h
        return F(0)
    if s[0]=='f' or d[0]=='f':
        k=max(ks,kd); return -k/2+max(F(0),(1-k)/2)
    if s[0]=='s' and d[0]=='s':      # (h2) with n=min(ks,kd), coefficient <= M^{1/2} in L^2(R_M)
        k=min(ks,kd); return k/2+(1-max(ks,kd))/2
    return -h                         # N <-> s_k : (h1) M^{-1/2} * ||big wave|| (<=1)
def hs_closure(src,x,yU):
    """least fixed point of  y_d = max( src_d , max_s min( op(x_s)+HS(A_sd), HS(y_s)+op(A_sd) ) ):
    each transition is estimated by the better one of the two products; y_U = yU is a dimension count"""
    y={B:src.get(B) for B in B2}; y['U']=yU
    while True:
        ch=False
        for d in B2:
            if d=='U': continue
            for s in B2:
                v=x[w(s)]+hsA(s,d)
                if y[s] is None: continue
                v=min(v,y[s]+opA2(s,d))
                if y[d] is None or v>y[d]: y[d]=v; ch=True
        if not ch: return y
def report2(name,y,table):
    bad=0; worst=None
    for B in B2:
        t=table(B)
        if t is None: continue
        m=t-y[B]
        if m<0: bad+=1; print('   VIOLATION',name,B,float(y[B]),float(t))
        if worst is None or m<worst[0]: worst=(m,B)
    print(f'{name:14s} violations {bad}; smallest reserve {float(worst[0]):.3e} at {worst[1]}')
yxi=hs_closure({},xi,1-c/2)          # dim E ~ MW
def t_yxi(B):
    if B=='V1': return c5
    if B=='V2': return -h+c5
    if B not in('U','L') and B[0]=='f': return -B[1]/2+c5
    return None
report2('xi,zeta HS',yxi,t_yxi)
def hsB(s,d):
    ks,kd=fr(w(s)),fr(w(d))
    if s=='L':
        v=b/2+(F(0) if kd<=b else -kd/2); return v-(3*b if d=='L' else 0)
    if d=='L': return b/2-3*b+(-ks/2 if ks>b else F(0))+ (max(F(0),(ks-1)/2))
    if s in('U','V1','V2') and d in('U','V1','V2'):
        if s==d=='U': return None
        return -one if (d=='V2' or s=='V2') else -h
    if s[0]=='f' or d[0]=='f':
        k=max(ks,kd); return -k/2-k/2+(k-1)/2*(1 if s[0]=='f' else 0)
    if s[0]=='s' and d[0]=='s': return min(ks,kd)/2+(F(0) if ks==kd else -max(ks,kd)/2 if False else F(0))
    return -one
srcB={}
for d in B2:
    if d=='U': continue
    L=[]
    for s in B2:
        o=[]
        v=hsB(s,d)
        if v is not None: o.append(xi[w(s)]+v)
        if yxi[s] is not None:
            vv=opB(w(s),w(d)) if not(s in('V1','V2') and d in('V1','V2') and s!=d) else -one
            o.append(yxi[s]+vv)
        L.append((min(o),s))
    srcB[d]=max(q[0] for q in L)
    if '-v' in __import__('sys').argv: print('source',d,float(srcB[d]),'from',max(L,key=lambda q:q[0])[1])
yom=hs_closure(srcB,om,h-c/2)         # op M^{-1/2} times (MW)^{1/2}
def t_yom(B):
    if B=='V1': return -h+c5
    if B=='V2': return -1+3*c5
    if B=='L': return -h+2*c5-F(5,2)*b
    if B=='U': return None
    if B[0]=='s': return -h+2*c5
    return -(1+B[1])/2+c5
report2('omega HS',yom,t_yom)
