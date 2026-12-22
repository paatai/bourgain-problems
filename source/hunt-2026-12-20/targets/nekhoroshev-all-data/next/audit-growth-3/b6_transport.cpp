// Resonant system (2.2), mu=1, on a chain with J links, any q<=6, nu=1,2, evaluated with a TRANSFER MATRIX (own method):
//   E exp(h w + h conj w) = Phi(a;h), one copy;  P=q+1;  R(a)_l = (P!)^2/P [h^{2P}] dPhi/d conj(a_l)          (nu=1)
//                                               R(a)_l = (P!)^2/P [h^{2P}] Phi dPhi/d conj(a_l)               (nu=2, eps=+-1)
// state S_r = sum_{j>=r} (net number of factors with angle theta_{M_j}); link r carries B_{-S}(alpha)B_{-S}(beta)B_{2S}(g),
// B_s(a;h) = sum_{k-k'=s} (ha)^k (h conj a)^{k'}/(k!k'!),  dB_s/d conj(a) = h B_{s+1}.
// usage: b6 test                          compare with exact values given on stdin
//        b6 run q nu J c dtau [taumax_factor]     eta=c/J
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <cstring>
#include <algorithm>
using namespace std;
typedef complex<double> cd;
static int q,P,D,Smax,J,nu; static double fac[40];
struct Pol{ cd c[15]; };
static inline void zero(Pol&a){ for(int i=0;i<=D;i++) a.c[i]=0; }
static inline void addmul(Pol&r,const Pol&a,const Pol&b){ for(int i=0;i<=D;i++){ double ar=a.c[i].real(),ai=a.c[i].imag(); if(ar==0&&ai==0) continue;
    for(int j=0;i+j<=D;j++){ double br=b.c[j].real(),bi=b.c[j].imag(); r.c[i+j]+=cd(ar*br-ai*bi,ar*bi+ai*br); } } }
static inline Pol mul(const Pol&a,const Pol&b){ Pol r; zero(r); addmul(r,a,b); return r; }
static inline cd top(const Pol&a,const Pol&b,int d){ cd s=0; for(int i=0;i<=d;i++) s+=a.c[i]*b.c[d-i]; return s; }
static Pol B(int s,cd a){ Pol r; zero(r); int t=abs(s); cd b=s>=0?a:conj(a); cd pw=1; for(int i=0;i<t;i++) pw*=b; double I=norm(a),x=1; for(int m=0;t+2*m<=D;m++){ r.c[t+2*m]=pw*x/(fac[m]*fac[m+t]); x*=I; } return r; }
static vector<Pol> Bt; static int bw; // Bt[l*bw+(s+off)]
static const int off=6;
static inline Pol& BB(int l,int s){ return Bt[l*bw+s+off]; }
static inline int Lz(int j){ return j; } static inline int La(int r){ return J+1+3*(r-1);} // r=1..J: alpha,beta,g
static vector<Pol> U,Dd,Gg,LL;
#define AT(X,j,S) X[(j)*(2*Smax+1)+(S)+Smax]
static void rhsR(const vector<cd>&a,vector<cd>&R){
  int n=4*J+1,w=2*Smax+1; bw=2*off+1; Bt.resize((size_t)n*bw); U.resize((size_t)(J+2)*w); Dd.resize((size_t)(J+2)*w); Gg.resize((size_t)(J+2)*w); LL.resize((size_t)(J+2)*w); R.assign(n,0);
  for(int l=0;l<n;l++){ int sm=(l<=J)?2*Smax+1:2*Smax+1; for(int s=-2*Smax;s<=sm;s++) BB(l,s)=B(s,a[l]); }
  for(int r=1;r<=J;r++) for(int S=-Smax;S<=Smax;S++){ int l=La(r); AT(LL,r,S)=mul(mul(BB(l,-S),BB(l+1,-S)),BB(l+2,2*S)); }
  for(int S=-Smax;S<=Smax;S++) AT(U,J,S)=BB(J,S);
  for(int j=J-1;j>=0;j--){ Pol V[7]; for(int T=-Smax;T<=Smax;T++) V[T+Smax]=mul(AT(LL,j+1,T),AT(U,j+1,T));
    for(int S=-Smax;S<=Smax;S++){ Pol x; zero(x); for(int T=-Smax;T<=Smax;T++) addmul(x,BB(j,S-T),V[T+Smax]); AT(U,j,S)=x; } }
  for(int S=-Smax;S<=Smax;S++) zero(AT(Dd,0,S)); AT(Dd,0,0).c[0]=1;
  for(int j=0;j<J;j++) for(int T=-Smax;T<=Smax;T++){ Pol x; zero(x); for(int S=-Smax;S<=Smax;S++) addmul(x,AT(Dd,j,S),BB(j,S-T)); AT(Gg,j,T)=x; AT(Dd,j+1,T)=mul(x,AT(LL,j+1,T)); }
  const Pol&Phi=AT(U,0,0); double c=fac[P]*fac[P]/P; Pol one; zero(one); one.c[0]=1; const Pol&W=nu==2?Phi:one;
  for(int j=0;j<=J;j++){ Pol g; zero(g);
    for(int T=-Smax;T<=Smax;T++){ if(j==J&&T) continue; Pol V; if(j==J) V=one; else V=mul(AT(LL,j+1,T),AT(U,j+1,T)); Pol x; zero(x); for(int S=-Smax;S<=Smax;S++) addmul(x,AT(Dd,j,S),BB(j,S-T+1)); addmul(g,x,V); }
    R[j]=c*top(g,W,D-1); }
  for(int r=1;r<=J;r++){ int l=La(r); Pol ga,gb,gg; zero(ga);zero(gb);zero(gg);
    for(int S=-Smax;S<=Smax;S++){ Pol K=mul(AT(Gg,r-1,S),AT(U,r,S)); Pol Kg=mul(K,BB(l+2,2*S)); addmul(ga,mul(Kg,BB(l+1,-S)),BB(l,-S+1)); addmul(gb,mul(Kg,BB(l,-S)),BB(l+1,-S+1)); addmul(gg,mul(mul(K,BB(l,-S)),BB(l+1,-S)),BB(l+2,2*S+1)); }
    R[l]=c*top(ga,W,D-1); R[l+1]=c*top(gb,W,D-1); R[l+2]=c*top(gg,W,D-1); }
}
static double gammaq(){ // value of kappa_{j,j-1} at I=1, by linearisation of the transfer matrix system
  vector<cd> a(4*J+1,1.0),R; for(int j=0;j<=J;j++) a[j]=0; double e=1e-7; a[0]=e; rhsR(a,R); return R[1].real()/e; }
