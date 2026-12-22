/* Audit of Theorem C: what the average law does NOT see.
   alpha = p/q (or 0): exponent averaged over random (x,y), V(n)=lambda cos(2 pi(y+nx+n(n-1)/2 p/q)).
   For alpha=0 and almost every x the operator is an almost Mathieu operator with exponent 0 on its spectrum (lambda<2).
   usage: own_zero p q lambda E1 E2 K n samples seed
   output per energy (if K<=16): mean of L over (x,y) divided by Ls, share of samples with L > 0.2 Ls (Ls = lambda^2/(4(4-E^2)))   */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t rng;
static uint64_t next(void){ rng+=0x9E3779B97F4A7C15ULL; uint64_t z=rng; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
int main(int c,char**v){
  if(c<10) return 1;
  long p=atol(v[1]),q=atol(v[2]); double lam=atof(v[3]),E1=atof(v[4]),E2=atof(v[5]); int K=atoi(v[6]); long n=(long)atof(v[7]); int R=atoi(v[8]); rng=strtoull(v[9],0,10);
  K=(K+7)/8*8; uint64_t A=(uint64_t)((((unsigned __int128)p)<<64)/q);
  double *E=aligned_alloc(64,K*8),*a=aligned_alloc(64,K*8),*b=aligned_alloc(64,K*8),*s=aligned_alloc(64,K*8),*tot=calloc(K,8),*sq=calloc(K,8); int*cnt=calloc(K,sizeof(int));
  for(int i=0;i<K;i++) E[i]=E1+(E2-E1)*(i+0.5)/K;
  const double sc=2*M_PI/18446744073709551616.0;
  double vs=0;
  for(int r=0;r<R;r++){
    uint64_t x=next(),th=next();
    for(int i=0;i<K;i++){a[i]=1;b[i]=0.3;s[i]=0;}
    for(long j=0;j<n;j++){
      double V=lam*cos(sc*(double)(int64_t)th); th+=x; x+=A;
      #pragma GCC ivdep
      for(int i=0;i<K;i++){ double t=(E[i]-V)*a[i]-b[i]; b[i]=a[i]; a[i]=t; }
      if((j&1023)==1023) for(int i=0;i<K;i++){ double m=fabs(a[i])+fabs(b[i]); if(m>1e60){a[i]/=m;b[i]/=m;s[i]+=log(m);} }
    }
    double S=0,P=0;
    for(int i=0;i<K;i++){ s[i]+=0.5*log((a[i]*a[i]+b[i]*b[i])/1.09); double L=s[i]/n,Ls=lam*lam/(4*(4-E[i]*E[i])); tot[i]+=L; sq[i]+=L*L; S+=L; P+=Ls; if(L>Ls/5) cnt[i]++; }
    vs+=(S/P)*(S/P);
  }
  double S=0,P=0,sh=0;
  for(int i=0;i<K;i++){ double Ls=lam*lam/(4*(4-E[i]*E[i])),m=tot[i]/R; S+=m; P+=Ls; sh+=(double)cnt[i]/R/K;
    if(K<=16) printf("  E=%.5f  mean(L)/L_*=%.3f +- %.3f  share of (x,y) with L>L_*/5: %.3f\n",E[i],m/Ls,sqrt((sq[i]/R-m*m)/R)/Ls,(double)cnt[i]/R); }
  printf("# alpha=%ld/%ld lambda=%g I=[%g,%g] |I|/lambda^2=%.3g K=%d n=%g samples=%d: mean(L)/mean(L_*)=%.4f +- %.4f, mean share of (x,y) with L>L_*/5: %.3f\n",p,q,lam,E1,E2,(E2-E1)/(lam*lam),K,(double)n,R,S/P,sqrt(fmax(vs/R-(S/P)*(S/P),0)/R),sh);
  return 0;
}
