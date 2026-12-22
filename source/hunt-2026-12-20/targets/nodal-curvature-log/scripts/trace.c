/* Nodal lines of u = Re f in the unit disc, f'(z) = e^{i th} e^{lam z} prod_j (z - zeta_j).
 * The level is fixed by Re f(zb) = 0.  f is never expanded in powers: increments of f are
 * computed by Gauss-Legendre quadrature of f' on short segments.
 * Every arc is traced from each of its two end points on |z|=1, so sums are halved.
 *
 * Per problem the output is
 *   n lam N narcs K L I1 I2 viol steps bad
 * K     total curvature of {u=0} in |z|<1
 * L     length
 * I1    integral over the lines, good set, of |W||Im Y'|
 * I2    integral over the lines, bad set, of 1/rho
 * viol  max over steps of rho*( |d arg f'|/2 - dA^chi - (good)|W||ImY'| dl - (bad) 25/rho dl )/dl
 *       (inequality (5.5) of CONSTRUCTOR.md says this is <= 0 up to the step error)
 * bad   arcs whose end point is not another start point (should be 0)
 *
 * Compile: gcc -O2 -o trace trace.c -lquadmath -lm        (quadruple precision)
 *          gcc -O2 -DLD -o trace_ld trace.c -lm           (80-bit precision, faster)
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#ifdef LD
typedef long double R;
#define SQ sqrtl
#define EX expl
#define SI sinl
#define CO cosl
#define AT2 atan2l
#define LG logl
#else
#include <quadmath.h>
typedef __float128 R;
#define SQ sqrtq
#define EX expq
#define SI sinq
#define CO cosq
#define AT2 atan2q
#define LG logq
#endif
typedef struct { R x, y; } C;
#define NMAX 4096
static int n; static R lam, th, shift, zx[NMAX], zy[NMAX];
static double EPS = 0.08;
static double H;

static C cmul(C a, C b){ C r = { a.x*b.x-a.y*b.y, a.x*b.y+a.y*b.x }; return r; }
static C cadd(C a, C b){ C r = { a.x+b.x, a.y+b.y }; return r; }
static C csc(C a, R t){ C r = { a.x*t, a.y*t }; return r; }
static R cab(C a){ return SQ(a.x*a.x+a.y*a.y); }

static C fp(C z){                       /* normalised f' */
  R e = EX(lam*z.x - shift), a = lam*z.y + th;
  C p = { e*CO(a), e*SI(a) };
  for(int j=0;j<n;j++){ C d = { z.x-zx[j], z.y-zy[j] }; p = cmul(p,d); }
  return p;
}
static double logfp(C z){               /* log|f'| without normalisation */
  double s = (double)(lam*z.x);
  for(int j=0;j<n;j++){ R a=z.x-zx[j], b=z.y-zy[j]; s += 0.5*(double)LG(a*a+b*b+1e-4000L); }
  return s;
}
/* 8 point Gauss-Legendre on [-1,1]; nodes refined to working precision at start-up */
#define NG 8
static R gx[NG], gw[NG];
static void gauss(void){
  for(int i=0;i<NG;i++){
    R x = CO((R)(3.14159265358979323846L*(i+0.75L)/(NG+0.5L))), pp=1;
    for(int it=0; it<60; it++){
      R p0=1,p1=x; for(int k=2;k<=NG;k++){ R p2=((2*k-1)*x*p1-(k-1)*p0)/k; p0=p1; p1=p2; }
      pp = NG*(x*p1-p0)/(x*x-1); R dx=p1/pp; x-=dx;
    }
    gx[i]=x; gw[i]=2/((1-x*x)*pp*pp);
  }
}
static C seg(C a, C b){                 /* integral of f' over [a,b] */
  C m = csc(cadd(a,b),(R)0.5L), h = { (b.x-a.x)/2, (b.y-a.y)/2 }, s = {0,0};
  for(int i=0;i<NG;i++){ C z = cadd(m, csc(h,gx[i])); s = cadd(s, csc(fp(z),gw[i])); }
  return cmul(s,h);
}
typedef struct { double Wx,Wy,aW,S,S0,T,Q,rho,ReY,ImY,Dx,Dy; int good; } G;
static double ax_[NMAX], ay_[NMAX];
static void geom(C z, G *g, int full){
  double Wx=(double)lam, Wy=0, Dx=0, Dy=0, S0=0, A0=0;
  for(int j=0;j<n;j++){
    double a=(double)(z.x-zx[j]), b=(double)(z.y-zy[j]), q=a*a+b*b; if(q<1e-300) q=1e-300;
    double ix=a/q, iy=-b/q; ax_[j]=ix; ay_[j]=iy;
    Wx+=ix; Wy+=iy; Dx-=ix*ix-iy*iy; Dy-=2*ix*iy; S0+=1/q; A0+=1/sqrt(q);
  }
  g->Wx=Wx; g->Wy=Wy; g->Dx=Dx; g->Dy=Dy; g->aW=hypot(Wx,Wy); g->S0=S0; g->S=S0+H;
  g->rho=1/(g->aW+sqrt(g->S));
  if(!full) return;
  double T=0;
  for(int j=0;j<n;j++){ double mj=hypot(ax_[j],ay_[j]);
    for(int k=0;k<j;k++) T+=2*hypot(ax_[j]-ax_[k],ay_[j]-ay_[k])*mj*hypot(ax_[k],ay_[k]); }
  g->T=T; g->Q=(T+H*S0)/(A0+H)+H;
  double w2=Wx*Wx+Wy*Wy, cx=(Wx*Wx-Wy*Wy), cy=2*Wx*Wy, c2=cx*cx+cy*cy;
  g->ReY=-(Dx*cx+Dy*cy)/c2; g->ImY=-(Dy*cx-Dx*cy)/c2;
  g->good = !( g->Q>=0.01*S0 && w2<=2*g->S );
}
static double chiA(C z, G *g){          /* A^chi = chi(|W|^2/S) * arctan( Im P / |Re P| ), P=f'/W */
  double x=g->aW*g->aW/g->S, chi = x<=0.25?0:(x>=0.5?1:4*x-1);
  if(chi==0) return 0;
  C f=fp(z); R m=cab(f); double fx=(double)(f.x/m), fy=(double)(f.y/m);
  double Px=fx*g->Wx+fy*g->Wy, Py=fy*g->Wx-fx*g->Wy;
  return chi*atan2(Py,fabs(Px));
}
static double K,L,I1,I2,viol; static long steps;

