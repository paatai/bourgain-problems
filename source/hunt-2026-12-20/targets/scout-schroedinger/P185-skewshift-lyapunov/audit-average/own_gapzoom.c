/* Audit of Theorem C: zoom on a possible gap inside the band.
   Counts eigenvalues below E for one chain of n sites; in a gap the density N(E) is constant, and by gap labelling N(E) is in Z+alpha Z.
   usage: own_gapzoom alpha lambda E1 E2 K n seed    (alpha: pi | golden | ...)
   prints the longest run of grid energies with the same count, N there, L/L_* there, and the label m with N = m alpha mod 1, |m|<=400 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
static uint64_t rng;
static uint64_t next(void){ rng+=0x9E3779B97F4A7C15ULL; uint64_t z=rng; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
int main(int c,char**v){
  if(c<8) return 1;
  long double al; if(!strcmp(v[1],"pi")) al=acosl(-1.0L)-3; else if(!strcmp(v[1],"golden")) al=(sqrtl(5.0L)-1)/2; else if(!strcmp(v[1],"e")) al=expl(1.0L)-2; else al=strtold(v[1],0);
  double lam=atof(v[2]),E1=atof(v[3]),E2=atof(v[4]); int K=(atoi(v[5])+7)/8*8; long n=(long)atof(v[6]); rng=strtoull(v[7],0,10);
  uint64_t A=(uint64_t)roundl(al*18446744073709551616.0L);
  double *E=aligned_alloc(64,K*8),*a=aligned_alloc(64,K*8),*b=aligned_alloc(64,K*8),*s=aligned_alloc(64,K*8),*q=aligned_alloc(64,K*8);
  double h=(E2-E1)/(K-1); for(int i=0;i<K;i++){E[i]=E1+h*i;a[i]=1;b[i]=0;s[i]=0;q[i]=0;}
  const double sc=2*M_PI/18446744073709551616.0; uint64_t x=next(),th=next();
  for(long j=0;j<n;j++){ double V=lam*cos(sc*(double)(int64_t)th); th+=x; x+=A;
    #pragma GCC ivdep
    for(int i=0;i<K;i++){ double t=(E[i]-V)*a[i]-b[i]; q[i]+=(t*a[i]>0)?1.0:0.0; b[i]=a[i]; a[i]=t; }
    if((j&255)==255) for(int i=0;i<K;i++){ double m=fabs(a[i])+fabs(b[i]); if(m>1e60||m<1e-60){a[i]/=m;b[i]/=m;s[i]+=log(m);} } }
  for(int i=0;i<K;i++) s[i]=(s[i]+0.5*log(a[i]*a[i]+b[i]*b[i]))/n;
  int bi=0,bl=0; for(int i=0,st=0;i<K;i++){ if(i&&fabs(q[i]-q[i-1])>1) st=i; if(i-st>bl){bl=i-st;bi=st;} }
  double Nn=q[bi+bl/2]/n,L=s[bi+bl/2],Ls=lam*lam/(4*(4-E[bi]*E[bi])); long double best=1; int bm=0;
  for(int m=-400;m<=400;m++){ long double f=m*al-floorl(m*al); long double d=fabsl(f-Nn); if(d<best){best=d;bm=m;} }
  printf("alpha=%s lambda=%g n=%.3g seed %s: longest plateau [%.6f,%.6f], length %.3g = %.3g lambda^2, expected number of eigenvalues there without gap %.0f; N=%.9f, label m=%d: |N-(m alpha mod 1)|=%.2Le = %.2Lf/n; L/L_* in the middle %.3f\n",
    v[1],lam,(double)n,v[7],E[bi],E[bi+bl],bl*h,bl*h/lam/lam,n*bl*h/(M_PI*sqrt(4-E[bi]*E[bi])),Nn,bm,best,best*n,L/Ls);
  return 0; }
