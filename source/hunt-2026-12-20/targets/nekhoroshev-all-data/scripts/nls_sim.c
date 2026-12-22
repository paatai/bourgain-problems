// Sanity check only (floating point, proves nothing): i u_t + u_xx = lam|u|^2u + mu|u|^4u on the circle.
// 4th order (Suzuki) splitting; grid G=64. Data: rho0 + rho(e^{ix*X}+e^{iy*X}) + eta e^{i m1 X}.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#define G 64
typedef double complex cd;
static cd tw[G];
static int rev[G];
static void init(){int L=6;for(int i=0;i<G;i++){int r=0;for(int b=0;b<L;b++) if(i>>b&1) r|=1<<(L-1-b);rev[i]=r;tw[i]=cexp(-2*M_PI*I*i/G);}}
static void fft(cd*a,int inv){for(int i=0;i<G;i++) if(i<rev[i]){cd t=a[i];a[i]=a[rev[i]];a[rev[i]]=t;}
 for(int len=2;len<=G;len<<=1){int st=G/len;for(int i=0;i<G;i+=len)for(int j=0;j<len/2;j++){cd w=tw[j*st];if(inv)w=conj(w);cd u=a[i+j],v=a[i+j+len/2]*w;a[i+j]=u+v;a[i+j+len/2]=u-v;}}
 if(inv)for(int i=0;i<G;i++)a[i]/=G;}
int fr(int i){return i<G/2?i:i-G;}
int main(int argc,char**argv){
 double lam=atof(argv[1]),mu=atof(argv[2]),rho=atof(argv[3]),rho0=atof(argv[4]),eta=atof(argv[5]);
 int x=atoi(argv[6]),y=atoi(argv[7]),m1=atoi(argv[8]),m2=atoi(argv[9]);
 double T=atof(argv[10]),dt=atof(argv[11]);int nout=atoi(argv[12]);
 init();cd uh[G];for(int i=0;i<G;i++)uh[i]=0;
 #define IDX(n) (((n)%G+G)%G)
 uh[IDX(0)]=rho0;uh[IDX(x)]=rho;uh[IDX(y)]=rho;uh[IDX(m1)]+=eta;
 double s=1.0/(4-pow(4,1.0/3));double c5[5]={s,s,1-4*s,s,s};
 cd lin[5][G];for(int q=0;q<5;q++)for(int i=0;i<G;i++){double n=fr(i);lin[q][i]=cexp(-I*n*n*c5[q]*dt/2);}
 long N=(long)ceil(T/dt);long per=N/nout;if(per<1)per=1;
 cd a[G];
 double I0=rho0*rho0;
 printf("# t, 6mu rho0^2 rho^2 eta t, |u_m2|, |u_m1|-eta, |u_0|^2-I0, max other |u_n|\n");
 for(long st=0;st<=N;st++){
  if(st%per==0){double t=st*dt;double oth=0;for(int i=0;i<G;i++){int n=fr(i);if(n!=0&&n!=x&&n!=y&&n!=m1&&n!=m2){double v=cabs(uh[i]);if(v>oth)oth=v;}}
   printf("%.4e %.4e %.4e %+.3e %+.3e %.3e\n",t,6*mu*rho0*rho0*rho*rho*eta*t,cabs(uh[IDX(m2)]),cabs(uh[IDX(m1)])-eta,pow(cabs(uh[0]),2)-I0,oth);fflush(stdout);}
  for(int q=0;q<5;q++){for(int i=0;i<G;i++)a[i]=uh[i]*lin[q][i];
   fft(a,1);for(int i=0;i<G;i++){cd v=a[i]*G;double m=creal(v)*creal(v)+cimag(v)*cimag(v);a[i]=v*cexp(-I*(lam*m+mu*m*m)*c5[q]*dt);}
   fft(a,0);for(int i=0;i<G;i++)uh[i]=a[i]/G*lin[q][i];}
 }
}
