#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
/* L(tau): V=lambda cos(2pi theta_n + i tau), theta_n=y+n x+n(n-1)/2 alpha ; energy E ; vector iteration */
int main(int c,char**v){
  double p=atof(v[1]),q=atof(v[2]),eps=atof(v[3]),A=atof(v[4]),E=atof(v[5]); double cells=atof(v[6]); double t0=atof(v[7]),t1=atof(v[8]); int nt=atoi(v[9]);
  double alpha=p/q+eps, lam=A*sqrt(q*eps); long N=(long)(cells/(q*eps));
  double kap=acos(E/2), s=A/(2*sin(kap));
  printf("# alpha=%.10g lam=%.6g E=%g s=%.4f s^2/4=%.4f cells=%g  2q*kappa/pi mod 1=%.3f\n",alpha,lam,E,s,s*s/4,cells,fmod(2*q*kap/M_PI,1.0));
  for(int it=0;it<=nt;it++){
    double tau=t0+(t1-t0)*it/nt; long double y=0.1234567L,x=0.7654321L; double S=0; cd a=1,b=0.3;
    cd w=cexp(I*2*M_PI*(double)y), r=cexp(I*2*M_PI*(double)x), g=cexp(I*2*M_PI*alpha);
    double ep=exp(-tau),em=exp(tau);
    long double X=x,Y=y;
    for(long n=0;n<N;n++){
      cd V=0.5*lam*(ep*w+em*conj(w));
      cd z=(E-V)*a-b; b=a; a=z;
      w*=r; r*=g;
      Y+=X; X+=alpha; 
      if((n&63)==63){ double m=cabs(a)+cabs(b); S+=log(m); a/=m; b/=m;
        if((n&4095)==4095){ Y-=floorl(Y); X-=floorl(X); w=cexp(I*2*M_PI*(double)Y); r=cexp(I*2*M_PI*(double)X);} }
    }
    S+=log(cabs(a)+cabs(b));
    printf("%.4f %.5f\n",tau,S/cells);
  }
  return 0;
}
