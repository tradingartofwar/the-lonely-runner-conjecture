#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <vector>
using I=long long;
using namespace std;
struct Fraction {I p,q;};
bool less_f(Fraction a,Fraction b){return (__int128)a.p*b.q<(__int128)b.p*a.q;}
bool safe(const vector<int>&v,I p,I q){ for(int u:v){I z=u*p%q;if(19*min(z,q-z)<q)return false;}return true; }
// Endpoints in the scaled coordinate 19t. For a safe test point a/b
// use the single closed safe band of each speed containing that point.
int last_exception(const vector<int>&vs,int a,int b){
 Fraction left{0,1},right{19,1};
 for(I u:vs){
   const I f=u*a/b,r=u*a%b;
   if(19*min(r,b-r)<b) return -1;
   Fraction lo{19*f+1,u}, hi{19*f+18,u};
   if(less_f(left,lo))left=lo;
   if(less_f(hi,right))right=hi;
 }
 const I diff=right.p*left.q-left.p*right.q;
 if(diff<=0)return -1;
 // A gap of length 2/(19*y) cannot cover the closed interval at equality.
 return int((2*left.q*right.q-1)/diff);
}
int slot(int x) {int a=x%37;return min(a,37-a);}
int main(){
 vector<int> orig;for(int a=1;a<=17;a++)orig.push_back(a);orig.push_back(19);
 vector<Fraction> candidates={{1,18},{1,17},{1,19}};
 for(int q=2;q<=105;q++)for(int p=1;2*p<=q;p++)if(gcd(p,q)==1)candidates.push_back({p,q});
 I nodes=0,leaves=0,exact=0;int maxy=0,largest_small=0,failed=0;
 for(int x=1;x<=866;x++){
   int i=slot(x);if(i==0)continue;
   for(int j=1;j<=18;j++)if(j!=i){
     nodes++;
     vector<int> c{x};
     for(int a:orig)if(slot(a)!=i&&slot(a)!=j)c.push_back(a);
     int limit=-1;
     for(auto t:candidates){
       int k=last_exception(c,t.p,t.q);
       if(k>=0&&(limit<0||k<limit))limit=k;
       if(limit>=0&&limit<=max(100,x+40))break;
     }
     if(limit<0){cerr<<"no interval "<<x<<" "<<j<<"\n";return 1;}
     largest_small=max(largest_small,limit);
     for(int y=x;y<=limit;y++)if(slot(y)==j){
       maxy=max(y,maxy);leaves++;
       c.push_back(y);
       bool ok=false;
       for(auto t:candidates)if(safe(c,t.p,t.q)){ok=true;break;}
       if(!ok){
         exact++;
         // A nonempty feasible component has a boundary of an opponent;
         // reflection t->1-t implies checking the whole period with + suffices.
         for(int v:c){for(int k=0;k<v;k++)if(safe(c,19LL*k+1,19LL*v)){ok=true;break;}if(ok)break;}
       }
       if(!ok){cerr<<"failed "<<x<<" "<<y<<"\n";failed++;}
       c.pop_back();
     }
   }
 }
 cout<<"x/residue nodes "<<nodes<<", explicit leaves "<<leaves<<", high-denominator lookups "<<exact<<", maximum leaf speed "<<maxy<<", largest one-speed cutoff "<<largest_small<<", failed "<<failed<<"\n";
 return failed!=0;
}
