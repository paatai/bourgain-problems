/* Total (geodesic) curvature and length of a nodal set by ADAPTIVE TRIANGLES.   AI-generated (Grok Build), audit of P257.
 *
 * Method (different from scripts/trace.c, which follows curves from boundary to boundary): the domain is triangulated.  A triangle
 * is accepted if either the function is too large on it to have a zero, or the direction of the gradient varies by less than TOL
 * on it (vertices, edge midpoints, centre); otherwise it is cut into four.  In an accepted triangle the nodal line meets the
 * boundary in at most two points, which are found by root finding on the edges, and the turning of the exact normal between the two
 * points is added.  Closed ovals, arcs and near-singular points are treated in the same way; nothing depends on start points.
 *
 * Modes (first word of each problem on stdin):
 *   E  n lam th R M : u = Re( e^{i th} e^{lam z} prod (z - xi_j) ), n pairs follow; domain |z| < R; M x M initial squares
 *   J  M k R G      : u = Re sum_{m=0}^{M} c_m Jt_m(z), Jt_m = z^m 0F1(;m+1;-k^2|z|^2/4), M+1 pairs follow; domain |z|<R; G x G squares
 *   S  l G          : spherical harmonic of degree l,  sum_m Re(c_m (x+iy)^m) Qbar_l^m(z), l+1 pairs follow; G = initial subdivision
 * Output: K  length  unresolved  evaluations
 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static double TOL = 0.12; static int MAXD = 20;
#define NM 5000
static int n, mode; static double lam, th, RR, kk; static double cx[NM], cy[NM], ra[NM], rb[NM];
static long nev;
typedef struct { double x, y, z, v, a, b, c; } P;         /* point, value, gradient (a,b,c) */

static void evalE(P *p){                                  /* value cos(arg f), gradient conj(f'/|f|) */
  double lx = lam, ly = 0, arg = th + lam*p->y;
  double px = 1, py = 0;
  for(int j=0;j<n;j++){ double u=p->x-cx[j], w=p->y-cy[j], q=u*u+w*w; if(q<1e-290){ u=1e-145; w=0; q=u*u; }
    lx += u/q; ly -= w/q; double s=1/sqrt(q); double a=px*(u*s)-py*(w*s), b=px*(w*s)+py*(u*s); px=a; py=b; if((j&15)==15){ double m=1/sqrt(px*px+py*py); px*=m; py*=m; } }
  double ca=cos(arg), sa=sin(arg); double fx=px*ca-py*sa, fy=px*sa+py*ca;
  p->v=fx; double gx=fx*lx-fy*ly, gy=fx*ly+fy*lx; p->a=gx; p->b=-gy; p->c=0;
}
static void evalJ(P *p){
  double r2=p->x*p->x+p->y*p->y, q=kk*kk/4, X=-q*r2; double zx=1, zy=0, pzx=0, pzy=0; double v=0, Gx=0, Gy=0;
  /* 2 d_z u = sum [ m c_m Jt_{m-1} + conj( -c_m q/(m+1) Jt_{m+1} ) ] - c_0 q conj(z) 0F1(;2;X)
     (d_z Jt_m = m Jt_{m-1} for m>=1, d_z Jt_0 = -q conj(z) 0F1(;2;X), dbar Jt_m = -q/(m+1) Jt_{m+1}) */
  static double F[NM]; 
  for(int m=0;m<=n+1;m++){ double t=1,s=1; for(int j=1;j<90;j++){ t*=X/(j*(double)(m+j)); s+=t; if(fabs(t)<1e-18) break; } F[m]=s; }
  for(int m=0;m<=n;m++){
    double jx=zx*F[m], jy=zy*F[m]; v += cx[m]*jx-cy[m]*jy;
    if(m>0){ double ux=pzx*F[m-1], uy=pzy*F[m-1]; Gx += m*(cx[m]*ux-cy[m]*uy); Gy += m*(cx[m]*uy+cy[m]*ux); }
    double nx=zx*p->x-zy*p->y, ny=zx*p->y+zy*p->x; double wx=nx*F[m+1], wy=ny*F[m+1]; double e=-q/(m+1);
    Gx += e*(cx[m]*wx-cy[m]*wy); Gy -= e*(cx[m]*wy+cy[m]*wx);
    pzx=zx; pzy=zy; zx=nx; zy=ny; }
  Gx -= q*F[1]*(cx[0]*p->x+cy[0]*p->y); Gy -= q*F[1]*(cy[0]*p->x-cx[0]*p->y);
  p->v=v; p->a=Gx; p->b=-Gy; p->c=0;                      /* G = u_x - i u_y */
}
static double lgn;                                         /* Qbar_l^l */
static void initS(void){ int l=n; for(int m=0;m<l;m++) ra[m]=2.0*(m+1)/sqrt((double)(l-m)*(l+m+1));
  for(int m=0;m<l-1;m++) rb[m]=sqrt((double)(l-m-1)*(l+m+2)/((double)(l-m)*(l+m+1)));
  double s=0; for(int j=1;j<=l;j++) s+=log((2.0*j-1)/(2.0*j)); lgn=exp(0.5*s)*sqrt((2.0*l+1)/(4*M_PI)); }
