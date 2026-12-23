/* Audit of Theorem C: alpha=0, energies E of size lambda (two first-order resonances meet at E=0, x=1/2).
   V(n)=lambda cos(2 pi(y+nx)), mean of L over (x,y); only |x-1/2|<=3 lambda contributes for |E|<=10 lambda (first-order gaps lie at |E|=2 sin(pi|x-1/2|)+O(lambda)).
   usage: own_zero_center lambda n samples seed ; prints mean(L)/L_*(E) for E/lambda in a list */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t rng;
static uint64_t next(void){ rng+=0x9E3779B97F4A7C15ULL; uint64_t z=rng; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
#define K 16
int main(int c,char**v){
  double lam=atof(v[1]); long n=(long)atof(v[2]); int R=atoi(v[3]); rng=strtoull(v[4],0,10);
  double e[K]={0,.02,.05,.1,.15,.2,.3,.4,.5,.7,1,1.5,2,3,5,8},E[K],tot[K]={0},sq[K]={0};
  for(int i=0;i<K;i++) E[i]=e[i]*lam;
  const double sc=2*M_PI/18446744073709551616.0;
  for(int r=0;r<R;r++){
    double u=(next()>>11)/9007199254740992.0, x=0.5+3*lam*(2*(r+u)/R-1);
    uint64_t X=(uint64_t)(x*18446744073709551616.0),th=next(); double a[K],b[K],s[K]; for(int i=0;i<K;i++){a[i]=1;b[i]=0.3;s[i]=0;}
    for(long j=0;j<n;j++){ double V=lam*cos(sc*(double)(int64_t)th); th+=X;
      for(int i=0;i<K;i++){ double t=(E[i]-V)*a[i]-b[i]; b[i]=a[i]; a[i]=t; }
      if((j&1023)==1023) for(int i=0;i<K;i++){ double m=fabs(a[i])+fabs(b[i]); if(m>1e60){a[i]/=m;b[i]/=m;s[i]+=log(m);} } }
    for(int i=0;i<K;i++){ double L=(s[i]+0.5*log((a[i]*a[i]+b[i]*b[i])/1.09))/n; tot[i]+=L; sq[i]+=L*L; }
  }
  printf("alpha=0 lambda=%g n=%g samples=%d\n",lam,(double)n,R);
  for(int i=0;i<K;i++){ double Ls=lam*lam/(4*(4-E[i]*E[i])),m=tot[i]/R; printf("  E/lambda=%5.2f  mean(L)/L_* = %.3f +- %.3f\n",e[i],6*lam*m/Ls,6*lam*sqrt((sq[i]/R-m*m)/R)/Ls); }
  return 0; }
