# Comparison v02 -> v05: ordered corrections, left-over symbols, labels, and the numbers in the changed lines.
import re, math, difflib, hashlib
from fractions import Fraction as Fr
v2=open('v02.tex').read(); v5=open('v05.tex').read()
print('sha256 v02', hashlib.sha256(v2.encode()).hexdigest()[:16], ' v05', hashlib.sha256(v5.encode()).hexdigest()[:16])
a=v2.split('\n'); b=v5.split('\n')
sec=lambda L: [(i+1,re.sub(r'\\texorpdfstring\{([^}]*)\}\{[^}]*\}',r'\1',x)[:60]) for i,x in enumerate(L) if x.startswith('\\section')]
print('sections v05:', sec(b))
# 1. blocks per section
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
blocks=[(t,i1+1,i2,j1+1,j2) for t,i1,i2,j1,j2 in sm.get_opcodes() if t!='equal']
s2=[i for i,_ in sec(a)]
def secno(i): return sum(1 for s in s2 if s<=i)
cnt={}
for t,i1,i2,j1,j2 in blocks: cnt[secno(i1)]=cnt.get(secno(i1),0)+1
print('changed blocks:',len(blocks),' by section number of v02 (0 = head and abstract):',cnt)
# 2. ordered texts: old gone, new present
chk=[
('R1','This is a positive answer to the last part','For random potentials as in \\eqref{eq:V} this is a positive answer'),
('R2','of a mode at the distance $|x|$','of a mode at a large distance $|x|$'),
('R3',"S'\\subset S$, which does not",'S^\\flat\\subset S$, which does not'),
('R4','as in (g), then $\\exp(-A^\\alpha','Then $n\\in S^{(m)}$, because'),
('R5ii','uses no normal form; it','without a Birkhoff normal form'),
('R6a','e^{-10}(2d(1+4D_0))^{-2}','0<32\\,d^2D_0|\\eps|<1'),
('R6b','D_1=1+4D_0','D_1=(8D_0)^{1/2}'),
('R6c','\\mu_*=5','\\mu_*=\\log(1/\\mathsf q)'),
('R7','eq:convex','If $c$ is the coefficient'),
('R8','\\varsigma_1,\\varsigma_2\\in\\{-1,0,1\\}','\\bj\\in\\Z^\\cX\\text{ with }|\\bj|\\le2'),
('R9a','(c) and (d) below','since the steps before change the frequencies at most'),
('R9b','(see below) the difference','and the same remark the difference'),
('R10','A_q=R_q^C','\\mathsf u_q=R_q^C\\vr_q^{1/2}'),
('R11','','a constant $c_0\\in\\R$ can be added'),
('R12','every other local nonlinearity','with any real analytic function $f$ that is not constant'),
]
for n,o,w in chk: print(f'{n:5s} old text left: {v5.count(o) if o else "-"}   new text: {v5.count(w)}')
# 3. symbols
i0=[i for i,l in enumerate(b) if l.startswith('\\section{Notation') or 'label{sec:' in l]
def where(pat): return [i+1 for i,l in enumerate(b) if re.search(pat,l)]
print("lines with S':", where(r"S'(?![a-zA-Z])"))
print('lines with S^\\flat:', where(r'S\^\\flat'))
print('eps_0 left:', where(r'\\eps_0'), ' A_q left:', where(r'(?<![a-zA-Z\\])A_q'))
labels=set(re.findall(r'\\label\{([^}]*)\}',v5)); refs=set(re.findall(r'\\(?:eq)?ref\{([^}]*)\}',v5))
print('references without label:', sorted(refs-labels)); 
c=set(x.strip() for m in re.findall(r'\\cite(?:\[[^\]]*\])?\{([^}]*)\}',v5) for x in m.split(','))
bi=set(re.findall(r'\\bibitem\[[^\]]*\]\{([^}]*)\}',v5))
print('citations without entry:', sorted(c-bi),' entries without citation:', sorted(bi-c))
# 4. numbers in changed lines
eta0=(1-math.cos(1/(2*(0.5)*2*(4/math.pi+20))))/2     # D=1/2, M=4: 2 arccos(1-2 eta)(M/pi+20)=1/(2D)
print('d=1, uniform on [-1,1], eps=1: eta_0 < %.3e, rate mu_0 = %.2e'%(eta0,-math.log(1-eta0/100)/8))
for p in (1,2,3):
    b1=(p+1)*(p+2); b2=b1+4; b3=100*p*p*b1; J=5*b3; A0=10**4*p*(2*J*b2+2)
    print(f'p={p}: J={J}, A^alpha >= {A0:.3e}, c <= {1/20/(3*A0**2):.1e} (Theorem I (ii))')
# (g) and Prop. 17(c): exponents of vr_{q-1}; X = A^alpha
def gcheck(X,rf,p,first):       # r_*=8 vr_q^{1/2}
    X=Fr(X)
    ok1 = first+0 > 120                                  # vr_{q-1}^{first} r_* << vr_{q-1}^120 vr_q^{1/2}
    ok2 = 2*p*(X/2-rf) > 120+X/2                         # (r_*/r_fin)^{2p}
    ok3 = 120+X > X                                      # r_* c_q = 8 vr_{q-1}^120 vr_q <= vr_q/4
    ok4 = Fr(4,10)*X*X > X                               # tail (toUq)
    return ok1 and ok2 and ok3 and ok4
print('Theorem 1, bound for h_n:', gcheck(10**7,26002,1,190))
for p in list(range(1,13))+[50,1000]:
    b1=(p+1)*(p+2); b2=b1+4; b3=100*p*p*b1; J=5*b3; X=10**4*p*(2*J*b2+2)
    assert gcheck(X,2*J*b2+2,p,Fr(b3,4)), p
print('Theorem 2, the same bound: true for p = 1..12, 50, 1000')
al=.5; A=10**14; side=1e42; R1=side/2
print('example alpha=1/2: log10 of exp(-R_1^alpha/2) = %.2e'%(-R1**al/2/math.log(10)))
