# L(E) near 0 for V = a and other matrices; run in a folder that contains the binary ./toral (see run_numerics.sh)
import os
src=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'toral_check.py')).read()
# only the second part (expansion) is used
pre=src[:src.index("stat = defaultdict(list)")]
mid=src[src.index("def Ucoef"):src.index("cat = [[2, 1], [1, 1]]")]
exec(pre+"\n"+mid)
import subprocess
def run(kind,A,w,N,E0="0",dE="0",NE="-3",lam="1",seed="77"):
    F=(pot_all if kind=="example" else pot_odd)(A,w)
    args=[]
    for (k,l),c in F.items():
        args+= [str(c),str(k//2),str(l//2)]
    o=subprocess.run(["nice","-n","5","./toral",*map(str,A[0]+A[1]),N,seed,lam,E0,dE,NE,*args],capture_output=True,text=True).stdout
    print(kind,"A =",A,"trace",A[0][0]+A[1][1],"w =",w,"V = a,",len(F),"frequencies"); print(o,end="",flush=True)
run("remark",[[4,1],[3,1]],(1,0),"2e6")
run("remark",[[-4,1],[3,-1]],(1,0),"2e6")
run("example",[[4,1],[3,1]],(1,0),"4e6")
run("example",[[-2,1],[1,-1]],(1,0),"8e6")
run("example",[[-3,1],[2,-1]],(0,1),"4e6")
run("example",[[2,1],[3,2]],(1,1),"4e6")
