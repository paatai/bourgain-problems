/* Audit run, independent of the constructor's splitting codes.
   i u_t + u_xx = lam |u|^2 u + mu |u|^4 u on the circle, all modes multiples of K:
   u(t,x) = U(t,Kx),  i dU_j/dt = K^2 j^2 U_j + [ (lam|U|^2 + mu|U|^4) U ]_j .
   Method: integrating factor (Lawson) Runge-Kutta of order 4 for h_j = exp(i K^2 j^2 t) U_j,
   Galerkin truncation |j| <= J, grid G > 6J (no aliasing for the quintic term).  Own radix-2 FFT.
   usage: nls_ifrk4 lam mu K T dt nout J  n1 re1 im1  n2 re2 im2 ...      (initial modes j = n_i)
   output: t, then |U_j| for the initial modes and for the extra mode given by env NMODE, mass and energy drift. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
#include <string.h>
typedef double complex cd;
#ifndef G
#define G 256
#define LG 8
#endif
static double wr[G/2], wi[G/2]; static int rv[G];
static void fft(double *re, double *im, int sgn){          /* sgn=+1: sum a_j e^{+i j x} (no normalisation) */
  for(int i=0;i<G;i++) if(i<rv[i]){double t=re[i];re[i]=re[rv[i]];re[rv[i]]=t;t=im[i];im[i]=im[rv[i]];im[rv[i]]=t;}
  for(int len=2,st=G/2;len<=G;len<<=1,st>>=1){int h=len/2;
    for(int j=0;j<h;j++){double c=wr[j*st],s=sgn*wi[j*st];
      for(int i=j;i<G;i+=len){double xr=re[i+h]*c-im[i+h]*s,xi=re[i+h]*s+im[i+h]*c;
        re[i+h]=re[i]-xr;im[i+h]=im[i]-xi;re[i]+=xr;im[i]+=xi;}}}
}
static double lam,mu; static int J,K;
#define IX(j) (((j)%G+G)%G)
static double gr[G],gi[G];
static void nl(const cd *U, cd *R){                        /* R_j = -i [phi(|U|^2)U]_j, |j|<=J */
  memset(gr,0,sizeof gr);memset(gi,0,sizeof gi);
  for(int j=-J;j<=J;j++){gr[IX(j)]=creal(U[j+J]);gi[IX(j)]=cimag(U[j+J]);}
  fft(gr,gi,1);
  for(int i=0;i<G;i++){double y=gr[i]*gr[i]+gi[i]*gi[i],f=y*(lam+mu*y);gr[i]*=f;gi[i]*=f;}
  fft(gr,gi,-1);
  for(int j=-J;j<=J;j++){int i=IX(j);R[j+J]=(gi[i]-I*gr[i])/G;}
}
static void inv(const cd*U,double*M,double*E){
  double m=0,e=0;memset(gr,0,sizeof gr);memset(gi,0,sizeof gi);
  for(int j=-J;j<=J;j++){double a=creal(U[j+J]*conj(U[j+J]));m+=a;e+=(double)K*K*j*j*a;gr[IX(j)]=creal(U[j+J]);gi[IX(j)]=cimag(U[j+J]);}
  fft(gr,gi,1);double s=0;for(int i=0;i<G;i++){double y=gr[i]*gr[i]+gi[i]*gi[i];s+=lam*y*y/2+mu*y*y*y/3;}
  *M=m;*E=e+s/G;
}
int main(int c,char**v){
  if(c<11){fprintf(stderr,"args\n");return 1;}
  lam=atof(v[1]);mu=atof(v[2]);K=atoi(v[3]);double T=atof(v[4]),dt=atof(v[5]);int nout=atoi(v[6]);J=atoi(v[7]);
  if(6*J>=G){fprintf(stderr,"aliasing\n");return 1;}
  for(int i=0;i<G/2;i++){wr[i]=cos(2*M_PI*i/G);wi[i]=sin(2*M_PI*i/G);}
  for(int i=0;i<G;i++){int r=0;for(int b=0;b<LG;b++)if(i>>b&1)r|=1<<(LG-1-b);rv[i]=r;}
  int D=2*J+1;cd U[D],a[D],k1[D],k2[D],k3[D],k4[D],e1[D],e2[D];memset(U,0,sizeof U);
  int nm=0,md[40];for(int i=8;i+2<c;i+=3){int j=atoi(v[i]);U[j+J]+=atof(v[i+1])+I*atof(v[i+2]);md[nm++]=j;}
  char*s=getenv("NMODE");if(s){char b[200];strncpy(b,s,199);b[199]=0;for(char*q=strtok(b,",");q;q=strtok(NULL,","))md[nm++]=atoi(q);}
  for(int j=-J;j<=J;j++){double w=(double)K*K*j*j;e1[j+J]=cexp(-I*w*dt/2);e2[j+J]=cexp(-I*w*dt);}
  double M0,E0,M,E;inv(U,&M0,&E0);long N=(long)ceil(T/dt),per=N/nout;if(per<1)per=1;
  printf("# lam=%g mu=%g K=%d dt=%g J=%d G=%d\n# t",lam,mu,K,dt,J,G);for(int q=0;q<nm;q++)printf(" |U_%d|",md[q]);printf(" max_other argmax rel_mass_drift rel_energy_drift\n");
  for(long st=0;st<=N;st++){
    if(st%per==0||st==N){inv(U,&M,&E);double o=0;int oj=0;for(int j=-J;j<=J;j++){int in=0;for(int q=0;q<nm;q++)if(md[q]==j)in=1;if(!in&&cabs(U[j+J])>o){o=cabs(U[j+J]);oj=j;}}
      printf("%.6e",st*dt);for(int q=0;q<nm;q++)printf(" %.6e",cabs(U[md[q]+J]));printf(" %.2e %d %.1e %.1e\n",o,oj,(M-M0)/M0,(E-E0)/fabs(E0));fflush(stdout);}
    if(st==N)break;
    /* Lawson RK4: U' = L U + N(U) */
    nl(U,k1);for(int i=0;i<D;i++)a[i]=e1[i]*(U[i]+0.5*dt*k1[i]);
    nl(a,k2);for(int i=0;i<D;i++)a[i]=e1[i]*U[i]+0.5*dt*k2[i];
    nl(a,k3);for(int i=0;i<D;i++)a[i]=e2[i]*U[i]+dt*e1[i]*k3[i];
    nl(a,k4);for(int i=0;i<D;i++)U[i]=e2[i]*U[i]+dt/6*(e2[i]*k1[i]+2*e1[i]*(k2[i]+k3[i])+k4[i]);
  }
  /* final coefficients for the computation of weighted norms */
  printf("# final |U_j| above 1e-12:");for(int j=-J;j<=J;j++)if(cabs(U[j+J])>1e-12)printf(" %d:%.4e",j,cabs(U[j+J]));printf("\n");
}