static void evalS(P *p){
  int l=n; double x=p->x,y=p->y,z=p->z, rr=x*x+y*y; static double Q[NM+3]; static double sc[NM+3];
  /* downward recursion for Q_m; factor r^m kept separate through scaling: T_m = Q_m r^m , r = sqrt(rr) */
  double r=sqrt(rr); double c1=1,s1=0; if(r>0){ c1=x/r; s1=y/r; }
  Q[l+1]=0; Q[l]=1; sc[l]=0; double big=1e200; double off=0;
  for(int m=l-1;m>=0;m--){ double q=ra[m]*z*Q[m+1] - (m<l-1? rr*rb[m]*Q[m+2]:0); Q[m]=q; sc[m]=off;
    if(fabs(q)>big){ off+=log(big); Q[m]/=big; Q[m+1]/=big; sc[m]=off; } }
  /* r^m * Q_m * lgn * e^{sc}; ends: sums with (x+iy)^m = r^m e^{i m a} */
  double v=0,Fx=0,Fy=0,Fz=0; double ca=1,sa=0,pc=1,ps=0; double lr=(r>0)?log(r):-745;
  for(int m=0;m<=l;m++){
    double rm=(m==0)?exp(sc[0]):exp(m*lr+sc[m]); double re=cx[m]*ca-cy[m]*sa, im=cx[m]*sa+cy[m]*ca; (void)im;
    v += re*rm*Q[m];
    if(m<l){ /* d/dz Q_m = Q_{m+1} N_m/N_{m+1} = sqrt((l-m)(l+m+1)) Q_{m+1} (as polynomials in z) ; scale of Q[m+1] is sc[m+1] unless rescaled */
      double q1=Q[m+1], s2=sc[m+1]; if(sc[m]!=sc[m+1]) { s2=sc[m]; }
      double rr1=(m==0)?exp(s2):exp(m*lr+s2); Fz += re*rr1*q1*sqrt((double)(l-m)*(l+m+1)); }
    if(m>0){ double r1=(m==1)?exp(sc[1]):exp((m-1)*lr+sc[m]); double a=cx[m]*pc-cy[m]*ps, b=cx[m]*ps+cy[m]*pc; Fx += m*a*r1*Q[m]; Fy -= m*b*r1*Q[m]; }
    pc=ca; ps=sa; double t=ca*c1-sa*s1; sa=ca*s1+sa*c1; ca=t; }
  v*=lgn; Fx*=lgn; Fy*=lgn; Fz*=lgn; double d=Fx*x+Fy*y+Fz*z; p->v=v; p->a=Fx-d*x; p->b=Fy-d*y; p->c=Fz-d*z;
}
static void ev(P *p){ nev++; if(mode=='E') evalE(p); else if(mode=='J') evalJ(p); else evalS(p); }
static P mid(const P*a,const P*b,double t){ P q; q.x=a->x+t*(b->x-a->x); q.y=a->y+t*(b->y-a->y); q.z=a->z+t*(b->z-a->z);
  if(mode=='S'){ double s=1/sqrt(q.x*q.x+q.y*q.y+q.z*q.z); q.x*=s; q.y*=s; q.z*=s; } ev(&q); return q; }
