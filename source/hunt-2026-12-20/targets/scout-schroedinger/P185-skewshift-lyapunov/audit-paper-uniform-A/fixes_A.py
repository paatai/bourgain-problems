# Every OLD text of my report must occur exactly once in version 1 (2dccc777...). The patched copy v1-with-fixes-A.tex is only a test that the NEW texts compile.
import hashlib
src=open("v1-frozen.tex",encoding="utf-8").read()
assert hashlib.sha256(src.encode()).hexdigest()=="2dccc777da236355beb0e8053962cae4a470a9f79b2ff94665a78fa7a418e0a0"
F=[]
F.append(("R1","required",r"""The couplings are special: they have the size $q_{k+1}^{-1/2}$, where $q_k$ are the denominators of those convergents of $\alpha$ after which the next partial quotient is at least $1/\eta_0$.""",
r"""The couplings are special: they have the size $q_{k+1}^{-1/2}$, where $q_k$ are the denominators of certain convergents of $\alpha$, and the partial quotient after such a convergent is at least $1/\eta_0$."""))
F.append(("R2","required",r"""For $\eta=10^{-2},10^{-3},10^{-4}$ its median is at most $1.67$, $0.35$, $0.148$ and its maximum is at most $10.4$, $1.48$, $0.281$, without growth in $q$.""",
r"""For $\eta=10^{-2},10^{-3},10^{-4}$ its median is at most $1.67$, $0.35$, $0.148$ and its maximum is at most $10.4$, $1.48$, $0.281$. For $\frac{13361}{14652}$, $\frac{10946}{17711}$ and $\frac{876}{23809}$ we took only $\eta=10^{-2},10^{-3}$; the medians are at most $1.93$, $0.39$ and the maxima at most $15.1$, $2.48$. The medians do not grow with $q$. The maxima depend strongly on the choices."""))
F.append(("R3","required",r"""In this case $\varrho/\sqrt\eta=2.2$ is small, and for $q=1$ and the same $s,\varrho,\chi'$ we found the same value within the statistical error.""",
r"""In this case $\varrho/\sqrt\eta=2.2$ is small, so the three resonances are not well separated. A longer run gave $\ell L=5.28(9)$ for this case, where the limit formula gives $4.19$. With the same $s,\varrho,\chi'$ and nearly the same $\eta$ we found $5.29(2)$ for $q=1$, $4.43(3)$ for $\frac8{13}$ and $5.47(3)$ for $\frac{89}{144}$."""))
F.append(("R4","required",r"""Bourgain \cite{Bo02a} and Wang \cite{Wa26} treat energies near the upper edge of the spectrum for every $\lambda>0$ and sets of frequencies that depend on $\lambda$.""",
r"""For every $\lambda>0$ and a set of frequencies of positive measure that depends on $\lambda$, Bourgain \cite[Theorem~2]{Bo02a} proved that there is some point spectrum, and Wang \cite{Wa26} treats energies near the upper edge of the spectrum."""))
F.append(("R5","required",r"""The paper depends on Sections~2.1 to 2.4 and Lemma~6 of the companion paper \cite{LB}.""",
r"""The paper depends on Sections~2.1 to 2.4, Lemma~6 and formula (3.4) of the companion paper \cite{LB}."""))
F.append(("R6","should",r"""The second symmetry replaces $\kappa$ by $\pi-\kappa$""",r"""The symmetry in $E$ replaces $\kappa$ by $\pi-\kappa$"""))
F.append(("O1","optional",r"""Let $A=5$, $\tau=0.4$ and $0.1\le\varrho\le0.4$.""",r"""Let $A=5$ (but $s=\frac52$ if $q=1$), $\tau=0.4$ and $0.1\le\varrho\le0.4$."""))
F.append(("O2","optional",r"""The number $\eta_0$ is not computed, and it is extremely small. The couplings""",r"""The number $\eta_0$ is not computed, and our proof gives only an extremely small value. The couplings"""))
F.append(("O3","optional",r"""for which $L$ is positive, with the predicted value, on a part of the spectrum""",r"""for which $L$ is positive, with the predicted value up to a factor between $1-\mu$ and $1+\mu$, on a part of the spectrum"""))
F.append(("O4","optional",r"""\ge(1-4e^{-s^2/4})e^{1/2}-1\ge0.6 .""",r"""\ge(1-4e^{-s^2/4})e^{1/2}-1\ge0.6\qquad\text{for large }s_0."""))
out=src
for k,w,o,n in F:
    c=src.count(o); print(k,w,"occurrences of OLD in version 1:",c,"line",src[:src.find(o)].count("\n")+1); assert c==1 and out.count(o)==1; out=out.replace(o,n)
SENT=open("provenance_sentence.txt",encoding="utf-8").read().strip()
ph=r"\textbf{[Place for the sentence on the audits.]}"; assert src.count(ph)==1; out=out.replace(ph,SENT)
open("v1-with-fixes-A.tex","w",encoding="utf-8").write(out)
md=[]
for k,w,o,n in F: md.append("**%s (line %d, %s).**\n\nOLD:\n\n```latex\n%s\n```\n\nNEW:\n\n```latex\n%s\n```\n"%(k,src[:src.find(o)].count("\n")+1,w,o,n))
open("fixes_A.md","w",encoding="utf-8").write("\n".join(md))