static int trace(C z, C *end){
  C f = {0,0}; G g; geom(z,&g,1);
  C d = fp(z); R m=cab(d);
  double sg=1; { double rr=(double)((-d.y*z.x*-1) ); (void)rr; }
  /* tangent tau with f' tau = i|f'| * sg */
  C tau = { d.y/m, d.x/m };             /* i conj(f')/|f'| = i(dx - i dy)/m = (dy + i dx)/m */
  if((double)(tau.x*z.x+tau.y*z.y)>0) sg=-1;
  double Ac=chiA(z,&g); double k0=0;
  for(long it=0; it<4000000; it++){
    d=fp(z); m=cab(d); tau.x=sg*d.y/m; tau.y=sg*d.x/m;
    double h=EPS*g.rho;
    C zm = cadd(z,csc(tau,(R)(h/2))); C dm=fp(zm); R mm=cab(dm);
    C tm = { sg*dm.y/mm, sg*dm.x/mm };
    C z1 = cadd(z,csc(tm,(R)h));
    f = cadd(f,seg(z,z1));
    for(int c=0;c<3;c++){               /* Newton back to Re f = 0 */
      C e=fp(z1); R q=e.x*e.x+e.y*e.y; C dz={ -f.x*e.x/q, f.x*e.y/q };
      C z2=cadd(z1,dz); f=cadd(f,seg(z1,z2)); z1=z2;
      if((double)cab(dz)<1e-13*h) break;
    }
    C e=fp(z1);
    double dt=(double)AT2(d.x*e.y-d.y*e.x, d.x*e.x+d.y*e.y);
    C dd={z1.x-z.x,z1.y-z.y}; double dl=(double)cab(dd);
    G g1; geom(z1,&g1,1);
    double Ac1=chiA(z1,&g1);
    /* mid point data for the right side of (5.5) */
    C zc=csc(cadd(z,z1),(R)0.5L); G gc; geom(zc,&gc,1);
    double r=0;
    if(gc.good) r=gc.aW*fabs(gc.ImY); else r=25/gc.rho;
    /* orientation of the text is f' tau = i|f'|, i.e. sg=+1 */
    double v=0.5*fabs(dt)-sg*(Ac1-Ac)-r*dl;
    if(g.good==gc.good && gc.good==g1.good){ double vv=v*gc.rho/dl; if(vv>viol) viol=vv; }
    K+=fabs(dt); L+=dl; k0+=fabs(dt);
    if(gc.good) I1+=r*dl; else I2+=dl/gc.rho;
    steps++;
    z=z1; g=g1; Ac=Ac1;
    if((double)(z.x*z.x+z.y*z.y)>1.0 && it>0){ *end=z; return 1; }
    if((double)(z.x*z.x+z.y*z.y)>1.0 && it==0){ *end=z; return 1; }
  }
  *end=z; return 0;
}
/* f at b minus f at a along the straight segment, with small panels */
static C path(C a, C b){
  R len=cab((C){b.x-a.x,b.y-a.y}); int k=(int)((double)len*(4+2*(n+fabs((double)lam))))+1;
  C s={0,0}, p=a; for(int i=1;i<=k;i++){ C q={ a.x+(b.x-a.x)*i/k, a.y+(b.y-a.y)*i/k }; s=cadd(s,seg(p,q)); p=q; }
  return s;
}
static double circmax(double rad, C zb, double *sh){   /* log max |Re f| on |z|=rad */
  double mx=-1e300; for(int i=0;i<720;i++){ C z={ rad*cos(i*M_PI/360), rad*sin(i*M_PI/360) }; double l=logfp(z); if(l>mx) mx=l; }
  shift=mx; *sh=mx;
  C z0={rad,0}; C f=path(zb,z0); double best=fabs((double)f.x);
  int M=(int)(400+12*(n+fabs((double)lam)*rad)); C p=z0;
  for(int i=1;i<=M;i++){ R a=2*(R)3.14159265358979323846264338328L*i/M; C q={ rad*CO(a), rad*SI(a) }; f=cadd(f,seg(p,q)); p=q; if(fabs((double)f.x)>best) best=fabs((double)f.x); }
  return log(best)+mx;
}
int main(int argc,char**argv){
  if(argc>1) EPS=atof(argv[1]);
  gauss(); double l_,t_,bx,by;
  while(scanf("%d %lf %lf %lf %lf",&n,&l_,&t_,&bx,&by)==5){
    lam=l_; th=t_; for(int j=0;j<n;j++){ double a,b; if(scanf("%lf %lf",&a,&b)!=2) return 1; zx[j]=a; zy[j]=b; }
    H=fmax(1,fmax(n,fabs(l_)));
    C zb={bx,by}; double s1,s8; double m8=circmax(8,zb,&s8), m1=circmax(1,zb,&s1); double N=m8-m1;
    K=L=I1=I2=0; viol=-1e9; steps=0;
    /* sign changes on |z|=1 */
    static C st[200000]; int ns=0; C z={1,0}; C f=path(zb,z); double t=0;
    while(t<2*M_PI){
      G g; geom(z,&g,0); double h=0.25*g.rho; if(t+h>2*M_PI) h=2*M_PI-t+1e-18; double t1=t+h; if(t1>2*M_PI) t1=2*M_PI;
      C q={ CO((R)t1), SI((R)t1) }; if(t1>=2*M_PI){ q.x=1; q.y=0; }
      C f1=cadd(f,seg(z,q));
      if((double)f.x*(double)f1.x<0){   /* bisection + secant on the arc */
        R a=t,b=t1; C fa=f; C za=z;
        for(int it=0;it<120;it++){ R c=(a+b)/2; C zc={CO(c),SI(c)}; C fc=cadd(fa,seg(za,zc));
          if((fc.x<0)==(fa.x<0)){ a=c; fa=fc; za=zc; } else b=c; if(b-a<(R)1e-30L) break; }
        st[ns++]=za;
      }
      z=q; f=f1; t=t1; if(t>=2*M_PI) break;
    }
    int bad=0;
    for(int i=0;i<ns;i++){ C e; int ok=trace(st[i],&e); double best=1e9; int bi=-1;
      R r=cab(e); C en={e.x/r,e.y/r};
      for(int k=0;k<ns;k++) if(k!=i){ double q=(double)cab((C){st[k].x-en.x,st[k].y-en.y}); if(q<best){best=q;bi=k;} }
      (void)bi; G g; geom(en,&g,0); if(!ok||best>1.0*g.rho) bad++; }
    printf("%d %g %.4f %d %.6f %.6f %.6f %.6f %.4g %ld %d\n",n,l_,N,ns/2,K/2,L/2,I1/2,I2/2,viol,steps,bad);
    fflush(stdout);
  }
  return 0;
}
