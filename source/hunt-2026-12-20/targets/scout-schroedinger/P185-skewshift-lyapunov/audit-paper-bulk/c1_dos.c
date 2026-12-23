/* Corollary 16, own test (floating point, evidence only).
   Quantity: D(E,t) = Im G(E+it) averaged over an orbit = pi (P_t * dN_lambda)(E) = m(t)/t,
   divided by the same number for lambda = 0, Im 1/sqrt(z^2-4)-type value 1/|..|, computed exactly.
   The corollary says: for t >= C lambda^2 log^4(1/lambda) this quotient lies between two positive constants,
   if alpha satisfies (1.3). Negative control: alpha = 1/3 + 1e-10, 0 + 1e-10 (a long gap of size lambda/sqrt q).
   Phases: exact integers modulo 2^64.   usage: c1_dos alpha_name lambda nE N seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <stdint.h>
#include <string.h>
typedef double complex C;
static uint64_t s_; static double rnd(void){ s_^=s_<<13; s_^=s_>>7; s_^=s_<<17; return (s_>>11)*0x1.0p-53; }
static uint64_t rnd64(void){ rnd(); uint64_t a=s_; rnd(); return a^(s_<<1); }
int main(int argc,char**argv){
  const char*nm=argv[1]; double lam=atof(argv[2]); int nE=atoi(argv[3]); long N=atol(argv[4]); s_=88172645463325252ULL+1000003ULL*atoi(argv[5]);
  double Elo=argc>6?atof(argv[6]):-1.6, Ehi=argc>7?atof(argv[7]):1.6;
  long double al;
  if(!strcmp(nm,"gold")) al=(sqrtl(5)-1)/2; else if(!strcmp(nm,"sqrt2")) al=sqrtl(2)-1; else if(!strcmp(nm,"e")) al=expl(1)-2;
  else if(!strcmp(nm,"cub3")) al=cbrtl(3)-1; else if(!strcmp(nm,"third")) al=1.0L/3+1e-10L; else if(!strcmp(nm,"zero")) al=1e-10L; else return 1;
  uint64_t A=(uint64_t)(al*18446744073709551616.0L);
  double k[5]={0.25,1,4,16,64}; double mn[5],mx[5],sum[5]; for(int i=0;i<5;i++){mn[i]=1e9;mx[i]=-1e9;sum[i]=0;}
  long B=1<<15, W=(long)(40/(0.25*lam*lam)); if(W>B*8) W=B*8;
  double *V=malloc((N+2*W+2)*sizeof(double)); C *gp=malloc((N+2*W+2)*sizeof(C));
  double argmin[5]={0};
  for(int e=0;e<nE;e++){
    double E=Elo+(Ehi-Elo)*(e+rnd())/nE; uint64_t x=rnd64(),y=rnd64(); long T=N+2*W;
    uint64_t th=y, inc=x; for(long n=0;n<T;n++){ V[n]=lam*cos(2*M_PI*(double)(int64_t)th*0x1.0p-64); th+=inc; inc+=A; }
    for(int i=0;i<5;i++){ double t=k[i]*lam*lam; C z=E+I*t; C g=0; 
      for(long n=T-1;n>=0;n--){ g=1/(V[n]-z-g); gp[n]=g; }
      C gm=0; double S=0; long cnt=0;
      for(long n=0;n<T-1;n++){ if(n>=W&&n<W+N){ S+=cimag(1/(V[n]-z-gm-gp[n+1])); cnt++; } gm=1/(V[n]-z-gm); }
      C w=csqrt(z*z-4); double f0=fabs(cimag(1/w)); double r=S/cnt/f0; sum[i]+=r; if(r<mn[i]){mn[i]=r;argmin[i]=E;} if(r>mx[i])mx[i]=r; }
  }
  printf("%-6s lam=%.3f |",nm,lam); for(int i=0;i<5;i++) printf(" t=%.2fl^2: min %.3f (E=%.3f) max %.3f mean %.3f |",k[i],mn[i],argmin[i],mx[i],sum[i]/nE); printf("\n"); return 0; }
