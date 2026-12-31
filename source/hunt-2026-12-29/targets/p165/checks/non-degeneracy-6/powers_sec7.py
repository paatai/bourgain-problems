#!/usr/bin/env python3
from powers import *
neg=H-c/20         # negligible threshold
print('=== Section 7/8/9: H =',H,', negligible if <=',neg,'===')
ks=[n1,mk(Fr(1,4)),mk(h),mk(Fr(3,4)),one-cpp]
kf=[one+cpp,mk(Fr(5,4)),mk(Fr(3,2)),L6]
# ---- vertices -----
opA_sm=mk(-Fr(1,4)); opA_smW=-(1+W)/2; opA_lg=mk(-1); HSA_lg=mk(0); HSA_big=mk(-h)
opA_Ns=lambda k:-(1+k)/2
opB_sm=mk(-h); opB_lg=mk(-1); HSB_lg=mk(-h); HSB_big=mk(-1)
# ---- table (my own recomputation as max over the last vertex) ----
xi_op={'U':mk(0)}
xi_op['N']=max(opA_lg, -(1+n1)/2-(1+n1)/2+0*c5, -3*n1-1)+c5
xi_op['s']=lambda k:-h+c5-k/2
xi_op['L']=-h+c5-2*n1
xi_op['f']=lambda k:-(k+1)/2+c5
xi_HS={}
xi_HS['N']=mk(0)
xi_HS["N'"]=max(HSA_big, xi_op['s'](n1)+HSA_big, xi_op['L']+n1/2)  # one visit of L by (h2): |xi_L| n^{1/2} ||u_b||
xi_HS["N'"]=max(xi_HS["N'"], -h+c5)
xi_HS['f']=lambda k:-k/2+c5
print(' xi: op N\\U',xi_op['N'],'; HS N\'',xi_HS["N'"])
om_op={'U':mk(-h),'N':max(opB_lg, opA_lg-h)+c5,'s':lambda k:-h+c5-n1,'L':-h+c5-3*n1,'f':lambda k:-h+2*c5-k/2}
om_HS={'N':-h+c5,
 "N'":max(HSB_big, HSA_big-h, xi_HS["N'"]+opB_sm, xi_op['s'](n1)+opB_lg, xi_op['L']+n1/2-h, xi_HS['N']+opB_lg, -(1+n1)/2-h+2*c5, -1+3*c5),
 's':-h+2*c5,'L':-h+2*c5-Fr(5,2)*n1,'f':lambda k:-(k+1)/2+c5}
print(' omega: HS N\'',om_HS["N'"])
e_op={'U':eta,'N':eta-1+c5,'s':lambda k:eta-h+c5-k/2,'L':eta-h+c5-2*n1,'f':lambda k:max(eta-(k+1)/2+c5,-L6)}
dZ={'U':a,'N':a-h+c5-n1/2,'s':lambda k:max(a+c5-(k+n1)/2,a-h),'L':a+c5-Fr(7,2)*n1,'f':lambda k:max(a+c5-k/2,-L6+(k-1)/2)}
sup_eL=e_op['L']+n1/2          # sup of the slaved part (Bernstein)
opBe_sm=max(-h+e_op['s'](n1), sup_eL, mk(-1), mk(-Fr(3,2)), e_op['N'])
print(' op(B\'_e small) =',opBe_sm,'  (text (7.4): ',eta-h+c5-Fr(3,2)*n1,')')
res=[]
def T(tag,val,note=''):
    d=val-neg; res.append((d,tag,val)); rel(tag+('  ['+note+']' if note else ''),val,neg)
