// Sanity check only (floating point, proves nothing).
// i u_t + kk u_xx = mu |u|^{2q} u on the circle R/2piZ, Suzuki splitting of order 4, FFT of size G.
// usage: nls_modes q mu kk T dt nout < file   ; file: number of modes, then lines "n re im"; then number of printed modes and their list
// output: time and |u_n| for the printed modes, and the largest |u_n| outside the initial and the printed modes.
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#ifndef G
#define G 256
#endif
typedef double complex cd;
static cd tw[G];static int rev[G];
static void init(void){int L=0;while((1<<L)<G)L++;for(int i=0;i<G;i++){int r=0;for(int b=0;b<L;b++)if(i>>b&1)r|=1<<(L-1-b);rev[i]=r;tw[i]=cexp(-2*M_PI*I*i/G);}}
static void fft(cd*restrict a,int inv){for(int i=0;i<G;i++)if(i<rev[i]){cd t=a[i];a[i]=a[rev[i]];a[rev[i]]=t;}
 for(int len=2;len<=G;len<<=1){int st=G/len;for(int i=0;i<G;i+=len)for(int j=0;j<len/2;j++){double wr=creal(tw[j*st]),wi=cimag(tw[j*st]);if(inv)wi=-wi;
  double vr=creal(a[i+j+len/2]),vi=cimag(a[i+j+len/2]);double xr=vr*wr-vi*wi,xi=vr*wi+vi*wr;double ur=creal(a[i+j]),ui=cimag(a[i+j]);
  a[i+j]=(ur+xr)+I*(ui+xi);a[i+j+len/2]=(ur-xr)+I*(ui-xi);}}}
#define IDX(n) ((((n)%G)+G)%G)
int main(int argc,char**argv){
 if(argc<7)return 1;
 int q=atoi(argv[1]);double mu=atof(argv[2]),kk=atof(argv[3]),T=atof(argv[4]),dt=atof(argv[5]);int nout=atoi(argv[6]);
 init();static cd a[G];static int used[G];for(int i=0;i<G;i++){a[i]=0;used[i]=0;}
 int m;if(scanf("%d",&m)!=1)return 1;for(int i=0;i<m;i++){int n;double x,y;if(scanf("%d %lf %lf",&n,&x,&y)!=3)return 1;a[IDX(n)]+=x+I*y;used[IDX(n)]=1;}
 int p;if(scanf("%d",&p)!=1)return 1;int*pr=malloc(p*sizeof(int));for(int i=0;i<p;i++){if(scanf("%d",pr+i)!=1)return 1;used[IDX(pr[i])]=1;}
 double s=1.0/(4-pow(4,1.0/3)),c5[5]={s,s,1-4*s,s,s};
 long per=(long)ceil(T/nout/dt);dt=T/nout/per;
 static cd half[5][G],full[4][G];
 for(int k=0;k<5;k++)for(int i=0;i<G;i++){double n=i<G/2?i:i-G;half[k][i]=cexp(-I*kk*n*n*c5[k]*dt/2);}
 for(int k=0;k<4;k++)for(int i=0;i<G;i++)full[k][i]=half[k][i]*half[k+1][i];
 static cd join[G];for(int i=0;i<G;i++)join[i]=half[4][i]*half[0][i];
 double inv=1.0/G;
 for(int o=0;o<=nout;o++){
  double out=0;for(int i=0;i<G;i++)if(!used[i]&&cabs(a[i])>out)out=cabs(a[i]);
  printf("%.6g",o*(T/nout));for(int i=0;i<p;i++)printf(" %.6e",cabs(a[IDX(pr[i])]));printf(" | %.2e\n",out);fflush(stdout);
  if(o==nout)break;
  for(int i=0;i<G;i++)a[i]*=half[0][i];
  for(long st=0;st<per;st++)for(int k=0;k<5;k++){
   fft(a,1);
   for(int i=0;i<G;i++){double w=creal(a[i])*creal(a[i])+cimag(a[i])*cimag(a[i]);double v=1;for(int e=0;e<q;e++)v*=w;double ph=-mu*v*c5[k]*dt;a[i]*=(cos(ph)+I*sin(ph))*inv;}
   fft(a,0);
   cd*L=k<4?full[k]:(st==per-1?half[4]:join);
   for(int i=0;i<G;i++)a[i]*=L[i];}
 }
 return 0;}
