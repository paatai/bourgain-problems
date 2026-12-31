// Test of the main term: quintic (p=2q+1=5) or septic (p=7) NLS on T=R/2piZ with prescribed low path p(t,x), z(t,x).
// i w_t + w_xx = P_hi[ f(p+w) - m(t) w ],   i Z_t + Z_xx = P_hi[ V(p+w)(z+Z) + U(p+w) conj(z+Z) - m Z ],  Z(T)=0
// w(0)= eps (e^{i6Mx}+e^{i3Mx}+e^{-i2Mx}).   m(t)=mean V(p(t)).
// output: coefficient of e^{i7Mx} in Z(0) divided by eps^3, and formula  i int_0^T mean_x{ D_zS + i(a6+a3+a2-a7) S } dt
#include <complex>
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <functional>
using namespace std;
typedef complex<double> C;
struct FFT{int n,lg;vector<int> rev;vector<C> tw;
 FFT(int n_):n(n_){lg=0;while((1<<lg)<n)lg++;rev.resize(n);for(int i=0;i<n;i++){int r=0;for(int b=0;b<lg;b++)if(i>>b&1)r|=1<<(lg-1-b);rev[i]=r;}tw.resize(n/2);for(int i=0;i<n/2;i++)tw[i]=polar(1.0,-2*M_PI*i/n);}
 void run(C*a,bool inv)const{for(int i=0;i<n;i++)if(i<rev[i])swap(a[i],a[rev[i]]);
  for(int len=2;len<=n;len<<=1){int h=len/2,st=n/len;for(int i=0;i<n;i+=len)for(int k=0;k<h;k++){C w=tw[k*st];double wr=w.real(),wi=inv?-w.imag():w.imag();C x=a[i+k],y=a[i+k+h];double yr=y.real()*wr-y.imag()*wi,yi=y.real()*wi+y.imag()*wr;a[i+k]=C(x.real()+yr,x.imag()+yi);a[i+k+h]=C(x.real()-yr,x.imag()-yi);}}
  if(inv){double s=1.0/n;for(int i=0;i<n;i++)a[i]*=s;}}
};
int q=2;
inline C cpow(C z,int n){C r=1;for(int i=0;i<n;i++)r*=z;return r;}
inline C ff(C u){return cpow(norm(u),q)*u;}
inline double VV(C u){return (q+1)*pow(norm(u),q);}
inline C UU(C u){return double(q)*pow(norm(u),q-1)*u*u;}
inline C Sf(C z){double c=(q+1.0)*q*(q-1);return c*cpow(z,q-2)*cpow(conj(z),q);}
inline C DS(C z,C a){double c=(q+1.0)*q*(q-1);C r=double(q)*cpow(z,q-2)*cpow(conj(z),q-1)*conj(a);if(q>2)r+=double(q-2)*cpow(z,q-3)*cpow(conj(z),q)*a;return c*r;}
// v' = 2Re(d_zV(p) z), V=(q+1)|z|^{2q}, d_zV=(q+1)q z^{q-1} conj(z)^q
inline double vp(C p,C z){C d=(q+1.0)*q*cpow(p,q-1)*cpow(conj(p),q);return 2*real(d*z);}
int LL=1;
C P(double t,double x){double y=x/LL;return 0.60*polar(1.0,0.7*t)+0.35*polar(1.0,y-1.3*t+0.4)+0.30*polar(1.0,-y+0.9*t+1.1)+0.12*polar(1.0,2*y-2.0*t+2.0)+0.10*polar(1.0,x-0.5*t);}
double zsym=0; // if 1: z = i p
C Zl(double t,double x){ if(zsym>0.5) return C(0,1)*P(t,x);
 double y=x/LL;return C(0.5,0.6)*polar(1.0,-0.6*t)+0.95*polar(1.0,y+1.7*t+2.4)+0.8*polar(1.0,-y-0.8*t+0.3)+0.3*polar(1.0,-2*y+1.1*t+0.9)+0.1*polar(1.0,-x+0.4*t);}
