/* Lemma 5.2: N_lambda(E)-N_0(E) in units of eta/q, by Sturm's count of sign changes.
   stdin lines: p q eta A kappaindex_h varrho cells seed ;  kappa = pi (h+varrho)/q.  Phases are exact integers mod 2^64. */
#include <stdio.h>
#include <stdint.h>
#include <stdlib.h>
#include <math.h>
typedef unsigned __int128 u128;
static uint64_t rng(uint64_t *s){uint64_t z=(*s+=0x9E3779B97F4A7C15ULL);z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL;z=(z^(z>>27))*0x94D049BB133111EBULL;return z^(z>>31);}
int main(void){
  long p,q,cells;long h;double eta,A,vr;unsigned long seed;
  printf("      p      q     eta    A  varrho    s    cells  (N_lam-N_0)*q/eta   (N_lam-N_0)\n");
  while(scanf("%ld %ld %lf %lf %ld %lf %ld %lu",&p,&q,&eta,&A,&h,&vr,&cells,&seed)==8){
    double eps=eta/((double)q*q);
    uint64_t a=(uint64_t)(((u128)p<<64)/q)+(uint64_t)(eps*18446744073709551616.0);
    uint64_t s=seed,x=rng(&s),y=rng(&s);
    double kap=M_PI*(h+vr)/q,E=2*cos(kap),lam=A*sqrt(q*eps);
    uint64_t th=y,om=x;            /* theta_0=y, theta_{n+1}-theta_n = x+n a */
    double c=2*M_PI/18446744073709551616.0;
    double u0=0,u1=1;              /* psi(0),psi(1) */
    uint64_t n=(uint64_t)(cells*(double)q/eta);long ch=0;
    th+=om;om+=a;                  /* theta_1 */
    for(uint64_t k=1;k<=n;k++){
      double u2=(E-lam*cos(c*(double)th))*u1-u0;
      if((u2<0)!=(u1<0))ch++;
      u0=u1;u1=u2;th+=om;om+=a;
      if((k&255)==0){double m=fabs(u0)+fabs(u1);if(m>1e100||m<1e-100){u0/=m;u1/=m;}}
    }
    double d=-( (double)ch/(double)n-kap/M_PI );
    printf("%7ld %6ld %.1e %4.1f %6.3f %6.3f %6ld   %9.4f          %.3e\n",p,q,eta,A,vr,A/(2*sin(kap)),cells,d*q/eta,d);fflush(stdout);
  }
}
