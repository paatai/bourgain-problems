/* Lemma 5 and Lemma 6 of the paper as printed: own test (floating point, evidence only).
   T_ex = product over the cell C_K of (1+W_n), from the definition of the potential (integer phases mod 2^64).
   T_K  = e^{i chi4 s3} U_-^T e^{i chi3 s3} U_0^T e^{i chi2 s3} U_+^T e^{i chi1 s3} with the printed B_bullet (2.11), printed z_K^pm (2.9),
          chi_j = - integral of the printed drift (3.5) over the four intervals.
   Also: |a_T| against e^{s^2/8}, the closed form of U_0 (3.8?) and the two symmetries of Lemma 6.
   usage: s3_cell p q eps A k rho tau T K seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <stdint.h>
#include <quadmath.h>
typedef double complex C; typedef __float128 Q;
typedef struct {C a,b,c,d;} M;
static M mul(M x,M y){ M r={x.a*y.a+x.b*y.c,x.a*y.b+x.b*y.d,x.c*y.a+x.d*y.c,x.c*y.b+x.d*y.d}; return r; }
static double nrm(M x){ double f=0; C v[4]={x.a,x.b,x.c,x.d}; for(int i=0;i<4;i++) f+=creal(v[i])*creal(v[i])+cimag(v[i])*cimag(v[i]); C det=x.a*x.d-x.b*x.c; double dd=cabs(det); double q=sqrt(fmax(0,f*f/4-dd*dd)); return sqrt(f/2+q); }
static M sub(M x,M y){ M r={x.a-y.a,x.b-y.b,x.c-y.c,x.d-y.d}; return r; }
static M diagp(double c){ M r={cexp(I*c),0,0,cexp(-I*c)}; return r; }
static double S; static C ZP,ZM,Z0;
static M Bm(int w,double t){ C q=cexp(I*M_PI*t*t), qi=conj(q); C f=I*S/2; M r;
  if(w==1){ r.a=0;r.d=0;r.b=f*cexp(-I*ZP)*qi;r.c=-f*cexp(I*ZP)*q; }
  else if(w==-1){ r.a=0;r.d=0;r.b=f*cexp(I*ZM)*q;r.c=-f*cexp(-I*ZM)*qi; }
  else { C g=f*(cexp(I*Z0)*q+cexp(-I*Z0)*qi); r.a=g;r.d=-g;r.b=0;r.c=0; } return r; }
static M axpy(M x,double h,M y){ M r={x.a+h*y.a,x.b+h*y.b,x.c+h*y.c,x.d+h*y.d}; return r; }
static M ode(int w,double T){ M u={1,0,0,1}; long N=(long)(T*T*400)+2000; double h=2*T/N; for(long k=0;k<N;k++){ double t=-T+k*h; M B1=Bm(w,t),B2=Bm(w,t+h/2),B4=Bm(w,t+h);
   M k1=mul(B1,u),k2=mul(B2,axpy(u,h/2,k1)),k3=mul(B2,axpy(u,h/2,k2)),k4=mul(B4,axpy(u,h,k3)); u=axpy(axpy(axpy(axpy(u,h/6,k1),h/3,k2),h/3,k3),h/6,k4);} return u; }
static uint64_t tofix(Q x){ x-=floorq(x); return (uint64_t)(x*18446744073709551616.0Q); }
static Q PI;
static double redphase(Q cyc){ cyc-=floorq(cyc); return (double)(2*PI*cyc); }
int main(int c,char**v){ PI=M_PIq; int p=atoi(v[1]),q=atoi(v[2]); double eps0=atof(v[3]),A=atof(v[4]); int kk=atoi(v[5]); double rho=atof(v[6]),tau=atof(v[7]),T=atof(v[8]); int K=atoi(v[9]); srand(atoi(v[10])); for(int i=0;i<10;i++) rand();
  Q al=(Q)p/q+(Q)eps0; uint64_t Al=tofix(al); al=(Q)Al/18446744073709551616.0Q; Q eps=al-(Q)p/q; double e=(double)eps;
  uint64_t X=((uint64_t)rand()<<33)^((uint64_t)rand()<<11)^rand(), Y=((uint64_t)rand()<<33)^((uint64_t)rand()<<11)^rand(); Q x=(Q)X/18446744073709551616.0Q,y=(Q)Y/18446744073709551616.0Q;
  double kap=M_PI*(kk+rho)/q, lam=A*sqrt(q*e); S=A/(2*sin(kap)); double ell=1/(q*e);
  Q xi=q*x+(Q)((q-1)*p)/2; Q cK=0.5Q-(xi+K)/(q*eps);
  /* beta_j phases */ double bb[64]; for(int j=0;j<q;j++){ C s=0; for(int n=0;n<q;n++) s+=cexp(2*I*M_PI*(fmod((double)p*n*(n-q)/(2.0*q),1.0)-fmod((double)n*j/q,1.0))); bb[j]=carg(s/q); }
  #define BB(j) bb[(((j)%q)+q)%q]
  Q Gc=y-eps/2*cK*cK; double Gam=redphase(Gc)+BB(K); Z0=Gam+I*tau;
  Q r1=(Q)rho/q*cK, r2=(Q)rho*(Q)rho/(q*eps)/(2*(Q)q);
  ZP=Z0+BB(K-kk)-BB(K)+redphase(r1-r2); ZM=Z0+BB(K+kk)-BB(K)+redphase(-r1-r2);
  /* exact product */
  Q lo=cK-(Q)ell/2,hi=cK+(Q)ell/2; int64_t n0=(int64_t)floorq(lo)+1,n1=(int64_t)floorq(hi);
  uint64_t th=Y+(uint64_t)n0*X, un=(uint64_t)n0; /* n(n-1)/2 mod 2^64 via 128 bit */ __int128 tr=((__int128)n0*(n0-1))/2; th+=(uint64_t)tr*Al; uint64_t inc=X+un*Al;
  double vt=kap/M_PI; M P={1,0,0,1}; C ch=cosh(tau),sh=sinh(tau); double kphase=fmod((double)n0*vt,1.0); { Q tmp=(Q)n0*((Q)kk+(Q)rho)/q; tmp-=floorq(tmp); kphase=(double)tmp; }
  C rot=cexp(2*I*M_PI*kphase), step=cexp(2*I*M_PI*vt);
  for(int64_t n=n0;n<=n1;n++){ double a=2*M_PI*(double)(int64_t)th*0x1.0p-64; C V=lam*(cos(a)*ch-I*sin(a)*sh); C f=I*V/(2*sin(kap)); C em=conj(rot)/ (creal(rot)*creal(rot)+cimag(rot)*cimag(rot));
    M u; C s1=P.a+em*P.c, s2=P.b+em*P.d; /* (1+W)P, W=f*(1,em;-rot,-1) */ u.a=P.a+f*s1; u.b=P.b+f*s2; u.c=P.c-f*rot*s1; u.d=P.d-f*rot*s2; P=u;
    th+=inc; inc+=Al; rot*=step; if((n&1023)==0) rot/=cabs(rot); }
  /* model */
  M Up=ode(1,T),U0=ode(0,T),Um=ode(-1,T); double eta=T*sqrt(e)*q; double pre=S*S/(8*M_PI);
  #define Fd(u) (pre*log(fabs(sin(M_PI*(rho+(u)))/sin(M_PI*(rho-(u))))))
  double c1=-(Fd(-rho-eta)-Fd(-0.5)), c2=-(Fd(-eta)-Fd(-rho+eta)), c3=-(Fd(rho-eta)-Fd(eta)), c4=-(Fd(0.5)-Fd(rho+eta));
  M TK=mul(diagp(c4),mul(Um,mul(diagp(c3),mul(U0,mul(diagp(c2),mul(Up,diagp(c1)))))));
  /* Lemma 6: symmetries */ C zp=ZP,zm=ZM; ZP=0; M U=ode(1,T); C aT=U.a,bT=U.b; double sym=cabs(U.c-conj(bT))+cabs(U.d-conj(aT));
  M Up2={aT,bT*cexp(-I*zp),conj(bT)*cexp(I*zp),conj(aT)}, Um2={conj(aT),-conj(bT)*cexp(I*zm),-bT*cexp(-I*zm),aT};
  printf("p/q=%d/%d eps=%.0e A=%g s=%.3f rho=%.2f tau=%+.2f T=%g K=%d | ||T_ex-T_K||=%.4f ||T_ex||=%.3f | |a_T|/e^{s^2/8}=%.5f, Lemma 6: %.1e %.1e %.1e det %.1e\n",p,q,e,A,S,rho,tau,T,K,nrm(sub(P,TK)),nrm(P),cabs(aT)*exp(-S*S/8),sym,nrm(sub(Up,Up2)),nrm(sub(Um,Um2)),cabs(aT*conj(aT)-bT*conj(bT)-1));
  return 0; }
