/* average of L(E) over random energies in a window; share of energies with L at least half of the leading term */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
static double rnd(void){ return (rand()+0.5)/(RAND_MAX+1.0); }
int main(int argc,char**argv){
  double alpha=atof(argv[1]), lam=atof(argv[2]), E1=atof(argv[3]), E2=atof(argv[4]); long n=atol(argv[5]); int K=atoi(argv[6]);
  srand(12345); double s1=0,s2=0,p=0; int cnt=0,cnt2=0; double mn=1e9,mx=-1e9;
  for(int k=0;k<K;k++){
    double E=E1+(E2-E1)*rnd(); long double X=rnd(),Y=rnd(); double a=1,b=0.3,s=0;
    for(long j=0;j<n;j++){
      double V=lam*cos(2*M_PI*(double)Y); double c=(E-V)*a-b; b=a; a=c;
      Y+=X; if(Y>=1) Y-=1; X+=alpha; if(X>=1) X-=1;
      if((j&63)==63){ double r=fabs(a)+fabs(b); s+=log(r); a/=r; b/=r; }
    }
    double L=s/n, P=lam*lam/(4*(4-E*E)); s1+=L; s2+=L*L; p+=P; if(L>=P/2) cnt++; if(L>=0.9*P&&L<=1.1*P) cnt2++; if(L/P<mn) mn=L/P; if(L/P>mx) mx=L/P;
  }
  printf("alpha=%.6f lam=%g window [%g,%g], n=%ld, %d energies: mean L=%.5e, mean L_*=%.5e, ratio %.3f, min L/L_* %.3f, max %.3f, share L>=L_*/2: %.3f, share within 10%%: %.3f\n",alpha,lam,E1,E2,n,K,s1/K,p/K,s1/p,mn,mx,(double)cnt/K,(double)cnt2/K);
}
