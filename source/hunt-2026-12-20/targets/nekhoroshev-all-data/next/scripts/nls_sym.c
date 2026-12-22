// Sanity check only (floating point, proves nothing): odd or even data for i u_t + u_xx = lam|u|^2 u + mu|u|^6 u on the circle (q=3, J=1).
// Low modes +-x0,+-x1,+-x2 (amplitudes rho, rho*sqrt(1+nu) for x1), high modes +-m0 (amplitude eta); target m1.
// The data are U(0)=Psi_{<=3}(Z0): the actions of the normal form variable Z are tuned, not those of U (SYMMETRIC.md, 3; CONSTRUCTOR.md, 6.2).
// Splitting of order 4 (Suzuki). usage: nls_sym lam mu rho nu eta sym(+1/-1) x0 x1 x2 m0 m1 T dt
// build: gcc -O3 -march=native -ffast-math -o nls_sym nls_sym.c -l:libfftw3.so.3 -lm
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#define G 256
typedef double complex cd;
extern void*fftw_plan_dft_1d(int,cd*,cd*,int,unsigned); extern void fftw_execute(void*);
#define IDX(n) (((n)%G+G)%G)
static int fr(int i){return i<G/2?i:i-G;}
static cd a[G] __attribute__((aligned(64)));
int main(int c,char**v){
 if(c<14)return 1;
 double lam=atof(v[1]),mu=atof(v[2]),rho=atof(v[3]),nu=atof(v[4]),eta=atof(v[5]);int sg=atoi(v[6]);
 int x[3]={atoi(v[7]),atoi(v[8]),atoi(v[9])},m0=atoi(v[10]),m1=atoi(v[11]);double T=atof(v[12]),dt=atof(v[13]);
 int M[8];cd Z[8];double am[4]={rho,rho*sqrt(1+nu),rho,eta};int md[4]={x[0],x[1],x[2],m0};
 for(int i=0;i<4;i++){M[i]=md[i];Z[i]=am[i];M[i+4]=-md[i];Z[i+4]=sg*am[i];}
 static cd u[G];for(int i=0;i<G;i++)u[i]=0;
 for(int i=0;i<8;i++)u[IDX(M[i])]+=Z[i];
 for(int i=0;i<8;i++)for(int j=0;j<8;j++)for(int k=0;k<8;k++){int n=M[i]-M[j]+M[k];double D=(double)n*n+(double)M[j]*M[j]-(double)M[i]*M[i]-(double)M[k]*M[k];if(D!=0)u[IDX(n)]-=lam*Z[i]*conj(Z[j])*Z[k]/D;}
 void*pb=fftw_plan_dft_1d(G,a,a,1,0),*pf=fftw_plan_dft_1d(G,a,a,-1,0);
 double s=1.0/(4-pow(4,1.0/3)),c5[5]={s,s,1-4*s,s,s};static cd L[6][G];
 for(int i=0;i<G;i++){double n2=(double)fr(i)*fr(i);L[0][i]=cexp(-I*n2*c5[0]*dt/2);for(int p=1;p<5;p++)L[p][i]=cexp(-I*n2*(c5[p-1]+c5[p])*dt/2)/G;L[5][i]=cexp(-I*n2*c5[4]*dt/2)/G;}
 long N=(long)ceil(T/dt);double best=0,tb=0,ps=0,mass0=0;for(int i=0;i<G;i++)mass0+=creal(u[i])*creal(u[i])+cimag(u[i])*cimag(u[i]);
 for(long st=0;st<=N;st++){
  double w=cabs(u[IDX(m1)])/eta;if(w>best){best=w;tb=st*dt;}
  if(st%(N/10)==0)printf("  t=%7.1f |u_m0|/eta=%.4f |u_m1|/eta=%.4f |u_-m1|/eta=%.4f\n",st*dt,cabs(u[IDX(m0)])/eta,w,cabs(u[IDX(-m1)])/eta);
  for(int i=0;i<G;i++)a[i]=u[i]*L[0][i];
  for(int p=0;p<5;p++){fftw_execute(pb);double h=c5[p]*dt;
   for(int i=0;i<G;i++){double re=creal(a[i]),im=cimag(a[i]),m=re*re+im*im,th=-(lam*m+mu*m*m*m)*h,cs=cos(th),sn=sin(th);a[i]=(re*cs-im*sn)+I*(re*sn+im*cs);}
   fftw_execute(pf);for(int i=0;i<G;i++)a[i]*=L[p+1][i];}
  for(int i=0;i<G;i++)u[i]=a[i];
 }
 double mass=0;for(int i=0;i<G;i++)mass+=creal(u[i])*creal(u[i])+cimag(u[i])*cimag(u[i]);
 for(int i=0;i<G;i++){double z=cabs(u[i]-sg*u[IDX(-fr(i))]);if(i!=G/2&&z>ps)ps=z;}
 printf("sym=%+d lam=%g mu=%g rho=%g nu=%.6f eta=%g dt=%g: max|u_m1|/eta=%.4f at t=%.1f; mass drift %.1e; symmetry defect %.1e\n",sg,lam,mu,rho,nu,eta,dt,best,tb,fabs(mass/mass0-1),ps);
 return 0;}
