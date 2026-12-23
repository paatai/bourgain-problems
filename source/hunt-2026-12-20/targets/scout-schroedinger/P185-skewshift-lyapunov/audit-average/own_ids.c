/* Audit of Theorem C: density of states at small scales, gaps, and L on both sides of the dichotomy.
   One chain of n sites (Dirichlet), exact orbit modulo 2^64.  For every grid energy E:
   N(E) = number of eigenvalues below E (Sturm count: psi(j+1)/psi(j) > 0) and the finite-length exponent.
   A cell (E_i,E_{i+1}) with at most one eigenvalue is called a gap cell (the mean number is given in the output).
   usage: own_ids alpha lambda E1 E2 K n seed                                                             */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
static uint64_t rng;
static uint64_t next(void){ rng+=0x9E3779B97F4A7C15ULL; uint64_t z=rng; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
static long double getalpha(const char*s){
  if(!strcmp(s,"golden")) return (sqrtl(5.0L)-1)/2;
  if(!strcmp(s,"sqrt2"))  return sqrtl(2.0L)-1;
  if(!strcmp(s,"e"))      return expl(1.0L)-2;
  if(!strcmp(s,"pi"))     return acosl(-1.0L)-3;
  if(!strcmp(s,"cbrt3"))  return cbrtl(3.0L)-1;
  return strtold(s,0);
}
static double N0(double E){ return 1-acos(E/2)/M_PI; }
int main(int c,char**v){
  if(c<8){fprintf(stderr,"args\n");return 1;}
  long double al=getalpha(v[1]); double lam=atof(v[2]),E1=atof(v[3]),E2=atof(v[4]); int K=(atoi(v[5])+7)/8*8; long n=(long)atof(v[6]); rng=strtoull(v[7],0,10);
  uint64_t A=(uint64_t)roundl(al*18446744073709551616.0L);
  double *E=aligned_alloc(64,K*8),*a=aligned_alloc(64,K*8),*b=aligned_alloc(64,K*8),*s=aligned_alloc(64,K*8),*q=aligned_alloc(64,K*8);
  double h=(E2-E1)/(K-1);
  for(int i=0;i<K;i++){E[i]=E1+h*i;a[i]=1;b[i]=0;s[i]=0;q[i]=0;}
  const double sc=2*M_PI/18446744073709551616.0;
  uint64_t x=next(),th=next();
  for(long j=0;j<n;j++){
    double V=lam*cos(sc*(double)(int64_t)th); th+=x; x+=A;
    #pragma GCC ivdep
    for(int i=0;i<K;i++){ double t=(E[i]-V)*a[i]-b[i]; q[i]+=(t*a[i]>0)?1.0:0.0; b[i]=a[i]; a[i]=t; }
    if((j&255)==255) for(int i=0;i<K;i++){ double m=fabs(a[i])+fabs(b[i]); if(m>1e60||m<1e-60){a[i]/=m;b[i]/=m;s[i]+=log(m);} }
  }
  for(int i=0;i<K;i++) s[i]=(s[i]+0.5*log(a[i]*a[i]+b[i]*b[i]))/n;
  int g=0,run=0,best=0,ng=0; double Lg=0,Ls=0,ebest=0,Ps=0,Pg=0,pos=0; int ns=0;
  for(int i=0;i+1<K;i++){
    double d=q[i+1]-q[i],Lm=(s[i]+s[i+1])/2,P=lam*lam/(4*(4-E[i]*E[i]));
    if(d<=1){ g++; Lg+=Lm; Pg+=P; if(run==0) ng++; run++; if(run>best){best=run;ebest=E[i];} } else { run=0; Ls+=Lm; Ps+=P; ns++; if(Lm>=P/2) pos++; }
  }
  printf("# alpha=%s lambda=%g I=[%g,%g] cells=%d (length %.3g = %.3g lambda^2, about %.0f eigenvalues each) n=%.3g\n",v[1],lam,E1,E2,K-1,h,h/(lam*lam),n*(N0(E2)-N0(E1))/(K-1),(double)n);
  printf("  gap cells: share of length %.4f in %d groups, longest %.3g = %.3g lambda^2 near E=%.5f\n",(double)g/(K-1),ng,best*h,best*h/(lam*lam),ebest);
  printf("  mean L/L_* on all cells %.4f; on cells with spectrum %.4f; on gap cells %.4f; share of cells with spectrum and L>=L_*/2: %.4f\n",(Lg+Ls)/(Pg+Ps),ns?Ls/Ps:0,g?Lg/Pg:0,ns?pos/ns:0);
  printf("  N(J)/N_0(J), minimum and maximum over windows J of length w:");
  for(double B=0.25;B<=64;B*=4){ int w=(int)(B*lam*lam/h+0.5); if(w<1||w>K/2) continue; double mn=1e9,mx=0; for(int i=0;i+w<K;i++){ double r=(q[i+w]-q[i])/n/(N0(E[i+w])-N0(E[i])); if(r<mn)mn=r; if(r>mx)mx=r; } printf("  w=%gl^2: %.3f..%.3f",B,mn,mx); }
  printf("\n");
  return 0;
}
