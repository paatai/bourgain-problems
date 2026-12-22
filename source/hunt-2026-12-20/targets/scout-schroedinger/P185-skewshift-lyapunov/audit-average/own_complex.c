/* Audit of Theorem C, part 4: own program for L(E+it), several t at once.
   Uses the forward ratio m = psi(n+1)/psi(n): m -> z - V - 1/m, |m| > 1 on average.
   usage: own_complex alpha lambda E n runs seed B1 B2 ...      (t = B lambda^2)
   output: (L(z)-L0(z))/lambda^2 with standard error over the runs, Re 1/(4(4-z^2)), 1/(4(4-E^2)),
   and the error divided by lambda^3/sqrt(t) (the shape of the error in part 4 without logs).   */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#include <string.h>
#include <complex.h>
typedef double complex cd;
static uint64_t rng;
static uint64_t next(void){ rng+=0x9E3779B97F4A7C15ULL; uint64_t z=rng; z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31);}
static long double getalpha(const char*s){
  if(!strcmp(s,"golden")) return (sqrtl(5.0L)-1)/2;
  if(!strcmp(s,"sqrt2"))  return sqrtl(2.0L)-1;
  if(!strcmp(s,"e"))      return expl(1.0L)-2;
  if(!strcmp(s,"pi"))     return acosl(-1.0L)-3;
  if(!strcmp(s,"cbrt3"))  return cbrtl(3.0L)-1;
  if(!strcmp(s,"zero"))   return 0;
  return strtold(s,0);
}
#define MB 16
int main(int c,char**v){
  if(c<8){fprintf(stderr,"args\n");return 1;}
  long double al=getalpha(v[1]); double lam=atof(v[2]),E=atof(v[3]); long n=(long)atof(v[4]); int R=atoi(v[5]); rng=strtoull(v[6],0,10);
  int nb=c-7; if(nb>MB) nb=MB; double B[MB],t[MB],zi[MB],s1[MB]={0},s2[MB]={0};
  for(int i=0;i<nb;i++){B[i]=atof(v[7+i]); t[i]=B[i]*lam*lam; zi[i]=t[i];}
  uint64_t A=(uint64_t)roundl(al*18446744073709551616.0L);
  const double sc=2*M_PI/18446744073709551616.0;
  double tmin=1e9; for(int i=0;i<nb;i++) if(t[i]<tmin) tmin=t[i];
  long burn=(long)(60/tmin);
  for(int r=0;r<R;r++){
    uint64_t x=next(),th=next(); double mr[MB],mi[MB],pr[MB],s[MB];
    for(int i=0;i<nb;i++){ mr[i]=E; mi[i]=t[i]+0.5; s[i]=0; pr[i]=1; }
    for(long j=-burn;j<n;j++){
      double V=lam*cos(sc*(double)(int64_t)th); th+=x; x+=A;
      for(int i=0;i<nb;i++){ double d=1.0/(mr[i]*mr[i]+mi[i]*mi[i]); double a=E-V-mr[i]*d, b=zi[i]+mi[i]*d; mr[i]=a; mi[i]=b; pr[i]*=a*a+b*b; }
      if((j&63)==0){ if(j>=0) for(int i=0;i<nb;i++) s[i]+=0.5*log(pr[i]); for(int i=0;i<nb;i++) pr[i]=1; }
    }
    for(int i=0;i<nb;i++){ s[i]+=0.5*log(pr[i]);
      cd z=E+I*t[i]; cd w=(z+csqrt(z*z-4))/2; if(cabs(w)<1) w=(z-csqrt(z*z-4))/2; double L0=log(cabs(w));
      double q=(s[i]/n-L0)/(lam*lam); s1[i]+=q; s2[i]+=q*q; }
  }
  printf("# alpha=%s lambda=%g E=%g n=%.3g runs=%d   1/(4(4-E^2))=%.5f\n",v[1],lam,E,(double)n,R,1/(4*(4-E*E)));
  for(int i=0;i<nb;i++){ double m=s1[i]/R,sd=R>1?sqrt(fmax(s2[i]/R-m*m,0)/(R-1)):0; cd z=E+I*t[i]; double p=creal(1.0/(4*(4-z*z)));
    printf("  t=%8.3g = %6g lambda^2: (L-L0)/lambda^2=%.5f +- %.5f  formula %.5f  difference %+.5f  difference*lambda^2/(lambda^3/sqrt t)=%+.3f\n",t[i],B[i],m,sd,p,m-p,(m-p)*sqrt(t[i])/lam); }
  return 0;
}
