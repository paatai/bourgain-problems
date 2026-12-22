/* Audit of CONSTRUCTOR-2-edges.md: own program for the exponent of
   phi(n+1) = (2 + V_tau(n) + pi eps k^2) phi(n) - phi(n-1),
   V_tau(n) = lambda cos(2 pi theta_n + i tau), theta_{n+1}=theta_n+x_n, x_{n+1}=x_n+alpha.
   Phases are 64-bit integers modulo 2^64, so the orbit is exact for the frequency A/2^64.
   The recursion is written in differences d = phi(n+1)-phi(n).
   usage: own_lyap p q sign eta mu tau N seed k1 k2 ...
   output: k, L/sqrt(pi eps) and its standard error from 20 blocks                              */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <complex.h>
typedef unsigned __int128 u128;
static uint64_t rng;
static uint64_t next(void){ rng+=0x9E3779B97F4A7C15ULL; uint64_t z=rng; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
#define MAXK 40
#define NB 20
int main(int c,char**v){
  if(c<10){fprintf(stderr,"args\n");return 1;}
  long p=atol(v[1]),q=atol(v[2]); int sg=atoi(v[3]);
  double eta=atof(v[4]),mu=atof(v[5]),tau=atof(v[6]); double Nd=atof(v[7]); rng=strtoull(v[8],0,10);
  int nk=c-9; if(nk>MAXK) nk=MAXK; double k[MAXK];
  for(int i=0;i<nk;i++) k[i]=atof(v[9+i]);
  long double epsl=(long double)eta/((long double)q*q);
  /* alpha = p/q + sg*eps as integer/2^64 */
  uint64_t A=(uint64_t)((((u128)p)<<64)/q);
  uint64_t e=(uint64_t)roundl(epsl*18446744073709551616.0L);
  A = sg>0 ? A+e : A-e;
  double eps=(double)epsl, lam=M_PI*mu*sqrt((double)q)*eps, a=sqrt(M_PI*eps);
  uint64_t x=next(),th=next();
  long N=(long)Nd, bl=N/NB;
  const double sc=2*M_PI/18446744073709551616.0;
  printf("p/q=%ld/%ld sign=%d eta=%g mu=%g tau=%g eps=%.6e lambda=%.6e N=%ld cells=%.1f\n",p,q,sg,eta,mu,tau,eps,lam,N,(double)N*q*eps);
  double res[MAXK][NB];
  if(tau==0){
    double u[MAXK],d[MAXK],w[MAXK]; double lg[MAXK];
    for(int i=0;i<nk;i++){u[i]=1;d[i]=0.3*a;w[i]=M_PI*eps*k[i]*k[i];lg[i]=0;}
    for(int b=0;b<NB;b++){
      for(int i=0;i<nk;i++) lg[i]=-0.5*log(u[i]*u[i]+(u[i]+d[i])*(u[i]+d[i]));
      for(long n=0;n<bl;n++){
        double V=lam*cos(sc*(double)(int64_t)th); th+=x; x+=A;
        for(int i=0;i<nk;i++){ d[i]+=(V+w[i])*u[i]; u[i]+=d[i]; }
        if((n&255)==255) for(int i=0;i<nk;i++){ double m=fabs(u[i])+fabs(d[i]); if(m>1e100){u[i]/=m;d[i]/=m;lg[i]+=log(m);} }
      }
      for(int i=0;i<nk;i++){ lg[i]+=0.5*log(u[i]*u[i]+(u[i]+d[i])*(u[i]+d[i])); res[i][b]=lg[i]/bl/a; }
    }
  } else {
    double complex u[MAXK],d[MAXK]; double w[MAXK],lg[MAXK]; double ch=lam*cosh(tau),sh=lam*sinh(tau);
    for(int i=0;i<nk;i++){u[i]=1;d[i]=0.3*a;w[i]=M_PI*eps*k[i]*k[i];lg[i]=0;}
    for(int b=0;b<NB;b++){
      for(int i=0;i<nk;i++) lg[i]=-0.5*log(creal(u[i]*conj(u[i])+(u[i]+d[i])*conj(u[i]+d[i])));
      for(long n=0;n<bl;n++){
        double t=sc*(double)(int64_t)th; double complex V=ch*cos(t)-I*sh*sin(t); th+=x; x+=A;
        for(int i=0;i<nk;i++){ d[i]+=(V+w[i])*u[i]; u[i]+=d[i]; }
        if((n&255)==255) for(int i=0;i<nk;i++){ double m=cabs(u[i])+cabs(d[i]); if(m>1e100){u[i]/=m;d[i]/=m;lg[i]+=log(m);} }
      }
      for(int i=0;i<nk;i++){ lg[i]+=0.5*log(creal(u[i]*conj(u[i])+(u[i]+d[i])*conj(u[i]+d[i]))); res[i][b]=lg[i]/bl/a; }
    }
  }
  for(int i=0;i<nk;i++){ double m=0,s=0; for(int b=0;b<NB;b++) m+=res[i][b]; m/=NB; for(int b=0;b<NB;b++) s+=(res[i][b]-m)*(res[i][b]-m); s=sqrt(s/(NB-1)/NB);
    printf("  k=%.6f  L/sqrt(pi eps)=%.5f +- %.5f   diff=%+.5f   diff*sqrt(pi/eta)=%+.4f +- %.4f\n",k[i],m,s,m-k[i],(m-k[i])*sqrt(M_PI/eta),s*sqrt(M_PI/eta)); }
  return 0;
}
