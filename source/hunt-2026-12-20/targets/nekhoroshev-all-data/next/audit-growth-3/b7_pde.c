/* i U_t + k^2 U_xx = (mu |U|^{2q} + mu2 |U|^{2q+2}) U on R/2piZ.  Blanes-Moan splitting of order 4 (6 stages), both flows exact.
 * usage: b7 q mu mu2 k G dt T nout  n1 re1 im1 n2 re2 im2 ... -- m1 m2 ...
 * output: t, then Re Im of V_m = e^{i k^2 m^2 t} U_m for the listed modes, then the l^1 norm of all other modes */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
static int G, lg, q; static double mu, mu2; static double *cr, *ci; static int *rev;
static void init(int n){ G=n; lg=0; while((1<<lg)<n) lg++; cr=malloc(8*n); ci=malloc(8*n); rev=malloc(4*n);
  for(int len=1,o=0; len<n; o+=len,len<<=1) for(int j=0;j<len;j++){ cr[o+j]=cos(M_PI*j/len); ci[o+j]=-sin(M_PI*j/len); }
  for(int i=0;i<n;i++){ int r=0; for(int b=0;b<lg;b++) if(i>>b&1) r|=1<<(lg-1-b); rev[i]=r; } }
static void fft(double*restrict x,double*restrict y,int inv){ double s=inv?-1:1;
  for(int i=0;i<G;i++) if(i<rev[i]){ int r=rev[i]; double t=x[i];x[i]=x[r];x[r]=t; t=y[i];y[i]=y[r];y[r]=t; }
  for(int len=1,o=0; len<G; o+=len,len<<=1) for(int i=0;i<G;i+=2*len){ double*restrict a=x+i,*restrict b=y+i,*restrict c=x+i+len,*restrict d=y+i+len; const double*restrict wr=cr+o,*restrict wi=ci+o;
    for(int j=0;j<len;j++){ double p=wr[j]*c[j]-s*wi[j]*d[j], r=wr[j]*d[j]+s*wi[j]*c[j]; c[j]=a[j]-p; d[j]=b[j]-r; a[j]+=p; b[j]+=r; } } }
static double *ur,*ui;
#define IX(n) ((((n)%G)+G)%G)
static void nonlin(double h){ fft(ur,ui,1);
  for(int i=0;i<G;i++){ double y=ur[i]*ur[i]+ui[i]*ui[i],p=1; for(int k=0;k<q;k++) p*=y; double th=-h*(mu*p+mu2*p*y),c=cos(th),s=sin(th),a=ur[i],b=ui[i]; ur[i]=(a*c-b*s)/G; ui[i]=(a*s+b*c)/G; }
  fft(ur,ui,0); }
static void phase(const double*c,const double*s){ for(int i=0;i<G;i++){ double a=ur[i],b=ui[i]; ur[i]=a*c[i]-b*s[i]; ui[i]=a*s[i]+b*c[i]; } }
int main(int argc,char**argv){ q=atoi(argv[1]); mu=atof(argv[2]); mu2=atof(argv[3]); int k=atoi(argv[4]); init(atoi(argv[5])); double dt=atof(argv[6]),T=atof(argv[7]); int nout=atoi(argv[8]);
  ur=calloc(G,8); ui=calloc(G,8); int i=9; for(;i<argc&&strcmp(argv[i],"--");i+=3){ int n=atoi(argv[i]); ur[IX(n)]+=atof(argv[i+1]); ui[IX(n)]+=atof(argv[i+2]); }
  int nt=0,tn[64]; for(i++;i<argc;i++) tn[nt++]=atoi(argv[i]);
  double A[4]={0.0792036964311957,0.353172906049774,-0.0420650803577195,0},B[3]={0.209515106613362,-0.143851773179818,0}; A[3]=1-2*(A[0]+A[1]+A[2]); B[2]=0.5-B[0]-B[1];
  long N=lround(T/dt); N=(N/nout+1)*nout; dt=T/N; double*C[5],*S[5],w[5]={2*A[0],A[1],A[2],A[3],A[0]};
  for(int j=0;j<5;j++){ C[j]=malloc(8*G); S[j]=malloc(8*G); for(int m=0;m<G;m++){ double n=m<G/2?m:m-G; double th=-fmod((double)k*k*n*n*w[j]*dt,2*M_PI); C[j][m]=cos(th); S[j][m]=sin(th); } }
  double m0=0; for(int j=0;j<G;j++) m0+=ur[j]*ur[j]+ui[j]*ui[j];
  for(long n=0;n<=N;n++){
    if(n%(N/nout)==0){ double t=n*dt,rest=0; printf("%.10g",t); for(int j=0;j<G;j++) rest+=hypot(ur[j],ui[j]);
      for(int j=0;j<nt;j++){ int x=IX(tn[j]); double m=tn[j]; long double ph=fmodl((long double)k*k*m*m*(long double)t,6.283185307179586476925286766559L); double c=cosl(ph),s=sinl(ph); printf(" %.12e %.12e",ur[x]*c-ui[x]*s,ur[x]*s+ui[x]*c); rest-=hypot(ur[x],ui[x]); } printf(" %.6e\n",rest); fflush(stdout); }
    if(n==N) break;
    phase(C[4],S[4]); nonlin(B[0]*dt); phase(C[1],S[1]); nonlin(B[1]*dt); phase(C[2],S[2]); nonlin(B[2]*dt); phase(C[3],S[3]); nonlin(B[2]*dt); phase(C[2],S[2]); nonlin(B[1]*dt); phase(C[1],S[1]); nonlin(B[0]*dt); phase(C[4],S[4]); }
  double m1=0; for(int j=0;j<G;j++) m1+=ur[j]*ur[j]+ui[j]*ui[j]; printf("# dt %.4e steps %ld relative drift of the mass %.2e\n",dt,N,m1/m0-1); }
