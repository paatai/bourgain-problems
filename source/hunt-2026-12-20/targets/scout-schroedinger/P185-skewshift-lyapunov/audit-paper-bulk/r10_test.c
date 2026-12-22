/* Direct test of Remark 10 (next term): l*L - s^2/4 for eight neighbouring values of eps, 1/eps_j = 1/eps + j q^2/(8 rho^2),
   for which beta moves by 2 pi j/8 while s and log(1/eps) stay fixed. Lanes: same x, y shifted by i/8 (average over y). Exact integer phases mod 2^64.
   Floating point, no proof.   usage: r10_test p q eps s t rho cells_per_lane_and_block blocks seed */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <stdint.h>
#define L 8
typedef double vd __attribute__((vector_size(8*L))); typedef uint64_t vu __attribute__((vector_size(8*L)));
static uint64_t s_=88172645463325252ULL; static uint64_t R(void){ s_^=s_<<13; s_^=s_>>7; s_^=s_<<17; return s_*2685821657736338717ULL; }
int main(int c,char**v){ int p=atoi(v[1]),q=atoi(v[2]); long double eps0=strtold(v[3],0); double s=atof(v[4]),t=atof(v[5]),rho=atof(v[6]); long cells=atol(v[7]); int B=atoi(v[8]); s_+=1000003ULL*atoi(v[9]); for(int i=0;i<20;i++)R();
  double co[11]; { double f=M_PI; for(int k=0;k<11;k++){ co[k]=f; f*=-M_PI*M_PI/((2.0*k+2)*(2.0*k+3)); } }
  const vu one=(vu){}+0x3FF0000000000000ULL; double A=s*2*sin(M_PI*t), E=2*cos(M_PI*t);
  printf("# p/q=%d/%d eps=%.3Le s=%.4f A=%.3f t=%.4f rho=%.4f cells=%ld\n",p,q,eps0,s,A,t,rho,cells*L*B);
  for(int j=0;j<8;j++){ long double eps=1.0L/(1.0L/eps0+(long double)j*q*q/(8.0L*rho*rho)); 
    long double al=(long double)p/q+eps; uint64_t a64=(uint64_t)roundl(al*18446744073709551616.0L); long double epsr=(long double)a64/18446744073709551616.0L-(long double)p/q;
    double e=(double)epsr, lam=A*sqrt(q*e), ell=1/(q*e); double m=0,sq=0; long nn=(long)(cells*ell/256);
    for(int bl=0;bl<B;bl++){ vu X,Y,AA; vd a,b; uint64_t x0=R(),y0=R(); for(int i=0;i<L;i++){X[i]=x0;Y[i]=y0+((uint64_t)i<<61);AA[i]=a64;a[i]=1;b[i]=0.3;} double G=0;
      for(long r0=-2;r0<nn;r0++){ for(int k=0;k<256;k++){ vu mm=(Y>>12)|one; vd u=(vd)mm-1.5; vd w=u*u; vd r=co[10]*w+co[9]; for(int d=8;d>=0;d--) r=r*w+co[d]; r=r*u;
            vd V=lam*(2.0*r*r-1.0); vd cc=(E-V)*a-b; b=a; a=cc; Y+=X; X+=AA; }
          for(int i=0;i<L;i++){ double r=fabs(a[i])+fabs(b[i]); if(r0>=0) G+=log(r); a[i]/=r; b[i]/=r; } }
      double g=G/(L*nn*256.0)*ell; m+=g; sq+=g*g; }
    m/=B; double se=sqrt((sq/B-m*m)/(B-1)); printf("%d %.12Le %.5f %.5f\n",j,epsr,m-s*s/4,se); fflush(stdout); }
  return 0; }
