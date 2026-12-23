from paper_formulas import *
import sys
def ren_old(f):
    r=f
    r=r.replace('C_j^x','\\tildec_j^x').replace('C_j','\\tildec_j')
    r=r.replace('U_0','u').replace('K_j(x)','\\tildek_j(x)').replace('K_j/','\\tildek_j/')
    r=r.replace('\\hatF','\\widetildeF')
    r=r.replace('2^m','2^\\ell').replace('2^{-m}','2^{-\\ell}').replace('J_m','J_\\ell').replace('p_m','p_\\ell').replace("p'_m","p'_\\ell").replace('2^{m+1}','2^{\\ell+1}').replace('\\sum_m','\\sum_\\ell').replace('2^{-mq}','2^{-\\ellq}').replace("J'_m","J'_\\ell")
    r=r.replace('\\{\\pm1\\}','\\{-1,1\\}')
    return r
def ren_new(f):
    r=f
    r=r.replace('\\tildec_j^{x}','\\tildec_j^x').replace('\\tildec_j^{\\,x}','\\tildec_j^x')
    return r
def loose(f):
    f=re.sub(r'\\in[J]','',f)
    f=re.sub(r'(?<=\\sum)_\{?[ij]\}?','',f); f=re.sub(r'(?<=\\sum)_\{j\\J\}','',f); f=re.sub(r'(?<=\\sum)_J','',f); f=re.sub(r'(?<=\\sum)_\{j\\inJ\}','',f); f=re.sub(r'(?<=\\sum)_\{j\}','',f)
    f=re.sub(r'd[yx]$','',f)
    f=f.replace('{','').replace('}','').replace('(','').replace(')','')
    return f
def sect(lst,a,b): return [(f,l) for f,l in lst if a<=l<b]
pairs=[('Sec 1 / results',26,60,86,186),('2.0 / 2.1',60,65,211,222),('2.1 Lemma1 / 2.2',65,80,222,256),('2.2 Lemma2 / 2.3',80,90,256,274),('2.3 Lemma3 / 2.4',90,108,274,308),('Prop4',108,168,309,413),('Sec4 proof T1',168,217,414,516),('Sec5 proof T2',217,258,526,609),('Sec7 T3',268,293,610,668)]
which=sys.argv[1:] 
for name,a,b,c,d in pairs:
    if which and not any(w in name for w in which): continue
    A=[(loose(ren_old(f)),f,l) for f,l in sect(O,a,b)]; Bn=[(loose(ren_new(f)),f,l) for f,l in sect(N,c,d)]
    sm=difflib.SequenceMatcher(None,[x[0] for x in A],[x[0] for x in Bn],autojunk=False)
    print('=====',name,len(A),len(Bn),'ratio %.3f'%sm.ratio())
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='equal': continue
        print(tag)
        for x in A[i1:i2]: print('   - L%d  %s'%(x[2],x[1]))
        for x in Bn[j1:j2]: print('   + L%d  %s'%(x[2],x[1]))
