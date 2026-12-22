// Sanity check only (floating point): odd data (Dirichlet), modes +-2,+-16,+-8 amplitude rho, +-37 amplitude eta -> +-41.
// i u_t + u_xx = lam|u|^2u + mu|u|^4u, Suzuki 4th order splitting, grid G=256.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#define G 256
#define LG 8
typedef double complex cd;
static cd tw[G];static int rev[G];
static void init(){for(int i=0;i<G;i++){int r=0;for(int b=0;b<LG;b++) if(i>>b&1) r|=1<<(LG-1-b);rev[i]=r;tw[i]=cexp(-2*M_PI*I*i/G);}}
static void fft(cd*a,int inv){for(int i=0;i<G;i++) if(i<rev[i]){cd t=a[i];a[i]=a[rev[i]];a[rev[i]]=t;}
 for(int len=2;len<=G;len<<=1){int st=G/len;for(int i=0;i<G;i+=len)for(int j=0;j<len/2;j++){cd w=tw[j*st];if(inv)w=conj(w);cd u=a[i+j],v=a[i+j+len/2]*w;a[i+j]=u+v;a[i+j+len/2]=u-v;}}
 if(inv)for(int i=0;i<G;i++)a[i]/=G;}
int fr(int i){return i<G/2?i:i-G;}
#define IDX(n) (((n)%G+G)%G)
int main(int c,char**v){double lam=atof(v[1]),mu=atof(v[2]),rho=atof(v[3]),eta=atof(v[4]),T=atof(v[5]),dt=atof(v[6]);int nout=atoi(v[7]);
 int M[3]={2,16,-8},m=37,N=41;init();cd uh[G];for(int i=0;i<G;i++)uh[i]=0;
 for(int q=0;q<3;q++){uh[IDX(M[q])]+=rho;uh[IDX(-M[q])]-=rho;}uh[IDX(m)]=eta;uh[IDX(-m)]=-eta;
 double s=1.0/(4-pow(4,1.0/3));double c5[5]={s,s,1-4*s,s,s};static cd lin[5][G];
 for(int q=0;q<5;q++)for(int i=0;i<G;i++){double n=fr(i);lin[q][i]=cexp(-I*n*n*c5[q]*dt/2);}
 long NN=(long)ceil(T/dt),per=NN/nout;cd a[G];
 printf("# t, 6mu rho^4 eta t, |u_41|, |u_-41+u_41|, |u_37|-eta\n");
 for(long st=0;st<=NN;st++){if(st%per==0){double t=st*dt;printf("%.4e %.4e %.4e %.1e %+.3e\n",t,6*mu*pow(rho,4)*eta*t,cabs(uh[IDX(N)]),cabs(uh[IDX(-N)]+uh[IDX(N)]),cabs(uh[IDX(m)])-eta);fflush(stdout);}
  for(int q=0;q<5;q++){for(int i=0;i<G;i++)a[i]=uh[i]*lin[q][i];fft(a,1);
   for(int i=0;i<G;i++){cd w=a[i]*G;double z=creal(w)*creal(w)+cimag(w)*cimag(w);a[i]=w*cexp(-I*(lam*z+mu*z*z)*c5[q]*dt);}
   fft(a,0);for(int i=0;i<G;i++)uh[i]=a[i]/G*lin[q][i];}}
}
