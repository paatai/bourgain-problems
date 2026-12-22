/* Own check of Table 1: does l*L - s^2/4 at A = 70 move into the bound 3/(2 sqrt s) of the theorem when eps becomes smaller?
   8 independent orbits (x,y) in SIMD lanes, exact integer phases mod 2^64. Floating point, no proof.
   usage: t1_eps p q eps A t cells_per_lane seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define L 8
typedef double vd __attribute__((vector_size(8*L))); typedef uint64_t vu __attribute__((vector_size(8*L)));
static uint64_t s_=88172645463325252ULL; static uint64_t R(void){ s_^=s_<<13; s_^=s_>>7; s_^=s_<<17; return s_*2685821657736338717ULL; }
int main(int c,char**v){ int p=atoi(v[1]),q=atoi(v[2]); long double eps=strtold(v[3],0); double A=atof(v[4]),t=atof(v[5]); long cells=atol(v[6]); s_+=1000003ULL*atoi(v[7]); for(int i=0;i<20;i++)R();
  long double al=(long double)p/q+eps; uint64_t a64=(uint64_t)(al*18446744073709551616.0L); double e=(double)eps, lam=A*sqrt(q*e), ell=1/(q*e), E=2*cos(M_PI*t), s=A/(2*sin(M_PI*t));
  vu X,Y,AA; vd a,b; for(int i=0;i<L;i++){X[i]=R();Y[i]=R();AA[i]=a64;a[i]=1;b[i]=0.3;}
  /* sin(pi u) for |u|<=1/2, Taylor to u^21 */ double co[11]; { double f=M_PI; for(int k=0;k<11;k++){ co[k]=f; f*=-M_PI*M_PI/((2.0*k+2)*(2.0*k+3)); } }
  const vu one=(vu){}+0x3FF0000000000000ULL; long nb=(long)(cells*ell/256); int B=5; double S[L]={0}, sb[5*L]; 
  for(int bl=0;bl<B;bl++){ double G[L]={0}; long nn=nb/B; for(long j=0;j<nn;j++){ for(int k=0;k<256;k++){ vu m=(Y>>12)|one; vd u=(vd)m-1.5; vd w=u*u; vd r=co[10]*w+co[9]; for(int d=8;d>=0;d--) r=r*w+co[d]; r=r*u; /* sin(pi(y-1/2)) ; cos(2 pi y) = 2 sin^2(pi(y-1/2)) - 1 */
          vd V=lam*(2.0*r*r-1.0); vd cc=(E-V)*a-b; b=a; a=cc; Y+=X; X+=AA; }
        for(int i=0;i<L;i++){ double r=fabs(a[i])+fabs(b[i]); G[i]+=log(r); a[i]/=r; b[i]/=r; } }
    for(int i=0;i<L;i++){ sb[bl*L+i]=G[i]/(nn*256.0)*ell; } }
  double m=0,sq=0; int n=B*L; for(int i=0;i<n;i++){m+=sb[i];sq+=sb[i]*sb[i];} m/=n; double se=sqrt((sq/n-m*m)/(n-1)); (void)S;
  printf("%d/%d eps=%.6Le A=%g t=%.2f s=%.3f cells=%ld | lL=%.3f (%.3f) s^2/4=%.3f diff=%+.3f bound 3/(2 sqrt s)=%.3f\n",p,q,eps,A,t,s,cells*L,m,se,s*s/4,m-s*s/4,1.5/sqrt(s)); return 0; }
