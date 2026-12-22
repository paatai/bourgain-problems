// Sanity check only (floating point, proves nothing): i u_t + u_xx = lam|u|^2 u + mu|u|^{2q} u on the circle.
// 4th order (Suzuki) splitting. Low modes 0, X, Y with amplitudes rho, rho(1+del), rho; eta at the mode M; target mode N.
// usage: nls_q q lam mu rho del eta X Y M N T dt a
// prints the first maximum of |u_N| / eta, its time, and the prediction |sin(a mu rho^{2q} t)| (matrix [[d,a],[a,d]]).
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#define G 64
typedef double complex cd;
static cd tw[G];
static int rev[G];
static void init(void){int L=6;for(int i=0;i<G;i++){int r=0;for(int b=0;b<L;b++) if(i>>b&1) r|=1<<(L-1-b);rev[i]=r;tw[i]=cexp(-2*M_PI*I*i/G);}}
static void fft(cd*a,int inv){for(int i=0;i<G;i++) if(i<rev[i]){cd t=a[i];a[i]=a[rev[i]];a[rev[i]]=t;}
 for(int len=2;len<=G;len<<=1){int st=G/len;for(int i=0;i<G;i+=len)for(int j=0;j<len/2;j++){cd w=tw[j*st];if(inv)w=conj(w);cd u=a[i+j],v=a[i+j+len/2]*w;a[i+j]=u+v;a[i+j+len/2]=u-v;}}
 if(inv)for(int i=0;i<G;i++)a[i]/=G;}
static int fr(int i){return i<G/2?i:i-G;}
#define IDX(n) (((n)%G+G)%G)
int main(int argc,char**argv){
 if(argc<14)return 1;
 int q=atoi(argv[1]);double lam=atof(argv[2]),mu=atof(argv[3]),rho=atof(argv[4]),del=atof(argv[5]),eta=atof(argv[6]);
 int x=atoi(argv[7]),y=atoi(argv[8]),m1=atoi(argv[9]),m2=atoi(argv[10]);
 double T=atof(argv[11]),dt=atof(argv[12]),acoef=atof(argv[13]);
 init();cd uh[G];for(int i=0;i<G;i++)uh[i]=0;
 uh[IDX(0)]=rho;uh[IDX(x)]=rho*(1+del);uh[IDX(y)]=rho;uh[IDX(m1)]+=eta;
 double s=1.0/(4-pow(4,1.0/3));double c5[5]={s,s,1-4*s,s,s};
 static cd lin[5][G];for(int p=0;p<5;p++)for(int i=0;i<G;i++){double n=fr(i);lin[p][i]=cexp(-I*n*n*c5[p]*dt/2);}
 long N=(long)ceil(T/dt);cd a[G];double best=0,tb=0,x0=rho*rho;double drift=0;
 for(long st=0;st<=N;st++){
  double v=cabs(uh[IDX(m2)])/eta;if(v>best){best=v;tb=st*dt;}
  if(st%1000==0){double z=fabs(pow(cabs(uh[0]),2)-x0)/x0;if(z>drift)drift=z;}
  for(int p=0;p<5;p++){for(int i=0;i<G;i++)a[i]=uh[i]*lin[p][i];
   fft(a,1);for(int i=0;i<G;i++){cd w=a[i]*G;double m=creal(w)*creal(w)+cimag(w)*cimag(w);a[i]=w*cexp(-I*(lam*m+mu*pow(m,q))*c5[p]*dt);}
   fft(a,0);for(int i=0;i<G;i++)uh[i]=a[i]/G*lin[p][i];}
 }
 double rate=acoef*mu*pow(rho,2*q);
 printf("q=%d lam=%g mu=%g rho=%g del=%+.5f eta=%g: max|u_N|/eta=%.4f at t=%.1f; predicted quarter period %.1f, prediction at that time %.4f; rel. drift of |u_0|^2 %.1e\n",
   q,lam,mu,rho,del,eta,best,tb,M_PI/2/fabs(rate),fabs(sin(rate*tb)),drift);
 return 0;
}
