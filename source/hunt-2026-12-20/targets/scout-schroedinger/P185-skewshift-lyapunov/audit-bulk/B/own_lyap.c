/* Own check of Theorem D (P185). Referee B, 22 December 2026. Floating point, not a proof.
   Computes ell*LL(tau), ell = 1/(q eps), LL(tau) = Lyapunov exponent of the cocycle with potential
   lambda cos(2 pi theta_n + i tau), theta_n = y+n x+n(n-1)/2 alpha, by iteration of the transfer matrix on a vector.
   Exact phases mod 2^64: alpha, x, y are multiples of 2^-64, the orbit is computed with integers.
   Input lines on stdin:  p q eps A kappa tau cells seed
   Output: p q eps A kappa tau s s^2/4 ell*LL stderr(batch means over 20 batches) ell*LL/(s^2/4) */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static uint64_t st;
static uint64_t rnd64(void){ st+=0x9E3779B97F4A7C15ULL; uint64_t z=st; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31); }
int main(void){
  long p,q,seed; double eps,A,kap,tau,cells;
  while(scanf("%ld %ld %lf %lf %lf %lf %lf %ld",&p,&q,&eps,&A,&kap,&tau,&cells,&seed)==8){
    st=(uint64_t)seed*1000003ULL+17;
    long double al=(long double)p/q+(long double)eps;
    uint64_t a=(uint64_t)(al*18446744073709551616.0L);
    double lam=A*sqrt(q*eps), s=A/(2*sin(kap)), ell=1/(q*eps), E=2*cos(kap), c=2*M_PI/18446744073709551616.0;
    double ep=0.5*lam*exp(-tau), em=0.5*lam*exp(tau);
    long N=(long)(cells*ell), NB=20, L=N/NB/64; double sum=0,sq=0;
    uint64_t X=rnd64(),Y=rnd64(); cd u=1,v=0.3;
    for(int b=-1;b<NB;b++){           /* batch -1: transient */
      double S=0; long LL=b<0?L/4:L;
      for(long k=0;k<LL;k++){
        cd w=cexp(I*c*(double)Y), r=cexp(I*c*(double)X), g=cexp(I*c*(double)a);
        for(int j=0;j<64;j++){
          cd V=ep*w+em*conj(w); cd z=(E-V)*u-v; v=u; u=z; w*=r; r*=g;
        }
        Y+=64*X+(uint64_t)(64*63/2)*a; X+=64*a;
        double m=cabs(u)+cabs(v); S+=log(m); u/=m; v/=m;
      }
      if(b>=0){ double t=S/(LL*64.0)*ell; sum+=t; sq+=t*t; }
    }
    double m=sum/NB, se=sqrt((sq/NB-m*m)/(NB-1));
    printf("%ld %ld %.6g %.6g %.10g %.4g %.5f %.5f %.5f %.5f %.5f\n",p,q,eps,A,kap,tau,s,s*s/4,m,se,m/(s*s/4)); fflush(stdout);
  }
  return 0;
}
