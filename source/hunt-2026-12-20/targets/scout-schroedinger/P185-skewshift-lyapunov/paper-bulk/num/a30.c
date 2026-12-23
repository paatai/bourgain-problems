/* Lyapunov exponent for alpha = p/q + eps, lambda = A sqrt(q eps), A = 30 or 40, at given energies E = 2 cos(pi*t).
   Phases are exact integers mod 2^64. Floating point, no proof.
   usage: a30 p q eps A cells seed t1 t2 ...
   output: E, s, l*L, standard error (from blocks of cells), s^2/4, L/L_*  */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static uint64_t R64(void){ uint64_t r=0; for(int i=0;i<5;i++) r=(r<<15)^(uint64_t)(rand()&0x7fff); return r; }
int main(int argc,char**argv){
  int p=atoi(argv[1]), q=atoi(argv[2]); double eps=atof(argv[3]), A=atof(argv[4]); int cells=atoi(argv[5]); srand(atoi(argv[6]));
  long double al=(long double)p/q+(long double)eps; uint64_t a64=(uint64_t)(al*18446744073709551616.0L);
  double lam=A*sqrt(q*eps), ell=1/(q*eps); int B=20; long nb=(long)(cells*ell/B);
  for(int k=7;k<argc;k++){
    double t=atof(argv[k]), th=M_PI*t, E=2*cos(th), s=A/(2*sin(th)), sum=0, sq=0;
    uint64_t X=R64(),Y=R64(); double a=1,b=0.3;
    for(int bl=0;bl<B;bl++){ double S=0;
      for(long j=0;j<nb;j++){
        double V=lam*cos(2*M_PI*5.421010862427522e-20*(double)Y); double c=(E-V)*a-b; b=a; a=c; Y+=X; X+=a64;
        if((j&255)==255){ double r=fabs(a)+fabs(b); S+=log(r); a/=r; b/=r; }
      }
      double v=S/nb*ell; sum+=v; sq+=v*v; }
    double m=sum/B, se=sqrt((sq/B-m*m)/(B-1));
    printf("%d/%d eps=%g A=%g t=%.3f E=%.4f s=%.3f lL=%.3f(%.3f) s2/4=%.3f diff=%.3f ratio=%.4f bound=%.4f\n",p,q,eps,A,t,E,s,m,se,s*s/4,m-s*s/4,m/(s*s/4),34*pow(A,-2.5)); fflush(stdout);
  }
}
