# AI-generated (Cursor agent, audit of P185).  Test of cell_bound.c with separate code (mpmath, 60 digits):
# for random cells of the grid and random (x,y,w) in the cell x [w0-delta,w0+delta] (half of them at corners) compare log||M_n|| with the bound printed by the C code,
# and compare the C value at the centre with the value computed here from the ORIGINAL definition T(x,y)=(x+y,y+w), f(x,y)=cos 2 pi x - cos 2 pi(x+y).
import subprocess, random, sys
from mpmath import mp, mpf, cos, pi, sqrt, log, floor
mp.dps = 60
phi = (sqrt(5)-1)/2
def lognorm(g,n,x,y,w):
    a,b,c,d = mpf(1),mpf(0),mpf(0),mpf(1)
    for j in range(n):
        v = g*(cos(2*pi*x)-cos(2*pi*(x+y)))
        a,b,c,d = -v*a-c, -v*b-d, a, b
        x,y = x+y, y+w
    h = a*a+b*b+c*c+d*d
    return log((sqrt(h+2)+sqrt(h-2))/2)          # det = 1: s^2+1/s^2 = h, s = (sqrt(h+2)+sqrt(h-2))/2
random.seed(20261222)
for g,n,NX,NY,delta in [("0.5",80,200,40000,"1e-8"),("0.8",60,200,80000,"1e-7"),("1.0",40,200,80000,"1e-7"),("1.0",40,50,5000,"1e-6")]:
    stride = NY//40+1
    out = subprocess.run([sys.argv[1],g,str(n),str(NX),str(NY),delta,"g",str(stride),"dump"],capture_output=True,text=True).stdout.splitlines()
    cells = [l.split()[1:] for l in out if l.startswith("cell")]
    pick = random.sample(cells,150)
    worst, cen, viol, slack = mpf(10), mpf(0), 0, mpf(0)
    for i,k,lt,lc in pick:
        i,k = int(i),int(k)
        xc,yc = (i+mpf(1)/2)/(2*NX), (k+mpf(1)/2)/NY
        cen = max(cen, abs(lognorm(mpf(g),n,xc,yc,phi)-mpf(lc)))
        for t in range(4):
            r = [mpf(random.choice([-1,1])) if t<2 else mpf(random.uniform(-1,1)) for _ in range(3)]
            v = lognorm(mpf(g),n, xc+r[0]/(4*NX), yc+r[1]/(2*NY), phi+r[2]*mpf(delta))
            s = mpf(lt)-v; worst = min(worst,s); slack += s; viol += (s<0)
    print("g=%s n=%d NX=%d NY=%d delta=%s: %d points in %d cells, violations %d, smallest slack %s, mean slack %s, largest error of the centre value %s"
          % (g,n,NX,NY,delta,4*len(pick),len(pick),viol,mp.nstr(worst,4),mp.nstr(slack/(4*len(pick)),4),mp.nstr(cen,3)), flush=True)
