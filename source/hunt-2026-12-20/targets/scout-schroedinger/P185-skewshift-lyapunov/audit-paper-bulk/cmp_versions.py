import sys,difflib
O=open(sys.argv[1],encoding='utf8').read().split('\n'); N=open(sys.argv[2],encoding='utf8').read().split('\n')
def cut(L,a,b):
    i=next(k for k,x in enumerate(L) if a in x); j=next(k for k,x in enumerate(L) if k>i and b in x); return i,L[i:j]
S=[('1.1 question','\\label{subsec:question}','\\label{subsec:results}'),('1.2 results','\\label{subsec:results}','\\label{subsec:mean-intro}'),('1.3 means','\\label{subsec:mean-intro}','\\label{subsec:idea}'),('1.4 idea','\\label{subsec:idea}','\\label{subsec:known}'),('1.5 known','\\label{subsec:known}','\\label{subsec:open}'),('1.6-1.7 open','\\label{subsec:open}','\\label{sec:prep}'),
('2 preparations','\\label{sec:prep}','\\label{sec:cell}'),('3 cell','\\label{sec:cell}','\\label{sec:height}'),('6 corollary','\\label{sec:cor}','\\label{sec:mean}'),('7 means','\\label{sec:mean}','\\label{sec:num}'),('8 numerics','\\label{sec:num}','\\section*{Provenance}'),('provenance','\\section*{Provenance}','\\begin{thebibliography}'),('bibliography','\\begin{thebibliography}','\\end{document}')]
for t,a,b in S:
    try: i,x=cut(O,a,b); j,y=cut(N,a,b)
    except StopIteration: print(t,'marker missing'); continue
    ch=[(o,p,q,r,s) for o,p,q,r,s in difflib.SequenceMatcher(None,x,y,autojunk=False).get_opcodes() if o!='equal']
    print('%-15s old lines %d-%d, new %d-%d: %s'%(t,i+1,i+len(x),j+1,j+len(y),'IDENTICAL' if not ch else 'changed blocks: '+', '.join('new %d-%d'%(j+r+1,j+s) for o,p,q,r,s in ch)))
