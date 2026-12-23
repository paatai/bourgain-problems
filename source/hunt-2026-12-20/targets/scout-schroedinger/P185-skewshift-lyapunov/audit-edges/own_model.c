/* Audit of CONSTRUCTOR-2-edges.md: Jost function of the model operator
   h_{mu,z} = -d^2/ds^2 + mu cos(s^2+z), z = phi + i tau, at the energy -k^2.
   u_+ is the solution with u_+ ~ e^{-ks} at +infinity; the potential is even, so
   T(z,k) = W/(2k) = -u_+(0) u_+'(0)/k   (T = 1 for mu = 0); zeros of T = eigenvalues (set N(mu,k)).
   Start at s=S with the averaged equation g'' = (k^2 - mu^2/(8 s^2)) g, g = sqrt(2k s/pi) K_nu(ks), nu^2=1/4-mu^2/8,
   and y = e^Phi g, y' = e^{-Phi} g' + w y (elimination of the oscillations), then RK4 down to s=0.
   usage: own_model mu tau k nphi [S h] [list]
   output: mean over phi of log|T|, min and max; with "list" all values                          */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <complex.h>
typedef double complex cd;
static double mu,k; 
static void K_int(double x,double nu2,double*K,double*Kp){ /* K_nu(x), K_nu'(x) by the trapezoidal rule */
  double h=0.01,s0=0,s1=0; double r=sqrt(fabs(nu2));
  for(int i=0;i<4000;i++){ double t=i*h,ch=cosh(t); if(x*(ch-1)>60) break; double f=exp(-x*(ch-1))*(nu2<0?cos(r*t):cosh(r*t)); if(i==0) f*=0.5; s0+=f*h; s1-=f*ch*h; }
  *K=s0; *Kp=s1; /* both times e^{x} */ }
static void jost(cd z,double S,double h,cd*u0,cd*up0){
  double nu2=0.25-mu*mu/8,K,Kp; K_int(k*S,nu2,&K,&Kp);
  double c=sqrt(2*k*S/M_PI); double g=c*K, gp=c*(k*Kp+K/(2*S));   /* times e^{-kS} */
  cd th=S*S+z; cd w=mu*csin(th)/(2*S)-mu*ccos(th)/(4*S*S*S)+mu*mu*csin(2*th)/(32*S*S*S);
  cd Phi=-mu*ccos(th)/(4*S*S);
  cd y=cexp(Phi)*g, yp=cexp(-Phi)*gp+w*y;
  long n=(long)ceil(S/h); h=S/n; double s=S; double k2=k*k;
  for(long i=0;i<n;i++){
    double s1=s-h/2,s2=s-h; if(i==n-1) s2=0;
    cd q0=mu*ccos(s*s+z)+k2,q1=mu*ccos(s1*s1+z)+k2,q2=mu*ccos(s2*s2+z)+k2;
    cd k1=yp,l1=q0*y; cd k2_=yp-h/2*l1,l2=q1*(y-h/2*k1); cd k3=yp-h/2*l2,l3=q1*(y-h/2*k2_); cd k4=yp-h*l3,l4=q2*(y-h*k3);
    y-=h/6*(k1+2*k2_+2*k3+k4); yp-=h/6*(l1+2*l2+2*l3+l4); s=S-(i+1)*h; }
  double f=exp(-k*S); *u0=y*f; *up0=yp*f; }
int main(int c,char**v){
  mu=atof(v[1]); double tau=atof(v[2]); k=atof(v[3]); int np=atoi(v[4]); double S=c>5?atof(v[5]):30,h=c>6?atof(v[6]):0.001; int list=c>7;
  double sum=0,mn=1e300,mx=-1e300,am=0,ax=0;
  for(int i=0;i<np;i++){ double phi=2*M_PI*(i+0.5)/np; cd u,up; jost(phi+I*tau,S,h,&u,&up); cd T=-u*up/k; double l=log(cabs(T)); sum+=l; if(l<mn){mn=l;am=phi;} if(l>mx){mx=l;ax=phi;}
    if(list) printf("%.6f %.8g %.8g %.8g %.8g %.6f\n",phi,creal(u),cimag(u),creal(up),cimag(up),l); }
  printf("mu=%g tau=%g k=%g: mean log|T|=%.5f  min %.4f at phi=%.4f  max %.4f at phi=%.4f\n",mu,tau,k,sum/np,mn,am,mx,ax);
  return 0; }