int main(int argc,char**argv){
 int M=atoi(argv[1]);LL=atoi(argv[7]);double T=atof(argv[2]);double dtfac=atof(argv[3]);double eps=atof(argv[4]);q=atoi(argv[5]);zsym=atof(argv[6]);
 int kmax=8*M+10;int need=(2*q+2)*kmax*LL;int n=1;while(n<need)n<<=1;
 FFT F(n);double cut=0.75*M; // low modes |k|<=cut are prescribed
 vector<double>x(n);for(int i=0;i<n;i++)x[i]=2*M_PI*LL*i/n;
 auto freq=[&](int i){return i<=n/2?i:i-n;};
 vector<char> hi(n);vector<double>k2(n);for(int i=0;i<n;i++){double k=double(freq(i))/LL;hi[i]=(fabs(k)>cut&&fabs(k)<=kmax);k2[i]=k*k;}
 double wmax=double(kmax)*kmax;double dt=dtfac/wmax;long ns=(long)ceil(T/dt);dt=T/ns;
 // state in Fourier (coefficients), interaction picture handled by integrating factor per step
 vector<C> w(n,0),Z(n,0);
 w[6*M*LL]=eps;w[3*M*LL]=eps;w[n-2*M*LL]=eps;
 vector<C> gp(n),gz(n);
 vector<C> tmpu(n),tmpz(n);
 // grids of low path are evaluated by few exponentials: precompute e^{ijx}
 vector<vector<C>> ex(7,vector<C>(n));for(int i=0;i<n;i++){double y=x[i]/LL;for(int j=-2;j<=2;j++)ex[j+2][i]=polar(1.0,j*y);ex[5][i]=polar(1.0,x[i]);ex[6][i]=polar(1.0,-x[i]);}
 auto low=[&](double t){C a0=0.60*polar(1.0,0.7*t),a1=0.35*polar(1.0,-1.3*t+0.4),am=0.30*polar(1.0,0.9*t+1.1),a2=0.12*polar(1.0,-2.0*t+2.0),ax=0.10*polar(1.0,-0.5*t);
  C b0=C(0.5,0.6)*polar(1.0,-0.6*t),b1=0.95*polar(1.0,1.7*t+2.4),bm=0.8*polar(1.0,-0.8*t+0.3),bm2=0.3*polar(1.0,1.1*t+0.9),bx=0.1*polar(1.0,0.4*t);
  for(int i=0;i<n;i++){gp[i]=a0+a1*ex[3][i]+am*ex[1][i]+a2*ex[4][i]+ax*ex[5][i];gz[i]=b0+b1*ex[3][i]+bm*ex[1][i]+bm2*ex[0][i]+bx*ex[6][i];}};
 auto meanV=[&](){double s=0;for(int i=0;i<n;i++)s+=VV(gp[i]);return s/n;};
 // rhs: dw/dt = -i( P_hi[...]) (linear part by integrating factor)
 auto rhs=[&](const vector<C>&w,const vector<C>&Z,bool doZ,vector<C>&dw,vector<C>&dZ){ // uses gp,gz at current time
  double m=meanV();
  for(int i=0;i<n;i++)tmpu[i]=w[i];F.run(tmpu.data(),true);for(int i=0;i<n;i++)tmpu[i]*=n;
  if(doZ){for(int i=0;i<n;i++)tmpz[i]=Z[i];F.run(tmpz.data(),true);for(int i=0;i<n;i++)tmpz[i]*=n;}
  for(int i=0;i<n;i++){C u=gp[i]+tmpu[i];C fu=ff(u)-m*tmpu[i];if(doZ){C zz=gz[i]+tmpz[i];C a=VV(u)*zz+UU(u)*conj(zz)-m*tmpz[i];tmpz[i]=a;}tmpu[i]=fu;}
  F.run(tmpu.data(),false);double s=1.0/n;for(int i=0;i<n;i++)dw[i]=hi[i]?C(0,-1)*tmpu[i]*s:C(0);
  if(doZ){F.run(tmpz.data(),false);for(int i=0;i<n;i++)dZ[i]=hi[i]?C(0,-1)*tmpz[i]*s:C(0);}
 };
 auto step=[&](double t,double h,bool doZ){ // IF-RK4
  static vector<C> k1(n),k2v(n),k3(n),k4(n),z1(n),z2(n),z3(n),z4(n),a(n),b(n);
  static vector<C> E(n);static double hh=0;if(hh!=h){hh=h;for(int i=0;i<n;i++)E[i]=polar(1.0,-k2[i]*h/2);}
  low(t);rhs(w,Z,doZ,k1,z1);
  for(int i=0;i<n;i++){a[i]=E[i]*(w[i]+h/2*k1[i]);if(doZ)b[i]=E[i]*(Z[i]+h/2*z1[i]);}
  low(t+h/2);rhs(a,b,doZ,k2v,z2);
  for(int i=0;i<n;i++){a[i]=E[i]*w[i]+h/2*k2v[i];if(doZ)b[i]=E[i]*Z[i]+h/2*z2[i];}
  rhs(a,b,doZ,k3,z3);
  for(int i=0;i<n;i++){a[i]=E[i]*(E[i]*w[i]+h*k3[i]);if(doZ)b[i]=E[i]*(E[i]*Z[i]+h*z3[i]);}
  low(t+h);rhs(a,b,doZ,k4,z4);
  for(int i=0;i<n;i++){w[i]=E[i]*E[i]*(w[i]+h/6*k1[i])+h/3*E[i]*(k2v[i]+k3[i])+h/6*k4[i];
   if(doZ)Z[i]=E[i]*E[i]*(Z[i]+h/6*z1[i])+h/3*E[i]*(z2[i]+z3[i])+h/6*z4[i];}
 };
 for(long s=0;s<ns;s++)step(s*dt,dt,false);
 for(int i=0;i<n;i++)Z[i]=0;
 for(long s=0;s<ns;s++)step(T-s*dt,-dt,true);
 C num=Z[7*M*LL]/(eps*eps*eps);
 double back=abs(w[6*M*LL]-eps)/eps;
 // formula
 int nt=6000;int nx=64*LL; int nm=nx; vector<double> ks={6.0*M,3.0*M,-2.0*M,7.0*M}; double sg[4]={1,1,1,-1};
 double hT=T/nt; vector<vector<C>> al(4,vector<C>(nx,0.0)); // Fourier coeffs of alpha_i at time t
 // vhat(t) coefficients by direct DFT using FFT of size nx (power of two needed)
 FFT Fx(nx);
 auto vhat=[&](double t){vector<C> v(nx);for(int i=0;i<nx;i++){double xx=2*M_PI*LL*i/nx;v[i]=vp(P(t,xx),Zl(t,xx));}Fx.run(v.data(),false);for(auto&c:v)c/=double(nx);return v;};
 auto fr=[&](int i){return (i<=nx/2?i:i-nx)/double(LL);};
 C s1=0,s2=0,s2each[4]={0,0,0,0};double s2abs=0;
 vector<C> vprev=vhat(T);
 for(int j=nt;j>=0;j--){double t=T*j/nt;
  if(j<nt){vector<C> v=vhat(t);for(int c=0;c<4;c++)for(int i=0;i<nx;i++){ // alpha(t)=e^{i kj 2 k h} alpha(t+h)+ int_t^{t+h}
     double om=2*ks[c]*fr(i);C e=polar(1.0,om*hT);
     // trapezoid with exact phase (product integration, linear interpolation of v)
     C I0,I1;double th=om*hT;if(fabs(th)<1e-3){I0=0.5;I1=0.5;I0+=C(0,1)*th/6.0;I1+=C(0,1)*th/3.0;}else{C it(0,th);C ee=e;I1=(ee*(it-1.0)+1.0)/(it*it);I0=(ee-1.0)/it-I1;}
     al[c][i]=e*al[c][i]+hT*(I0*v[i]+I1*vprev[i]);}
   vprev=v;}
  vector<C> Sx(nx),D(nx);C a=0;for(int i=0;i<nx;i++){double xx=2*M_PI*LL*i/nx;C p=P(t,xx),z=Zl(t,xx);a+=DS(p,z);Sx[i]=Sf(p);}a/=double(nx);
  Fx.run(Sx.data(),false);for(auto&c:Sx)c/=double(nx);
  double wt=(j==0||j==nt)?0.5:1;s1+=wt*a*hT;
  for(int c=0;c<4;c++){C b=0;for(int i=0;i<nx;i++)b+=al[c][i]*Sx[(nx-i)%nx];s2each[c]+=wt*C(0,1)*b*hT;}
 }
 for(int c=0;c<4;c++)s2+=sg[c]*s2each[c];
 C form=C(0,1)*(s1+s2),nopha=C(0,1)*s1,wrong=C(0,1)*(s1-s2),allp=C(0,1)*(s1+s2+2.0*s2each[3]);
 printf("p=%d M=%d L=%d n=%d steps=%ld eps=%g num=(%.6f,%.6f) formula=(%.6f,%.6f) |diff|=%.2e |form|=%.3f | without phases (%.4f,%.4f) wrong sign (%.4f,%.4f) +a7 (%.4f,%.4f) back=%.1e\n",2*q+1,M,LL,n,ns,eps,num.real(),num.imag(),form.real(),form.imag(),abs(num-form),abs(form),nopha.real(),nopha.imag(),wrong.real(),wrong.imag(),allp.real(),allp.imag(),back);
 printf("   phase parts i*i*int a_c S: 6:(%.4f,%.4f) 3:(%.4f,%.4f) -2:(%.4f,%.4f) 7:(%.4f,%.4f)\n",(C(0,1)*s2each[0]).real(),(C(0,1)*s2each[0]).imag(),(C(0,1)*s2each[1]).real(),(C(0,1)*s2each[1]).imag(),(C(0,1)*s2each[2]).real(),(C(0,1)*s2each[2]).imag(),(C(0,1)*s2each[3]).real(),(C(0,1)*s2each[3]).imag());
}
