# exact check (rational arithmetic) of all transitions in Lemma 2.3 / (2.7),(2.8), as powers of M.
from fractions import Fraction as Fr
import itertools
def run(c2,C6,b,c1,c, C7=Fr(5)):
    # c2=c'', c5=C6*c''
    c5=C6*c2; B=1/c2
    top=2-2*c1
    def w(x):
        if x<=1: return min(B*(1-x), Fr(1,2)-c5+x/2)
        return min(B*(x-1),(Fr(1,2)-c5)*(x+1))
    # breakpoints
    # k<=M: B(1-x)=1/2-c5+x/2 -> x=(B-1/2+c5)/(B+1/2);  k>=M: B(x-1)=(1/2-c5)(x+1) -> x=(B+1/2-c5)/(B-1/2+c5)
    bp=[b,(B-Fr(1,2)+c5)/(B+Fr(1,2)),Fr(1),(B+Fr(1,2)-c5)/(B-Fr(1,2)+c5),top,1-c2,1+c2]
    grid=sorted(set(bp+[b+(top-b)*Fr(i,200) for i in range(201)]+[Fr(1)+c2*Fr(i,20) for i in range(-60,61)]))
    grid=[x for x in grid if b<=x<=top]
    res={}
    # off-diagonal transitions x->y, cost -(x+y)/2  ; claimed <= -c5
    worst={'W+':(-99,),'W-':(-99,)}
    for x in grid:
        for y in grid:
            if x==y: continue
            e=w(y)-w(x)-(x+y)/2
            if e>worst['W+'][0]: worst['W+']=(e,x,y)
            e=w(x)-w(y)-(x+y)/2
            if e>worst['W-'][0]: worst['W-']=(e,x,y)
    res['offdiag W+ max exponent + c5']=float(worst['W+'][0]+c5),tuple(map(float,worst['W+'][1:]))
    res['offdiag W- max exponent + c5']=float(worst['W-'][0]+c5),tuple(map(float,worst['W-'][1:]))
    # low modes: weight of F_L in W+: (1/2-c5)+2b ; W-: -(1/2-c5)+b
    wl=Fr(1,2)-c5+2*b; wm=-(Fr(1,2)-c5)+b
    a=[('L->k, W+',max(w(x)-x/2-wl for x in grid)),
       ('L->k~n1 (cost 1), W+',w(b)-wl),
       ('k->L, W+',max(wl-3*b-x/2-w(x) for x in grid)),
       ('k~n1->L (cost n1^-3), W+',wl-3*b-w(b)),
       ('L->k, W-',max(-w(x)-x/2-wm for x in grid)),
       ('L->k~n1 (cost 1), W-',-w(b)-wm),
       ('k->L, W-',max(wm-3*b-x/2+w(x) for x in grid)),
       ('k~n1->L (cost n1^-3), W-',wm-3*b+w(b)),
       ('L->L',-3*b)]
    for n,v in a: res[n+' (in units of b)']=float(v/b)
    res['needed: all <= -c5/2; c5/2 in units of b']=float(c5/2/b)
    # w(M)=1, w at M_-, M_+
    res['w(M),w(M_-) vs formula, w(M_+) vs formula']=(w(Fr(1))==0, w(1-c2)==Fr(1,2)-c5+(1-c2)/2, w(1+c2)==(Fr(1,2)-c5)*(2+c2))
    res['min w']=float(min(w(x) for x in grid))
    return res
for (c2,C6,b,c1,c) in [(Fr(1,10**6),Fr(100),Fr(1,100),Fr(1,1000)*20,Fr(1,1000)),(Fr(1,10**4),Fr(10),Fr(1,50),Fr(1,10),Fr(1,200))]:
    print('c2',c2,'C6',C6,'b',b,'c1',c1)
    for k,v in run(c2,C6,b,c1,c).items(): print('   ',k,':',v)
