/* Lyapunov exponent of H at E=-2-pi*eps*k^2, alpha=p/q+eps, lambda=pi*mu*sqrt(q)*eps; prints L/sqrt(pi eps) for several k.
   L+V-E: psi(n+1)=(2+V(n)+pi eps k^2)psi(n)-psi(n-1); u=psi(n), d=psi(n+1)-psi(n) */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){
  int p=atoi(v[1]),q=atoi(v[2]); double eps=atof(v[3]), mu=atof(v[4]); long long N=atoll(v[5]); double x=atof(v[6]),y=atof(v[7]);
  int nk=c-8; double lam=M_PI*mu*sqrt(q)*eps;
  double *k=malloc(8*nk),*u=malloc(8*nk),*d=malloc(8*nk),*S=calloc(nk,8);
  for(int i=0;i<nk;i++){k[i]=atof(v[8+i]);u[i]=1;d[i]=sqrt(eps);}
  long double al_e=eps; 
  long double th=y, om=x; /* theta_n = y+nx+n(n-1)/2 alpha ; omega_n = x+n alpha */
  long long qn=0; /* n mod q for rational part */
  for(long long n=0;n<N;n++){
    double V=lam*cos(2*M_PI*(double)th);
    for(int i=0;i<nk;i++){ d[i]+=(V+M_PI*eps*k[i]*k[i])*u[i]; u[i]+=d[i];
      if((n&63)==63){double m=fabs(u[i])+fabs(d[i])/sqrt(eps); S[i]+=log(m); u[i]/=m; d[i]/=m;}}
    th+=om; th-=floorl(th); 
    om+=al_e+(long double)p/q; om-=floorl(om);
  }
  for(int i=0;i<nk;i++) printf("k=%.3f  L/sqrt(pi eps)=%.4f   ratio %.4f\n",k[i],S[i]/N/sqrt(M_PI*eps),S[i]/N/sqrt(M_PI*eps)/k[i]);
  return 0;}
