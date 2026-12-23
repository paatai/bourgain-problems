/* L(z) for the skew shift, z = E + i t; prints (L(z)-L0(z))/lambda^2 and Re 1/(4(4-z^2)) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
int main(int argc,char**argv){
  double alpha=atof(argv[1]), lam=atof(argv[2]), E=atof(argv[3]); long n=atol(argv[4]);
  for(int k=5;k<argc;k++){
    double B=atof(argv[k]); double t=B*lam*lam; cd z=E+I*t;
    double x=sqrt(3)-1, y=sqrt(7)-2; double s=0; cd m=z;
    long double X=x,Y=y;
    for(long j=-20000;j<n;j++){
      double V=lam*cos(2*M_PI*(double)Y);
      m=z-V-1.0/m;
      if(j>=0) s+=0.5*log(creal(m)*creal(m)+cimag(m)*cimag(m));
      Y+=X; if(Y>=1) Y-=1; X+=alpha; if(X>=1) X-=1;
    }
    cd w=(z+csqrt(z*z-4))/2; if(cabs(w)<1) w=(z-csqrt(z*z-4))/2;
    double L0=log(cabs(w));
    double pred=creal(1.0/(4*(4-z*z)));
    printf("alpha=%.6f lam=%g E=%g B=%g t=%g  L=%.6e L0=%.6e  (L-L0)/lam^2=%.5f  pred=%.5f ratio=%.3f\n",alpha,lam,E,B,t,s/n,L0,(s/n-L0)/(lam*lam),pred,(s/n-L0)/(lam*lam)/pred);
  }
}
