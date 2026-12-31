#!/usr/bin/env python3
"""Independent power count for NOTE-NON-DEGENERACY-ODD-POWERS.md.
An exponent of M is a vector (rational, c3, c1, b, c, c5, c''), ordered lexicographically, because
c'' << c5 << c << b << c1 << c3 << 1.   'lesssim_+' losses are C*c''  (symbol cpp, with an arbitrary big constant)."""
from fractions import Fraction as Fr
NAMES=['1','c3','c1','b','c','c5',"c''"]
class E:
    def __init__(s,v): s.v=tuple(Fr(x) for x in v)
    def __add__(s,o): o=mk(o); return E([a+b for a,b in zip(s.v,o.v)])
    __radd__=__add__
    def __neg__(s): return E([-a for a in s.v])
    def __sub__(s,o): return s+(-mk(o))
    def __rsub__(s,o): return mk(o)-s
    def __mul__(s,k): return E([a*Fr(k) for a in s.v])
    __rmul__=__mul__
    def __truediv__(s,k): return E([a/Fr(k) for a in s.v])
    def __lt__(s,o): return s.v<mk(o).v
    def __le__(s,o): return s.v<=mk(o).v
    def __gt__(s,o): return s.v>mk(o).v
    def __eq__(s,o): return s.v==mk(o).v
    def __hash__(s): return hash(s.v)
    def __repr__(s):
        t=[]
        for a,n in zip(s.v,NAMES):
            if a!=0: t.append((str(a) if n=='1' else (('' if a==1 else '-' if a==-1 else str(a)+'*')+n)))
        return ' + '.join(t).replace('+ -','- ') if t else '0'
def mk(x): return x if isinstance(x,E) else E([x,0,0,0,0,0,0])
one=mk(1); c3=E([0,1,0,0,0,0,0]); c1=E([0,0,1,0,0,0,0]); b=E([0,0,0,1,0,0,0]); c=E([0,0,0,0,1,0,0]); c5=E([0,0,0,0,0,1,0]); cpp=E([0,0,0,0,0,0,1])
h=Fr(1,2)
W=one-c; a=W/2-1; eta=-c/2; n1=b; delta=-h+c3; Lam=2-c1; L6=2-2*c1; H=-h+2*a; MW=one+W; js=3*c1; mprime=-1+c1; m0=-1+c/2
def rel(name,val,need,kind=''):
    d=val-need
    print(f"  {'OK ' if d<mk(0) else ('== ' if d==mk(0) else 'BAD')} {name:<78} exp {str(val):<38} minus needed: {d}")
    return d
if __name__=='__main__':
    print('H  =',H,'  a =',a,'  eta =',eta,'  Lambda6 =',L6,'  Lambda =',Lam)
    s=H-MW/2; r=MW; vs=delta-1+s; eps0=-3+4*c1
    print('s  =',s,'  r =',r,'  varsigma =',vs,'  varsigma*sqrt r =',vs+r/2,'  eps0 =',eps0)
    print('eps0/(varsigma sqrt r) =',eps0-vs-r/2,'   <- must be negative; margin is c3-4c1-c (minus C c\'\')')
    print('cells: log N = M^',Lam+8*n1,'   gain exponent r = M^',r,'  difference',Lam+8*n1-r)
    print('e in the ball: ||e|| <= M^',delta+a+h-a*0-(h+0)+0*c if False else delta-1+MW/2,' r_B = M^',-h+2*c3)
