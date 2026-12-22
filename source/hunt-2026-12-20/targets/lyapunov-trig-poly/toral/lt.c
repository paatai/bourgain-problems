// Lyapunov exponent over a toral automorphism; exact orbit on (Z/p)^2, p = 2^61-1.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
typedef unsigned __int128 u128; typedef uint64_t u64;
static const u64 P=(1ULL<<61)-1;
static inline u64 mulsmall(u64 a,long k){ if(k<0) return (P-mulsmall(a,-k))%P; u128 t=(u128)a*(u64)k; u64 r=(u64)(t&P)+(u64)(t>>61); if(r>=P) r-=P; return r; }
static inline u64 add(u64 a,u64 b){ u64 r=a+b; if(r>=P) r-=P; return r; }
int main(int c,char**v){
  // args: a b c d  steps  Emin Emax nE  lambda  nharm  (k1 k2 coef)*   V = lambda*sum coef*cos(2 pi k.x)
  long A[4]; for(int i=0;i<4;i++)A[i]=atol(v[1+i]);
  long n=atol(v[5]); double E0=atof(v[6]),E1=atof(v[7]); int nE=atoi(v[8]); double lam=atof(v[9]); int nh=atoi(v[10]);
  long k1[32],k2[32]; double co[32]; for(int i=0;i<nh;i++){k1[i]=atol(v[11+3*i]);k2[i]=atol(v[12+3*i]);co[i]=atof(v[13+3*i]);}
  double *a=malloc(nE*sizeof(double)),*b=malloc(nE*sizeof(double)),*S=calloc(nE,sizeof(double));
  for(int j=0;j<nE;j++){a[j]=1;b[j]=0.3;}
  u64 x=1234567890123456789ULL%P,y=987654321987654321ULL%P;
  for(long i=0;i<n;i++){
    double V=0; for(int h=0;h<nh;h++){ u64 t=add(mulsmall(x,k1[h]),mulsmall(y,k2[h])); V+=co[h]*cos(2*M_PI*((double)t/(double)P)); }
    V*=lam;
    for(int j=0;j<nE;j++){ double E=nE>1?E0+(E1-E0)*j/(nE-1):E0; double z=(E-V)*a[j]-b[j]; b[j]=a[j]; a[j]=z; }
    if((i&15)==15) for(int j=0;j<nE;j++){ double r=fabs(a[j])+fabs(b[j]); S[j]+=log(r); a[j]/=r; b[j]/=r; }
    u64 nx=add(mulsmall(x,A[0]),mulsmall(y,A[1])), ny=add(mulsmall(x,A[2]),mulsmall(y,A[3])); x=nx;y=ny;
  }
  for(int j=0;j<nE;j++){ double E=nE>1?E0+(E1-E0)*j/(nE-1):E0; printf("%.6f %.6f\n",E,S[j]/n); }
  return 0; }
