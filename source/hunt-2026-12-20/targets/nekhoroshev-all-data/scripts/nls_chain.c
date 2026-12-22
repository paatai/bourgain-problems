// Sanity check only (floating point, proves nothing): i u_t + u_xx = lam|u|^2u + mu|u|^4u on the circle.
// Chain of two resonances: low modes 0,36,-24,28,-21 (amplitude rho), 72 (amplitude eta), then 72 -> 84 -> 91.
// 4th order (Suzuki) splitting, grid G=256.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#define G 256
#define LG 8
typedef double complex cd;
static cd tw[G];
static int rev[G];
static void init(){for(int i=0;i<G;i++){int r=0;for(int b=0;b<LG;b++) if(i>>b&1) r|=1<<(LG-1-b);rev[i]=r;tw[i]=cexp(-2*M_PI*I*i/G);}}
static void fft(cd*a,int inv){for(int i=0;i<G;i++) if(i<rev[i]){cd t=a[i];a[i]=a[rev[i]];a[rev[i]]=t;}
 for(int len=2;len<=G;len<<=1){int st=G/len;for(int i=0;i<G;i+=len)for(int j=0;j<len/2;j++){cd w=tw[j*st];if(inv)w=conj(w);cd u=a[i+j],v=a[i+j+len/2]*w;a[i+j]=u+v;a[i+j+len/2]=u-v;}}}
static int fr(int i){return i<G/2?i:i-G;}
#define IDX(n) (((n)%G+G)%G)
int main(int argc,char**argv){
 double lam=atof(argv[1]),mu=atof(argv[2]),rho=atof(argv[3]),eta=atof(argv[4]),T=atof(argv[5]),dt=atof(argv[6]);int nout=atoi(argv[7]);
 init();static cd uh[G],a[G],lin[5][G];
 int low[5]={0,36,-24,28,-21},hi[3]={72,84,91};
 for(int i=0;i<5;i++)uh[IDX(low[i])]=rho; uh[IDX(hi[0])]=eta;
 double s=1.0/(4-pow(4,1.0/3));double c5[5]={s,s,1-4*s,s,s};
 for(int q=0;q<5;q++)for(int i=0;i<G;i++){double n=fr(i);lin[q][i]=cexp(-I*n*n*c5[q]*dt/2);}
 long N=(long)ceil(T/dt);long per=N/nout;if(per<1)per=1;
 double g=6*fabs(mu)*pow(rho,4);
 printf("# t, |u_72|/eta, |u_84|/eta, |u_91|/eta, model cos^2(gt/sqrt2), sin(sqrt2 gt)/sqrt2, sin^2(gt/sqrt2) (g=6 mu rho^4), max low change, max other |u_n|\n");
 for(long st=0;st<=N;st++){
  if(st%per==0){double t=st*dt,oth=0,lc=0;for(int i=0;i<G;i++){int n=fr(i),k=0;double v=cabs(uh[i]);for(int j=0;j<5;j++)if(n==low[j]){k=1;if(fabs(v-rho)>lc)lc=fabs(v-rho);}for(int j=0;j<3;j++)if(n==hi[j])k=1;if(!k&&v>oth)oth=v;}
   double x=g*t/sqrt(2);
   printf("%.4e %.5f %.5f %.5f  %.5f %.5f %.5f  %.2e %.2e\n",t,cabs(uh[IDX(72)])/eta,cabs(uh[IDX(84)])/eta,cabs(uh[IDX(91)])/eta,cos(x)*cos(x),fabs(sin(2*x))/sqrt(2),sin(x)*sin(x),lc,oth);fflush(stdout);}
  for(int q=0;q<5;q++){for(int i=0;i<G;i++)a[i]=uh[i]*lin[q][i];
   fft(a,1);double c=c5[q]*dt;for(int i=0;i<G;i++){double m=creal(a[i])*creal(a[i])+cimag(a[i])*cimag(a[i]);double p=(lam*m+mu*m*m)*c;a[i]*=(cos(p)-I*sin(p))/G;}
   fft(a,0);for(int i=0;i<G;i++)uh[i]=a[i]*lin[q][i];}
 }
}
