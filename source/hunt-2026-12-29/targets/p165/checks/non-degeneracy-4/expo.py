# Own table of powers of M for Sections 6.2-6.5 (worst cases over all frequency parameters). Arithmetic only.
import numpy as np, itertools
c1=1e-2; c5=1e-5; b=1e-4; cpp=0.0           # c'' = 0 : only the powers count; c_5 is kept
l=2-2*c1                                     # Lambda_6 = M^l
J=np.linspace(-l,l,4001)                     # log_M j_0
pos=lambda x: np.maximum(x,0)
Wd=1+c5                                      # M_+ = M^{1+c5} (stand in for c'')
Md=1-c5
target=-3+4*c1
def show(name,val,extra=''):
    print('  %-66s %+.4f   = -3 %+.2f c1   %s'%(name,val,(val+3)/c1,extra))
print('Lambda_6^{-3/2}: exponent',-1.5*l,' target of Prop 6.1:',target)
print('LEMMA 6.2(b), needed: -3l/2 =',-1.5*l)
L62={}
L62['H not big, >=3 big waves']=-1.5*l
L62['H not big, two of the same type']=-l-l
v=pos(J)-2*l; g=np.where(J>=0,-(J+l)/4,0); L62['H not big, pair h conj(w_l) (edge)']=np.max(v+g)
v=-1.5*l+J/2; L62["H not big, pair |h|^2-4s'"]=np.max(v+g)
L62['H big, three big waves']=-1.5*l
L62['H big, two big waves, phase Lam^2']=-l-l
L62['H big, one, other type']=-l/2-l
L62['H big, one, same type, j0<=1/Lam']=-l-l/2
edge=pos(J)/2-l
L62['H big, one, same type, 1st alternative (Remark 2.1a(i))']=np.max(edge+np.minimum(J/2,-J/2)-(J+l)/2)
L62['H big, one, same type, 2nd alternative']=np.max(edge+np.minimum(J,0)/2-(J+l)/2)
for k,v in L62.items(): print('  %-60s %+.4f  (%.3f l)  %s'%(k,v,v/l,'ok' if v<=-1.5*l+1e-3 else 'TOO LARGE'))
weak=np.max(np.where(J<=0,edge+np.minimum(J/2,-(J+l)/2),edge+np.minimum(-J/2,0)-(J+l)/2))
print('  without Remark 2.1a(i): edge part would be %.4f = %.3f l'%(weak,weak/l))
S=-1.5*l
print('T_1:')
show('mu=M: any (1),(2),(3)',S)
show('mu=M, lambda<=M_-',S+c5)
mu=np.linspace(Wd,l,400)
show('mu>=M_+, lambda<<mu', np.max(mu/2+S+(mu+1)*(-.5+c5)-mu/2+(mu-1)/2))
show('mu>=M_+, lambda~mu', np.max(mu/2+S+(mu+1)*(-.5+c5)-mu/2+(mu-1)/2))
print('T_2:')
R67=np.max((mu-1)/2+(mu+1)*(-.5+c5))         # (6.7)
show('(6.7) itself (mu>=M_+)',R67)
show('(A) u u u, mu=M or larger',-1.5*l)
show('(A) u u Z',-l-l/2)
show('(A) u u zeta / u Z zeta',-l+R67)
show('(B) different type',-l/2+R67-l)
show('(B) same type (edge)',np.max(pos(J)/2-l-pos(J)/2)+R67)
show('(C) different type',-l-l/2+R67)
# (C) same type: (Lam/M)^{1/2}(1+j0)^{1/2}/Lam * (Lam M)^{-1/2+c5} * (1+j0)^{-1/2}
show('(C) same type (edge)',np.max((l-1)/2+pos(J)/2-l+(l+1)*(-.5+c5)-pos(J)/2))
show('(D) same type',-2*l)
pair1=pos(J)-2*l; pair2=-1.5*l+np.minimum(J,l)/2
show('(D) mu>=M_+: pairs',max(np.max(np.minimum(pair1,-l)),np.max(pair2))+R67)
lo=J<=Md
show('(D) mu=M, j0<=M_-/10',max(np.max(pair1[lo]),np.max(pair2[lo]))-.5+c5)
hi=J>=Md
show('(D) mu=M, j0>=M_-/10',max(np.max((pair1-(J+l)/2)[hi]),np.max((pair2-(J+l)/2)[hi])))
show('(E) not conjugated',-2*l)
# edge pairs of u' and Z' : (1+j0) Lam^-2 in L2 , as (D)
show('(E) edge pairs, mu>=M_+ ',np.max(np.minimum(pair1,-l))+R67)
show('(E) edge pairs, mu=M, j0<=M_-/10',np.max(pair1[lo])-.5+c5)
show('(E) edge pairs, mu=M, j0>=M_-/10',np.max((pair1-(J+l)/2)[hi]))
show('(E) h,Z_h mu>=M_+',-l+R67)
show('(E) h,Z_h mu=M, <=j_* (Lemma 3.4)',-l-.5+c1-.5+c5)
mid=(J>=3*c1)&(J<=Md)
show('(E) h,Z_h mu=M, j_*..M_-/10, 1st alt.',np.max(-l-.5+c5-(J+l)[mid]/2))
show('(E) h,Z_h mu=M, j_*..M_-/10, 2nd alt. (without M^{-1/2+c5})',np.max(-l-(J+l)[mid]/2))
show('(E) h,Z_h mu=M, j0>=M_-/10',np.max(-l-(J+l)[hi]/2))
show('(E) h,Z_h <=j_* WITHOUT Lemma 3.4 (trivial bound)',-l-.5+c5,'<- too large: cancellation needed')
show("(D) pair |h|^2 WITHOUT mean subtraction, mu=M, j0~0",-l-.5+c5,"<- too large: s' needed")
