/* Floating point illustration for Section 7 (not a part of the proof): the operator H on l^2({1..M}) with alpha = 1/N and
   lambda = pi*mu/N, that is p/q = 0/1 and eps = eta = 1/N; M = per*N.  For each e the program prints the number of eigenvalues
   below -2 + pi*e/N, divided by M/N = per.  Usage: lattice_second_gap mu N per x y e1 e2 ... */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
int main(int c,char**v){
  double mu=atof(v[1]); long long N=atoll(v[2]); int per=atoi(v[3]);
  double x=atof(v[4]), y=atof(v[5]); double lam=M_PI*mu/N; long long M=per*N;
  int ne=c-6; double *e=malloc(ne*sizeof(double)),*d=malloc(ne*sizeof(double)); long long *cnt=calloc(ne,sizeof(long long));
  for(int i=0;i<ne;i++){e[i]=atof(v[6+i]);d[i]=1;}
  /* L+V - pi e/N : pivots of the LDL^T decomposition; delta_n = d_n - 1 is propagated to avoid cancellation */
  for(int i=0;i<ne;i++) d[i]=1e300; /* delta: pivot = 1+delta ; first pivot = 2+V-E */
  int first=1;
  for(long long n=1;n<=M;n++){
    long long r=(n%(2*N))*((n-1)%(2*N))%(2*N);
    double th=y+fmod(n*x,1.0)+(double)r/(2.0*N);
    double V=lam*cos(2*M_PI*th);
    for(int i=0;i<ne;i++){
      double E=M_PI*e[i]/N, p;
      if(first) p=1+V-E; else p=d[i]/(1+d[i])+V-E;   /* 2+V-E-1/(1+delta) - 1 = delta/(1+delta)+V-E */
      if(1+p<0) cnt[i]++;
      d[i]=p;
    }
    first=0;
  }
  for(int i=0;i<ne;i++) printf("e=%.8g  count/(M/N)=%.4f\n",e[i],(double)cnt[i]/per);
  return 0;}
