"""Audit P192: compare every coordinate pair of Figure 1 of the paper with an independent computation (float_figure.c)."""
import re,subprocess,sys
tex=open(sys.argv[1]).read()
curves=re.findall(r"\\addplot\[thick,(solid|dashed)\] coordinates \{([^}]*)\}",tex)
lines=[];meta=[]
for c,(style,txt) in enumerate(curves):
    pts=[(float(a),float(b)) for a,b in re.findall(r"\(([-\d.]+),([-\d.]+)\)",txt)]
    j=[1,2,3,4][c%4]
    assert (style=="solid")==(j%2==1)
    for x,y in pts: lines.append(f"{x} {j}"); meta.append((c,j,x,y))
out=subprocess.run(["/tmp/float_figure"],input="\n".join(lines)+"\n",capture_output=True,text=True).stdout.split("\n")
worst={}
for (c,j,x,y),l in zip(meta,out):
    v=l.split()[2]; d=abs(float(v)-y) if v!="nan" else 9
    tol=0.0006 if c<4 else 0.00011
    w=worst.setdefault(c,[0,0,None]); w[1]+=1
    if d>w[0]: w[0]=d; w[2]=(x,y,v)
    if d>tol: print("curve",c,"j",j,"phi",x,"paper",y,"mine",v)
for c,w in worst.items(): print("curve",c,"eigenvalue",[1,2,3,4][c%4],"points",w[1],"largest difference %.6f"%w[0],"at",w[2])