static double dist(const P*a,const P*b){ double x=a->x-b->x,y=a->y-b->y,z=a->z-b->z; return sqrt(x*x+y*y+z*z); }
static double ng(const P*p){ return sqrt(p->a*p->a+p->b*p->b+p->c*p->c); }
static P root(const P*a,const P*b){                        /* sign change on the edge: Illinois + bisection */
  double t0=0,t1=1,f0=a->v,f1=b->v; P q=*a; if(f0==0) return *a; if(f1==0) return *b;
  for(int it=0;it<60;it++){ double t=(it%4==3)?0.5*(t0+t1):(t0*f1-t1*f0)/(f1-f0); if(!(t>t0&&t<t1)) t=0.5*(t0+t1);
    q=mid(a,b,t); if(q.v==0||t1-t0<1e-13) break; if((q.v>0)==(f0>0)){ t0=t; f0=q.v; f1*=0.7; } else { t1=t; f1=q.v; f0*=0.7; }
    if(fabs(q.v)<1e-13*ng(&q)*dist(a,b)) break; }
  return q; }
static double Ktot,Ltot; static long unres; static double Rin2;
static double turning(const P*p,const P*q){
  double n1=ng(p),n2=ng(q); double a=p->a/n1,b=p->b/n1,c=p->c/n1,d=q->a/n2,e=q->b/n2,f=q->c/n2;
  if(mode=='S'){ double dp=a*q->x+b*q->y+c*q->z, s=dp/(1+p->x*q->x+p->y*q->y+p->z*q->z); a-=s*(p->x+q->x); b-=s*(p->y+q->y); c-=s*(p->z+q->z);
    double cr=q->x*(b*f-c*e)+q->y*(c*d-a*f)+q->z*(a*e-b*d); return atan2(cr,a*d+b*e+c*f); }
  return atan2(a*e-b*d,a*d+b*e); }
static void addseg(const P*p,const P*q){
  double w=1; if(mode!='S'){ int i1=p->x*p->x+p->y*p->y<Rin2, i2=q->x*q->x+q->y*q->y<Rin2; w=0.5*(i1+i2); if(w==0) return; }
  double t=turning(p,q); Ktot+=w*fabs(t); Ltot+=w*dist(p,q); }
static void tri(P a,P b,P c,int dep){
  P m1=mid(&a,&b,.5),m2=mid(&b,&c,.5),m3=mid(&c,&a,.5); double h=fmax(dist(&a,&b),fmax(dist(&b,&c),dist(&c,&a)));
  if(mode!='S'){ double r=sqrt(m1.x*m1.x+m1.y*m1.y); if(r-h>sqrt(Rin2)) return; }
  const P*L[6]={&a,&b,&c,&m1,&m2,&m3}; double gm=0,gi=1e300,vm=1e300; int pos=0;
  double sx=0,sy=0,sz=0; for(int i=0;i<6;i++){ double g=ng(L[i]); if(g>gm)gm=g; if(g<gi)gi=g; if(fabs(L[i]->v)<vm)vm=fabs(L[i]->v); pos+=L[i]->v>0; if(g>0){ sx+=L[i]->a/g; sy+=L[i]->b/g; sz+=L[i]->c/g; } }
  int same=(pos==0||pos==6);
  if(same && vm>1.2*h*gm && dep>=1) return;
  double s=sqrt(sx*sx+sy*sy+sz*sz), dev=0; if(s>0) for(int i=0;i<6;i++){ double g=ng(L[i]); if(g==0){dev=9;break;} double cs=(L[i]->a*sx+L[i]->b*sy+L[i]->c*sz)/(g*s); double q=acos(fmin(1,fmax(-1,cs))); if(q>dev)dev=q; } else dev=9;
  if(dev<TOL && gm<3*gi){
    if((a.v>0)==(b.v>0)&&(b.v>0)==(c.v>0)) return;
    P r[3]; int k=0; if((a.v>0)!=(b.v>0)) r[k++]=root(&a,&b); if((b.v>0)!=(c.v>0)) r[k++]=root(&b,&c); if((c.v>0)!=(a.v>0)) r[k++]=root(&c,&a);
    if(k==2) addseg(&r[0],&r[1]); return; }
  if(dep>=MAXD){ if(!same) unres++; return; }        /* cells of size 2^-MAXD of a start cell, at singular points: counted, not added */
  tri(a,m1,m3,dep+1); tri(m1,b,m2,dep+1); tri(m3,m2,c,dep+1); tri(m1,m2,m3,dep+1);
}
static P mk(double x,double y,double z){ P p={x,y,z,0,0,0,0}; if(mode=='S'){ double s=1/sqrt(x*x+y*y+z*z); p.x*=s;p.y*=s;p.z*=s; } ev(&p); return p; }
static void face(P A,P B,P C,int G){                       /* uniform G-subdivision of a spherical triangle */
  P *row=malloc((G+1)*sizeof(P)),*nx=malloc((G+1)*sizeof(P));
  for(int i=0;i<=G;i++){ double t=(double)i/G; row[i]=mk(A.x+(B.x-A.x)*t,A.y+(B.y-A.y)*t,A.z+(B.z-A.z)*t); }
  for(int k=1;k<=G;k++){ double s=(double)k/G; for(int i=0;i<=G-k;i++){ double t=(double)i/G, w=1-s-t; nx[i]=mk(A.x*w+B.x*t+C.x*s,A.y*w+B.y*t+C.y*s,A.z*w+B.z*t+C.z*s); }
    for(int i=0;i<=G-k;i++){ tri(row[i],row[i+1],nx[i],0); if(i<G-k) tri(row[i+1],nx[i+1],nx[i],0); }
    P*t=row; row=nx; nx=t; }
  free(row); free(nx); }
