/* fixed energy, several random phases: spread of finite-length estimates of L */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double rnd(void){ return (rand()+0.5)/(RAND_MAX+1.0); }
int main(int argc,char**argv){
  double alpha=atof(argv[1]), lam=atof(argv[2]), E=atof(argv[3]); long n=atol(argv[4]); int K=atoi(argv[5]); srand(atoi(argv[6]));
  double P=lam*lam/(4*(4-E*E));
  printf("alpha=%.6f lam=%g E=%g n=%ld L_*=%.4e ratios:",alpha,lam,E,n,P);
  for(int k=0;k<K;k++){
    long double X=rnd(),Y=rnd(); double a=1,b=0.3,s=0;
    for(long j=0;j<n;j++){
      double V=lam*cos(2*M_PI*(double)Y); double c=(E-V)*a-b; b=a; a=c;
      Y+=X; if(Y>=1) Y-=1; X+=alpha; if(X>=1) X-=1;
      if((j&63)==63){ double r=fabs(a)+fabs(b); s+=log(r); a/=r; b/=r; }
    }
    printf(" %.3f",s/n/P); fflush(stdout);
  }
  printf("\n");
}