static void setq(int qq){ q=qq; P=q+1; D=2*P; Smax=max(1,P/3); fac[0]=1; for(int i=1;i<40;i++) fac[i]=fac[i-1]*i; }
int main(int argc,char**argv){
  if(!strcmp(argv[1],"test")){ int qq,n; double worst=0; int cnt=0; while(scanf("%d %d %d",&qq,&J,&nu)==3){ setq(qq); n=4*J+1; vector<cd> a(n),R; vector<cd> ex(n); for(auto&z:a){double x,y; if(scanf("%lf %lf",&x,&y)!=2) return 1; z=cd(x,y);} for(auto&z:ex){double x,y; if(scanf("%lf %lf",&x,&y)!=2) return 1; z=cd(x,y);} rhsR(a,R); double m=0,e=0; for(int i=0;i<n;i++){ m=max(m,abs(ex[i])); e=max(e,abs(ex[i]-R[i])); } printf("q=%d J=%d nu=%d: relative difference to the exact values %.1e\n",q,J,nu,e/m); worst=max(worst,e/m); cnt++; } printf("%d tests, worst %.1e\n",cnt,worst); return 0; }
  setq(atoi(argv[2])); nu=atoi(argv[3]); J=atoi(argv[4]); double c=atof(argv[5]),dt=atof(argv[6]); double fact=argc>7?atof(argv[7]):1; double eta=c/J; int n=4*J+1;
  double gam=gammaq(); vector<cd> a(n,1.0),R; for(int j=0;j<=J;j++) a[j]=0; a[0]=eta; rhsR(a,R); double om1=0; om1=(R[La(J)]/a[La(J)]).real(); double om2=(R[0]/a[0]).real();
  auto F=[&](const vector<cd>&x,vector<cd>&y){ rhsR(x,R); for(int i=0;i<n;i++) y[i]=cd(0,-1)*(R[i]-(i<=J?om2:om1)*x[i])/gam; };
  vector<double> lam(J+2,0),f(J+1,0); for(int j=1;j<=J;j++){ lam[j]=2*j<=J?1:2.0*(J-j)/J; f[j]=f[j-1]+lam[j]; }
  double T=fact*J/40.0; long N=lround(ceil(T/dt)); dt=T/N; vector<cd> k1(n),k2(n),k3(n),k4(n),x(n);
  double mxN=0,mxK=0,mxPsi=0,mx310=0,mn311=1e300,mnG=1e300,mnGlate=1e300,mxF=0,mxm=0,mxlaw=0,X=0,Fv=0; double e2=eta*eta; long obs=max(1L,N/200);
  double line[6]; int nl=0;
  for(long s=0;s<=N;s++){
    if(s%obs==0||s==N){ F(a,k1); double tau=s*dt; vector<double> dPsi(J+1,0),psi(J+1,0); vector<cd> ze(J+1),dze(J+1); cd ph=1; ze[0]=a[0]; dze[0]=k1[0]; double ps=0;
      for(int r=1;r<=J;r++){ int l=La(r); auto dp=[&](int i){ return (conj(a[i])*k1[i]).imag()/norm(a[i]); }; double inc=dp(l)+dp(l+1)-2*dp(l+2); ps+=inc; dPsi[r]=ps; mxPsi=max(mxPsi,fabs(inc)*gam/(pow(J,q-1)*e2));
        cd u=a[l]/abs(a[l])*a[l+1]/abs(a[l+1])*pow(conj(a[l+2])/abs(a[l+2]),2); ph*=u; ze[r]=conj(ph)*a[r]; dze[r]=conj(ph)*k1[r]-cd(0,1)*ps*ze[r]; }
      double Fp=0,G=0,Gp=0,m=0,mass=0; X=0;Fv=0; for(int j=0;j<=J;j++){ double z2=norm(ze[j]); mass+=z2; X+=j*z2; Fv+=f[j]*z2; Fp+=f[j]*2*(conj(ze[j])*dze[j]).real(); if(2*j>=J-2) m+=z2; if(j){ G+=lam[j]*2*(conj(ze[j])*ze[j-1]).imag(); Gp+=lam[j]*2*(conj(dze[j])*ze[j-1]+conj(ze[j])*dze[j-1]).imag(); } }
      mx310=max(mx310,fabs(Fp-G)/((J*(double)J*e2+1.0/J/J)*e2)); mn311=min(mn311,(Gp-2*norm(ze[0])+8.0/J*m)/((J*e2+1.0/J/J)*e2)); mnG=min(mnG,G/e2); if(tau>=0.5) mnGlate=min(mnGlate,G/e2); mxF=max(mxF,Fv/e2); mxm=max(mxm,m/e2);
      vector<double> Tr(J+2,0); for(int r=J;r>=1;r--) Tr[r]=Tr[r+1]+norm(a[r]); double law=fabs(mass/e2-1); for(int r=1;r<=J;r++){ int l=La(r); law=max(law,fabs(norm(a[l])-1+Tr[r])/e2); law=max(law,fabs(norm(a[l+1])-1+Tr[r])/e2); law=max(law,fabs(norm(a[l+2])-1-2*Tr[r])/e2); } mxlaw=max(mxlaw,law);
      // cubic and higher part of the equation for zeta: R(low,z)-linear part
      vector<cd> b=a,Rf,Rl; rhsR(a,Rf); double rr=1e-5; for(int j=0;j<=J;j++) b[j]=a[j]*rr; rhsR(b,Rl); double nn=0; for(int j=0;j<=J;j++) nn+=norm(Rf[j]-Rl[j]/rr); mxN=max(mxN,sqrt(nn)/(pow(J,q-1)*eta*e2)); }
    if(s==N) break;
    F(a,k1); for(int i=0;i<n;i++) x[i]=a[i]+0.5*dt*k1[i]; F(x,k2); for(int i=0;i<n;i++) x[i]=a[i]+0.5*dt*k2[i]; F(x,k3); for(int i=0;i<n;i++) x[i]=a[i]+dt*k3[i]; F(x,k4); for(int i=0;i<n;i++) a[i]+=dt/6*(k1[i]+2.0*k2[i]+2.0*k3[i]+k4[i]);
  }
  // kappa at the final actions
  { vector<cd> b(n),Rl; double e=1e-6; int mid=J/2; double k1m=0,k2m=0; for(int i=J+1;i<n;i++) b[i]=abs(a[i]); int js[4]={0,1,mid,J-1}; for(int t=0;t<4;t++){ for(int j=0;j<=J;j++) b[j]=0; b[js[t]]=e; rhsR(b,Rl); for(int l=0;l<=J;l++){ int s=abs(l-js[t]); double k=(Rl[l]/e).real(); if(s==1) k1m=max(k1m,fabs(k-gam)/(e2*pow(J,q-2))); if(s>=2) k2m=max(k2m,fabs(k)/(pow(J,q-4))); } } mxK=k1m;
    printf("q=%d nu=%d J=%d eta=%g/J gamma=%.6g gamma/J^(q-2)=%.4g | X(t*)/(J eta^2/160)=%.3f F: %.3f | constants: N/(J^(q-1)eta^3)=%.3g dPsi/(J^(q-1)eta^2)=%.3g |k_1-gam|/(eta^2J^(q-2))=%.3g k_2/J^(q-4)=%.3g (3.10)C=%.3g (3.11)C=%.3g | min G/eta^2 all %.3f, tau>=1/2 %.3f, max F/(3J/40)=%.3f max m=%.2e | laws %.1e\n",q,nu,J,c,gam,gam/pow(J,q-2),X/(J*e2/160),Fv/(J*e2/160),mxN,mxPsi,k1m,k2m,mx310,-mn311,mnG,mnGlate,mxF/(3*J/40.0),mxm,mxlaw); fflush(stdout); }
}