int main(int argc,char**argv){
  if(argc>1) TOL=atof(argv[1]); if(argc>2) MAXD=atoi(argv[2]);
  char w[8]; while(scanf("%7s",w)==1){ mode=w[0]; int G; Ktot=Ltot=0; unres=0; nev=0;
    if(mode=='S'){ if(scanf("%d %d",&n,&G)!=2) return 1; for(int j=0;j<=n;j++) if(scanf("%lf %lf",&cx[j],&cy[j])!=2) return 1; initS();
      double g=0.5*(1+sqrt(5)); double V[12][3]={{-1,g,0},{1,g,0},{-1,-g,0},{1,-g,0},{0,-1,g},{0,1,g},{0,-1,-g},{0,1,-g},{g,0,-1},{g,0,1},{-g,0,-1},{-g,0,1}};
      int T[20][3]={{0,11,5},{0,5,1},{0,1,7},{0,7,10},{0,10,11},{1,5,9},{5,11,4},{11,10,2},{10,7,6},{7,1,8},{3,9,4},{3,4,2},{3,2,6},{3,6,8},{3,8,9},{4,9,5},{2,4,11},{6,2,10},{8,6,7},{9,8,1}};
      /* rotate the icosahedron so that poles and symmetry planes are not on edges */
      double ax=.3,ay=.7,az=.2; P p[12]; for(int i=0;i<12;i++){ double x=V[i][0],y=V[i][1],z=V[i][2],t; t=x*cos(ax)-y*sin(ax); y=x*sin(ax)+y*cos(ax); x=t; t=x*cos(ay)-z*sin(ay); z=x*sin(ay)+z*cos(ay); x=t; t=y*cos(az)-z*sin(az); z=y*sin(az)+z*cos(az); y=t; p[i]=mk(x,y,z); }
      for(int i=0;i<20;i++) face(p[T[i][0]],p[T[i][1]],p[T[i][2]],G);
    } else {
      if(mode=='E'){ if(scanf("%d %lf %lf %lf %d",&n,&lam,&th,&RR,&G)!=5) return 1; for(int j=0;j<n;j++) if(scanf("%lf %lf",&cx[j],&cy[j])!=2) return 1; }
      else { if(scanf("%d %lf %lf %d",&n,&kk,&RR,&G)!=4) return 1; for(int j=0;j<=n;j++) if(scanf("%lf %lf",&cx[j],&cy[j])!=2) return 1; }
      Rin2=RR*RR; double e=0.0137*RR, a0=-1.03*RR-e, H=2.09*RR/G;
      P *row=malloc((G+1)*sizeof(P)),*nx=malloc((G+1)*sizeof(P)); for(int i=0;i<=G;i++) row[i]=mk(a0+i*H,a0*.997,0);
      for(int k=1;k<=G;k++){ for(int i=0;i<=G;i++) nx[i]=mk(a0+i*H,a0*.997+k*H,0); for(int i=0;i<G;i++){ tri(row[i],row[i+1],nx[i],0); tri(row[i+1],nx[i+1],nx[i],0); } P*t=row; row=nx; nx=t; }
      free(row); free(nx); }
    printf("%.10g %.10g %ld %ld\n",Ktot,Ltot,unres,nev); fflush(stdout); }
  return 0; }
