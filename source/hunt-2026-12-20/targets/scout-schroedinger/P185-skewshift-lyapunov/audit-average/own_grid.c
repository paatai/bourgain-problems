/* Audit of Theorem C: own program for L(E) on a grid of real energies.
   V(n) = lambda cos(2 pi (y + n x + n(n-1)/2 alpha)); phases are integers modulo 2^64, so the
   orbit is exact for the frequency A/2^64.  All energies of the grid use the same orbit.
   usage: own_grid alpha lambda E1 E2 K n runs seed [print]
   output: mean of L/L_* over the grid (one value per run), extreme values, shares.           */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
static uint64_t rng;
static uint64_t next(void){ rng+=0x9E3779B97F4A7C15ULL; uint64_t z=rng; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
static long double getalpha(const char*s){
  if(!strcmp(s,"golden")) return (sqrtl(5.0L)-1)/2;
  if(!strcmp(s,"sqrt2"))  return sqrtl(2.0L)-1;
  if(!strcmp(s,"e"))      return expl(1.0L)-2;
  if(!strcmp(s,"pi"))     return acosl(-1.0L)-3;
  if(!strcmp(s,"cbrt3"))  return cbrtl(3.0L)-1;
  if(!strcmp(s,"zero"))   return 0;
  return strtold(s,0);
}
int main(int c,char**v){
  if(c<9){fprintf(stderr,"args\n");return 1;}
  long double al=getalpha(v[1]); double lam=atof(v[2]),E1=atof(v[3]),E2=atof(v[4]); int K=atoi(v[5]); long n=(long)atof(v[6]); int R=atoi(v[7]); rng=strtoull(v[8],0,10);
  int pr=c>9;
  K=(K+7)/8*8;
  uint64_t A=(uint64_t)roundl(al*18446744073709551616.0L);
  double *E=aligned_alloc(64,K*8),*a=aligned_alloc(64,K*8),*b=aligned_alloc(64,K*8),*s=aligned_alloc(64,K*8),*tot=calloc(K,8);
  for(int i=0;i<K;i++) E[i]=E1+(E2-E1)*(i+0.5)/K;
  const double sc=2*M_PI/18446744073709551616.0;
  double P=0; for(int i=0;i<K;i++) P+=lam*lam/(4*(4-E[i]*E[i])); P/=K;
  double m1=0,m2=0;
  for(int r=0;r<R;r++){
    uint64_t x=next(),th=next();
    for(int i=0;i<K;i++){a[i]=1;b[i]=0.3;s[i]=0;}
    for(long j=0;j<n;j++){
      double V=lam*cos(sc*(double)(int64_t)th); th+=x; x+=A;
      #pragma GCC ivdep
      for(int i=0;i<K;i++){ double t=(E[i]-V)*a[i]-b[i]; b[i]=a[i]; a[i]=t; }
      if((j&1023)==1023) for(int i=0;i<K;i++){ double m=fabs(a[i])+fabs(b[i]); if(m>1e60){a[i]/=m;b[i]/=m;s[i]+=log(m);} }
    }
    double S=0; for(int i=0;i<K;i++){ s[i]+=0.5*log((a[i]*a[i]+b[i]*b[i])/1.09); tot[i]+=s[i]/n; S+=s[i]/n; }
    S/=K; m1+=S/P; m2+=(S/P)*(S/P);
  }
  m1/=R; double sd=R>1?sqrt(fmax(m2/R-m1*m1,0)/(R-1)):0;
  int h=0; double mn=1e9,mx=-1e9; double emn=0,emx=0;
  for(int i=0;i<K;i++){ double q=tot[i]/R/(lam*lam/(4*(4-E[i]*E[i]))); if(q>=0.5)h++; if(q<mn){mn=q;emn=E[i];} if(q>mx){mx=q;emx=E[i];}
    if(pr) printf("%.8f %.6e %.4f\n",E[i],tot[i]/R,q); }
  printf("# alpha=%s lambda=%g I=[%g,%g] |I|/lambda^2=%.3g K=%d n=%.3g runs=%d  mean(L)/mean(L_*)=%.4f +- %.4f  min %.3f (E=%.5f) max %.3f (E=%.5f) share(L>=L_*/2)=%.4f\n",v[1],lam,E1,E2,(E2-E1)/(lam*lam),K,(double)n,R,m1,sd,mn,emn,mx,emx,(double)h/K);
  return 0;
}
