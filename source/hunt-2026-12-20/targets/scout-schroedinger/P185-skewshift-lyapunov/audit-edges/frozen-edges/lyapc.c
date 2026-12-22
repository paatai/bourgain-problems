/* complexified exponent: V=lam*cos(2 pi theta + i tau) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
int main(int c,char**v){
  int p=atoi(v[1]),q=atoi(v[2]); double eps=atof(v[3]), mu=atof(v[4]); long long N=atoll(v[5]); double k=atof(v[6]);
  int nt=c-7; double lam=M_PI*mu*sqrt(q)*eps;
  double *t=malloc(8*nt),*S=calloc(nt,8); double complex *u=malloc(16*nt),*d=malloc(16*nt);
  for(int i=0;i<nt;i++){t[i]=atof(v[7+i]);u[i]=1;d[i]=sqrt(eps);}
  long double th=0.7654321L, om=0.1234567L, al=(long double)p/q+eps;
  for(long long n=0;n<N;n++){
    double C=cos(2*M_PI*(double)th),Sn=sin(2*M_PI*(double)th);
    for(int i=0;i<nt;i++){ double complex V=lam*(C*cosh(t[i])-I*Sn*sinh(t[i])); d[i]+=(V+M_PI*eps*k*k)*u[i]; u[i]+=d[i];
      if((n&63)==63){double m=cabs(u[i])+cabs(d[i])/sqrt(eps); S[i]+=log(m); u[i]/=m; d[i]/=m;}}
    th+=om; th-=floorl(th); om+=al; om-=floorl(om);
  }
  for(int i=0;i<nt;i++) printf("k=%.2f tau=%.2f L/sqrt(pi eps)=%.4f\n",k,t[i],S[i]/N/sqrt(M_PI*eps));
  return 0;}
