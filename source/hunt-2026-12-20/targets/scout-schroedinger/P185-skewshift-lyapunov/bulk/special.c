/* special couplings: alpha = p/q + eps, lambda = A sqrt(q eps), A fixed.
   Lyapunov exponent at random fixed energies |E| <= Emax with dist(2 q theta/pi, Z) >= rho, compared with L_*(E).
   Phases are exact integers mod 2^64. Floating point, no proof. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
static double rnd(void){ return (rand()+0.5)/(RAND_MAX+1.0); }
static uint64_t R64(void){ uint64_t r=0; for(int i=0;i<5;i++) r=(r<<15)^(uint64_t)(rand()&0x7fff); return r; }
int main(int argc,char**argv){
  int p=atoi(argv[1]), q=atoi(argv[2]); double eps=atof(argv[3]), A=atof(argv[4]); double cells=atof(argv[5]); int K=atoi(argv[6]);
  double rho=atof(argv[7]), Emax=atof(argv[8]); srand(atoi(argv[9]));
  long double al=(long double)p/q+(long double)eps; uint64_t a64=(uint64_t)(al*18446744073709551616.0L);
  double lam=A*sqrt(q*eps), ell=1/(q*eps); long n=(long)(cells*ell);
  static double C[65536]; for(int i=0;i<65536;i++) C[i]=0;
  double mn=1e9,mx=-1e9,av=0; 
  for(int k=0;k<K;k++){
    double th,d; do{ th=M_PI*rnd(); d=2*q*th/M_PI; d=fabs(d-floor(d+0.5)); }while(d<rho||fabs(2*cos(th))>Emax);
    double E=2*cos(th), P=lam*lam/(4*(4-E*E)), s=A/(2*sin(th));
    uint64_t X=R64(),Y=R64(); double a=1,b=0.3,S=0;
    for(long j=0;j<n;j++){
      double V=lam*cos(2*M_PI*5.421010862427522e-20*(double)Y); double c=(E-V)*a-b; b=a; a=c; Y+=X; X+=a64;
      if((j&63)==63){ double r=fabs(a)+fabs(b); S+=log(r); a/=r; b/=r; }
    }
    double r=S/n/P; if(r<mn)mn=r; if(r>mx)mx=r; av+=r;
    if(argc>10) printf("  E=%.5f s=%.3f L/L_*=%.3f\n",E,s,r);
  }
  printf("p/q=%d/%d eps=%g A=%g lam=%.4g cells=%g energies=%d rho=%g |E|<=%g s in [%.2f,%.2f]: L/L_* min %.3f mean %.3f max %.3f; model: 1-O(1/s^2), Avila-Bochi mean 1\n",p,q,eps,A,lam,cells,K,rho,Emax,A/2,A/2/sqrt(1-Emax*Emax/4),mn,av/K,mx); fflush(stdout);
}