print(' --- term II (III is symmetric)')
T('1 U3->U7 e~_{N\\U6}', om_op['U']-h+e_op['N'])
T('1 U3->U7 e~_s u_b', om_op['U']-h+(e_op['s'](n1)-h),'||e~_s u_b||_2 <= M^{-1/2}||e~_s||; text has sup version')
T('1 U3->U7 e~_L u_b', om_op['U']-h+sup_eL)
T('1 U3->U7 e~_{U6}, 2 big waves', om_op['U']-h+eta-1)
T('1 U3->U7 e~_{U6}, 1 big wave full dyadic window (MUST be cut to window): ', om_op['U']-h+eta-h,'must be BAD without windows')
T('1 same with M^{-1/4} from a sharp part', om_op['U']-h+eta-h-Fr(1,4))
T('1 main term size', om_op['U']-h+eta+a,'must be > threshold')
T('1 extra wave u_y, y>=n1', om_op['U']-h+eta+a-n1/2)
T('1 pure non-resonant (h3)', h-2+0+0+h+2*a)
T('1 error omega - i alpha S psi (rel M^{-c/16})', om_op['U']-h+eta+a-c/16)
T('1 error u_x-v_2', a-h+h+a-Fr(1,4)-h)
T('2 U3->N\\U7 large, e~_{U6} alone (h3)', h-2+(-h+c5)+h-h)
T('2 U3->N\\U7 large, other', om_op['N']-h+(-h+c5))
T("2 U3->N7' small: HS(om)*(7.4)", om_HS["N'"]+opBe_sm)
T('3 U3->s', om_op['s'](n1)-h+eta-h+c5)
T('4 U3->L', om_HS['L']-1+c5)
T('5 N\\U3->U7 large', xi_op['N']-h+om_op['U'])
T("5 N3'->U7 small", xi_HS["N'"]+opBe_sm+om_op['U'])
T('5 N\\U3->N\\U7,s,L : HS(om) sup|e~| op xi', om_HS['s']+(-h+c5)+xi_op['N'])
T('6 s->U7', xi_op['s'](n1)-h+eta+om_op['U'])
T('6 s->s', om_HS['s']+e_op['s'](n1)+xi_op['s'](n1))
T('7 L->U7', xi_op['L']+n1/2+max(-h+c5+eta,-1+c5)+om_op['U'])
T('7 L->N\\U7', xi_op['L']+n1/2+eta+om_op['N'])
T('7 L->s,L', om_HS['s']+xi_op['L']+n1/2+(-h+c5))
for k in kf: T(f'8 f_k, k=M^{k}', -h+2*c5-Fr(3,2)*k)
T('8 both f_k', -(one+one)+2*c5)
print(' --- term I')
opC_sm=max(-h+e_op['s'](n1)-h, sup_eL-h, -h+dZ['s'](n1), -h+dZ['N'], a-h, a-h+c5, mk(-Fr(3,2)))
print(' op(C small) =',opC_sm,' (text (7.7):',a-h+c5,')')
T('1 U3->U7 e~_{N\\U6} Z , dZ_{N\\U6}, low*u_b', -h+a-h+c5-n1/2)
T('1 e~_{U6}/dZ_{U6} with a big factor, full window', -h+a-h,'must be BAD without windows')
T('1 same with M^{-1/4}', -h+a-h-Fr(1,4))
T('1 main term size', -h+2*a,'must be > threshold')
T('1 extra wave y>=n1', -h+2*a-n1/2)
T('1 pure non-resonant (h3)', h-2+2*a)
T('2 U3->N\\U7 large', -h+a+xi_op['N'])
T("2 small, NAIVE: HS(zeta_N')*op(C)", xi_HS["N'"]+opC_sm,'must be BAD: this is why (7.2) is needed')
T('2 small via (7.2), beta=U7, one big wave (h3)', h-2+a+c5)
T('2 small via (7.2), beta=U7, two big waves (h1)', -h-h+opC_sm)
T('2 small via (7.2), beta=N\\(U,U7) large', HSA_lg+xi_op['N']+opC_sm)
T('2 small via (7.2), border', xi_HS["N'"]+opA_sm+opC_sm)
T('2 small via (7.2), beta=s', xi_op['s'](n1)-h+opC_sm)
T('2 small via (7.2), beta=L', xi_op['L']+n1/2+opC_sm)
T('3 U3->s', -h+a+xi_op['s'](n1))
T('3 U3->L', xi_op['L']+n1/2+a-h+c5)
T('4 N\\U3->N\\U7 large', 2*xi_op['N']-h+a)
T('4 N\\U3->N\\U7 small', xi_HS['N']+opC_sm+xi_op['N'])
T('5 s,L->s,L', -1+2*c5+a+c5-n1/2)
T('5 s,L<->N\\U', xi_op['N']+xi_op['s'](n1)+a+n1/2)
for k in kf: T(f'6 one f_k, k=M^{k}', -(k+1)/2+c5+max(a+c5-k/2,-L6)-k/2, '(h1) J0~k')
for k in kf: T(f'6 one f_k, k=M^{k}, without J0-gain', -(k+1)/2+c5+max(a+c5-k/2,-L6))
for k in kf: T(f'6 both f_k, k=M^{k}', -k/2+c5-(k+1)/2+c5+a+c5)
print(' --- conclusion 7.7 / Lemma 7.3')
T('alpha^T+alpha^0', -h+2*a-c/16)
T('representative truth n1^-3', -h+2*a-3*n1)
T('Lemma 7.3 s-terms (h2)', h+h-Fr(3,2)*L6)
T('Lemma 7.3 d, large (h1)', -h-L6)
T('Lemma 7.3 d, small', -h-L6)
T('Lemma 7.3 d_L', n1/2-L6)
T('Lemma 7.3 s,L with (h2)', -h+c5-L6)
T('Lemma 7.3 f_k at k=L6', L6/2+(L6-1)/2-L6-(L6+1)/2+c5)
print('\n smallest margins (largest exponent relative to the threshold, main terms and deliberate BAD lines removed):')
for d,t,v in sorted([x for x in res if x[0]<mk(0)],key=lambda x:x[0].v,reverse=True)[:22]: print('   ',str(d).ljust(34),t)
