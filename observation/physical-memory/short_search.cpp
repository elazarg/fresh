// Enumerate obstructions to stationary delays or two clocks. See SHORT.md, GEOMETRY.md and LOOP.md.
// Run from short_check.py --full or loop_check.py. Output uses landing rank as the value.
#include <algorithm>
#include <array>
#include <bit>
#include <cassert>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iostream>
#include <numeric>
#include <random>
#include <string_view>
#include <utility>
#include <vector>
using namespace std;

#ifdef NDEBUG
#error "The certificate checks require assertions."
#endif
constexpr int N=10;
using Mask = unsigned;
using Adj = array<Mask,N>;
constexpr Mask bit(int i) { return 1u << i; }
struct Bits {
    Mask m;
    Bits begin() const { return *this; }
    Bits end() const { return {0}; }
    bool operator!=(Bits b) const { return m!=b.m; }
    int operator*() const { return countr_zero(m); }
    void operator++() { m &= m-1; }
};
template<size_t L> void close(array<Mask,L>& g, int n) {
    for(int k=0;k<n;k++) if(g[k])
        for(int i=0;i<n;i++) if(g[i]&bit(k)) g[i]|=g[k];
}

// Feasibility of Ax <= b with x >= 0. All rows integral. The dictionary
// is basic = (rhs - matrix * nonbasic) / denominator. Bland's rule.
struct LP {
    using Int = int64_t;
    struct Row { array<Int,N+1> a; int basic; };
    vector<Row> rows;
    array<Int,N> solution{};
    int width=0;
    void add(const array<int,N>& coeff, int rhs) {
        Row r{};
        for(int j=0;j<width;j++) r.a[j]=coeff[j];
        r.a[width]=rhs;
        r.basic=width+rows.size();
        rows.push_back(r);
    }
    bool feasible() {
        array<int,N> nonbasic;
        iota(nonbasic.begin(),nonbasic.end(),0);
        Int den=1;
        for(;;) {
            Row *p=nullptr;
            for(auto& r:rows) if(r.a[width]<0 && (!p || r.basic<p->basic)) p=&r;
            if(!p) {
                // Recover a feasible solution scaled by the common denominator.
                solution.fill(0);
                for(auto& r:rows) if(r.basic<width) solution[r.basic]=r.a[width];
                return true;
            }
            int j=-1;
            for(int k=0;k<width;k++) if(p->a[k]<0 && (j<0 || nonbasic[k]<nonbasic[j])) j=k;
            if(j<0) return false;
            const Int pivot=-p->a[j];
            for(auto& r:rows) if(&r!=p) {
                const Int c=r.a[j];
                if(!c && pivot==den) continue;
                for(int k=0;k<=width;k++) if(k!=j) {
                    // Keep entries within 10^9, so even the pre-division
                    // sum of products fits a signed 64-bit integer.
                    Int z=r.a[k]*pivot+c*p->a[k];
                    assert(z%den==0);
                    r.a[k]=z/den;
                    assert(abs(r.a[k]) <= 1'000'000'000);
                }
            }
            for(int k=0;k<=width;k++) p->a[k]=(k==j ? -den : -p->a[k]);
            den=pivot; swap(p->basic,nonbasic[j]);
        }
    }
};

struct Cell {
    Mask writes=0;
    Adj edges{}; // only consecutive mo, external rf, and fr to the next landing
    array<int,N> rf{}, rank{};
};
struct Cycle {
    array<int,N> ops{};
    int len=0; // issue to effective +, effective to issue -, alternately
};
struct Search {
    int n=0, nt=0, nc=0;
    int th[N], loc[N], len[N], first[N], ch[N], from[N], to[N];
    Mask singles=0, heads=0, tails=0, writes=0, group[N];
    Adj po{}, edges{}, ext{};
    vector<Cell> models[N];
    Cell const* chosen[N];
    vector<Cycle> cycles;
    LP lp;
    long long layouts=0, tuples=0, cyclic=0, mobile=0, failed=0;
    bool trim=true;
    // Plane mode (COMPACT.md): one delay per thread and cell, and every
    // execution possible with some such delays must be placed in the plane.
    bool plane=false, line=false, symmetric=false; // --symmetric stops at any undirected metric
    int part=0, parts=1;
    long long nontrivial=0;
    mt19937_64 random{12345};
    // Independently check successful LP tables using the original edges, without
    // relying on the cycle enumeration. Scale by n+1 to fit a unit gap per edge.
    void certify() const {
        using Int=LP::Int;
        constexpr Int inf=Int(1)<<54;
        Int distance[2*N][2*N];
        const int size=nt+nc;
        for(int i=0;i<size;i++) {
            fill(distance[i],distance[i]+size,inf);
            distance[i][i]=0;
        }
        for(int j=0;j<lp.width;j++) {
            assert(lp.solution[j]>=0);
            distance[from[j]][to[j]]=lp.solution[j];
            if(plane || symmetric) distance[to[j]][from[j]]=lp.solution[j];
        }
        for(int k=0;k<size;k++) for(int i=0;i<size;i++) for(int j=0;j<size;j++)
            distance[i][j]=min(distance[i][j],distance[i][k]+distance[k][j]);
        for(int j=0;j<lp.width;j++) assert(distance[from[j]][to[j]]==lp.solution[j]);
        Int t[N]{}, shift[N];
        for(int i=0;i<n;i++) shift[i]=(n+1)*lp.solution[ch[i]]*((writes&bit(i)) ? 1:-1);
        for(int step=0;step<n;step++) {
            bool change=false;
            for(int i=0;i<n;i++) {
                auto raise=[&](int j,Int x) { if(t[j]<x) { t[j]=x; change=true; } };
                if(!(tails&bit(i))) raise(i+1,t[i]+1);
                for(int j:Bits{edges[i]}) raise(j,t[i]+shift[i]-shift[j]+1);
            }
            if(!change) return;
        }
        assert(false);
    }
    void paths(int idx,int v,Mask seen,array<int,N>& row) {
        if(v==to[idx]) { lp.add(row,0); return; }
        for(int j=0;j<lp.width;j++) if(j!=idx && (from[j]==v || ((plane || symmetric) && to[j]==v))) {
            const int next=from[j]==v ? to[j]:from[j];
            if(seen&bit(next)) continue;
            row[j]=-1;
            paths(idx,next,seen|bit(next),row);
            row[j]=0;
        }
    }
    int sign(const Cycle& c,int k) const {
        return ((writes&bit(c.ops[k]))!=0) == (k%2==0) ? 1:-1;
    }
    // Points in the plane that make every cycle sum negative, by random descent.
    bool drawn() {
        const int dims=2*(nt+nc), width=lp.width;
        vector<array<double,N>> rows(cycles.size());
        for(size_t c=0;c<cycles.size();c++) {
            rows[c].fill(0);
            for(int k=0;k<cycles[c].len;k++) rows[c][ch[cycles[c].ops[k]]]+=sign(cycles[c],k);
        }
        array<double,4*N> best,x,y;
        auto worst=[&] {
            double d[N],mean=0,top=-1e9;
            for(int j=0;j<width;j++) {
                d[j]=hypot(y[2*from[j]]-y[2*to[j]],y[2*from[j]+1]-y[2*to[j]+1]);
                mean+=d[j]/width;
            }
            for(auto& r:rows) {
                double sum=0;
                for(int j=0;j<width;j++) sum+=r[j]*d[j];
                top=max(top,sum);
            }
            return top/mean;
        };
        normal_distribution<double> gauss;
        for(int restart=0;restart<40;restart++) {
            double value=1e9, step=.5;
            for(int i=0;i<60;i++) {
                for(int a=0;a<dims;a++) y[a]=gauss(random);
                const double z=worst();
                if(z<-1e-5) return true;
                if(z<value) { value=z; best=y; }
            }
            x=best;
            for(int i=0;i<1500 && step>1e-7;i++) {
                const bool one=random()%3; const int point=random()%(nt+nc);
                for(int a=0;a<dims;a++) y[a]=x[a]+(one && a/2!=point ? 0:step*gauss(random));
                const double z=worst();
                if(z<-1e-5) return true;
                if(z<value) { value=z; x=y; step*=1.3; } else step*=.97;
            }
        }
        return false;
    }
    bool stationary() {
        bool uniform=true;
        lp.rows.clear();
        for(auto& c:cycles) {
            array<int,N> row{};
            int sum=0;
            for(int k=0;k<c.len;k++) {
                int e=c.ops[k];
                int inc=sign(c,k);
                row[ch[e]]+=inc; sum+=inc;
            }
            if(sum>=0) uniform=false;
            lp.add(row,-1);
        }
        if(uniform) { lp.solution.fill(1); return true; }
        // Complete the observed directed channels by shortest paths.
        for(int j=0;j<lp.width;j++) {
            array<int,N> row{};
            row[j]=1;
            paths(j,from[j],bit(from[j]),row);
        }
        return lp.feasible();
    }
    void walks(Cycle& path,Mask seen,int previous) {
        for(int dst:Bits{ext[previous]&~seen}) {
            path.ops[path.len++]=dst;
            if(po[dst]&bit(path.ops[0])) cycles.push_back(path);
            Mask next=po[dst]&~seen&~(bit(path.ops[0]+1)-1);
            for(int src:Bits{next}) {
                path.ops[path.len++]=src;
                walks(path,seen|bit(dst)|bit(src),src);
                --path.len;
            }
            --path.len;
        }
    }
    void prepare() {
        lp.width=0;
        ext=edges;
        close(ext,n);
        cycles.clear();
        for(int a=0;a<n;a++) {
            int x=th[a],y=nt+loc[a];
            if(!plane && !symmetric && !(writes&bit(a))) swap(x,y);
            int j=0;
            while(j<lp.width && (from[j]!=x || to[j]!=y)) ++j;
            if(j==lp.width) { from[j]=x;to[j]=y;++lp.width; }
            ch[a]=j;
            if(heads&bit(a)) continue;
            Cycle p;
            p.ops[p.len++]=a;
            walks(p,bit(a),a);
        }
        assert(!cycles.empty());
    }
    bool physically_possible() const {
        // Issue nodes 0..n-1 and write landings n..2n-1. FORWARD.md.
        array<Mask,2*N> reach{};
        for(int i=0;i<n;i++) {
            reach[i]=po[i];
            if(writes&bit(i)) {
                reach[i]|=bit(n+i);
                reach[n+i]=(edges[i]&~writes)|((edges[i]&writes)<<n);
            }
        }
        close(reach,2*n);
        for(int i=0;i<n;i++) {
            if(reach[i]&bit(i)) return false;
            for(int j:Bits{edges[i]&writes}) {
                if(writes&bit(i)) { if(reach[j]&bit(n+i)) return false; }
                else if(reach[n+j]&bit(i)) return false;
            }
        }
        return true;
    }
    void report() {
        for(int i=0;i<n;i++) {
            const auto& c=*chosen[loc[i]];
            int rank=(writes&bit(i)) ? c.rank[i] : c.rf[i]<0 ? 0 : c.rank[c.rf[i]];
            if(i) cout << ((heads&bit(i)) ? " | " : " ");
            cout << ((writes&bit(i)) ? 'W':'R') << char('a'+loc[i]) << rank;
        }
        cout << '\n';
    }
    // Two null coordinates, as in line_check.py. In each coordinate store
    // reflexive reachability. An issue and its own landing may coincide.
    using Graph=array<Mask,2*N>;
    struct Demand { int src,dst; bool strict; };
    Demand demands[2*N];
    int count=0;
    void check_line(const Graph& a,const Graph& b) const {
        // Coordinates are minus the size of the reachable set. Check all
        // the original observations, including the full landing order.
        auto compare=[&](int u,int v) {
            int p=popcount(a[u])-popcount(a[v]), q=popcount(b[u])-popcount(b[v]);
            return min(p,q);
        };
        for(int i=0;i<n;i++) {
            if(!(tails&bit(i))) assert(compare(i,i+1)>0);
            const auto& c=*chosen[loc[i]];
            if(writes&bit(i)) {
                assert(compare(i,n+i)==0);
                for(int j:Bits{c.writes})
                    if(c.rank[i]<c.rank[j]) assert(compare(n+i,n+j)>0);
            } else {
                int seen=-1;
                for(int w:Bits{c.writes}) {
                    if((th[w]==th[i] && w<i) || compare(n+w,i)>=0)
                        if(seen<0 || c.rank[w]>c.rank[seen]) seen=w;
                }
                assert(seen==c.rf[i]);
            }
        }
    }
    bool extend(const Graph& left,const Graph& right,int idx) {
        if(idx==count) { check_line(left,right); return true; }
        auto [u,v,strict]=demands[idx];
        if((left[u]|right[u])&bit(v)) return extend(left,right,idx+1);
        auto add=[&](const Graph& g,const Graph& other) {
            if(strict) {
                if(g[v]&bit(u)) return false;
            } else {
                for(int k:Bits{g[v]&~(bit(u)|bit(v))}) if(g[k]&bit(u)) return false;
            }
            Graph next=g;
            for(int k=0;k<2*n;k++) if(g[k]&bit(u)) next[k]|=g[v];
            return extend(next,other,idx+1);
        };
        // The two coordinates can be exchanged.
        return add(left,right) || (idx>0 && add(right,left));
    }
    bool two_clocks() {
        Graph reach{};
        count=0;
        for(int i=0;i<n;i++) {
            reach[i]=po[i]|bit(i);
            if(writes&bit(i)) {
                reach[i]|=bit(n+i);
                reach[n+i]=bit(n+i)|(edges[i]&~writes)|((edges[i]&writes)<<n);
            }
            // A read misses the next write, or the next issue cannot
            // signal the preceding landing. At most one demand per op.
            for(int j:Bits{edges[i]&writes})
                demands[count++]=(writes&bit(i)) ? Demand{n+i,j,true}:Demand{i,n+j,true};
        }
        for(int i:Bits{writes}) demands[count++]={n+i,i,false};
        close(reach,2*n);
        return extend(reach,reach,0);
    }
    void candidate() {
        ++tuples;
        Adj a{};
        for(int i=0;i<n;i++) a[i]=po[i]|edges[i];
        close(a,n);
        for(int i=0;i<n;i++) if(!(a[i]&bit(i))) return;
        if(line && a[0]!=bit(n)-1) return;
        if(line) for(int i=1;i<n;i++) if(!(a[i]&1)) return;
        ++cyclic;
        if(!physically_possible()) return;
        ++mobile;
        if(line) {
            if(!two_clocks()) { ++failed; report(); }
            return;
        }
        prepare();
        if(plane) {
            // If every cycle sum is negative at equal delays, put all threads
            // at one point and all cells at another.
            bool equal=true;
            for(auto& c:cycles) {
                int sum=0;
                for(int k=0;k<c.len;k++) sum+=sign(c,k);
                equal=equal && sum<0;
            }
            if(equal) return;
            ++nontrivial;
            if(!stationary()) return;
            certify();
            if(drawn()) return;
        }
        else if(stationary()) { certify(); return; }
        ++failed;
        report();
    }
    void combine(int k) {
        if(k==nc) { candidate(); return; }
        for(auto& m:models[k]) {
            chosen[k]=&m;
            writes=(writes&~group[k])|m.writes;
            for(int i:Bits{group[k]}) edges[i]=m.edges[i];
            combine(k+1);
        }
    }
    // Enumerate coherent local histories by merging the per-thread orders.
    // Between writes, tied reads are sorted by index. Sort singleton writes too.
    void merge(int k,Mask todo,int prev,Mask reads,int rank,Cell state) {
        if(!todo) {
            if(line && n==N && !(group[k]&~state.writes)) return;
            if(reads&tails) return;
            if(prev<0 || ((tails&bit(prev))&&!state.edges[prev])) return;
            models[k].push_back(state);
            return;
        }
        int last=-1;
        for(int i:Bits{todo}) {
            if(th[i]==last) continue;
            last=th[i];
            if(!(singles&bit(i)) && reads<bit(i)) {
                bool external=prev>=0 && th[prev]!=th[i];
                if(external || !(heads&bit(i))) {
                    Cell now=state;
                    if(external) now.edges[prev]|=bit(i);
                    now.rf[i]=prev;
                    merge(k,todo^bit(i),prev,reads|bit(i),rank,now);
                }
            }
            if((heads&bit(i)) && prev<0 && !reads) continue;
            if((singles&bit(i)) && (todo&singles&(bit(i)-1))) continue;
            // Close the preceding version. A thread-final write in a
            // shortest outcome must be read before the next landing.
            // At smaller sizes its reader could have been deleted.
            if(trim && n==N && prev>=0 && (tails&bit(prev)) && !state.edges[prev]) continue;
            Cell now=state;
            now.writes|=bit(i);
            now.rank[i]=rank+1;
            if(prev>=0) now.edges[prev]|=bit(i);
            for(int r:Bits{reads}) now.edges[r]|=bit(i);
            merge(k,todo^bit(i),i,0,rank+1,now);
        }
    }
    void layout() {
        for(int k=0;k<nc;k++) {
            Mask g=group[k];
            if(popcount(g&~singles)<2) return;
            int a=countr_zero(g);
            if(!(g&~(po[a]|bit(a)))) return;
        }
        ++layouts;
        if(plane && (layouts%parts!=part || nc<3 || nt-popcount(singles)<3)) return;
        for(int k=0;k<nc;k++) {
            models[k].clear();
            merge(k,group[k],-1,0,0,Cell{});
            if(models[k].empty()) return;
        }
        combine(0);
    }
    void locations(int i) {
        if(i==n) { if(nc>=2) layout(); return; }
        int lo=0,t=th[i];
        // For equal length threads keep only nondecreasing location strings.
        if(t && len[t]==len[t-1] && equal(loc+first[t],loc+i,loc+first[t-1])) lo=loc[i-len[t]];
        for(int k=lo;k<=nc && k<(n-popcount(singles))/2;k++) {
            bool fresh=k==nc;
            loc[i]=k;
            group[k]|=bit(i);
            nc+=fresh;
            locations(i+1);
            nc-=fresh;
            group[k]^=bit(i);
        }
    }
    void shapes(int i,int top) {
        if(i==n) {
            if(nt<2 || len[1]<2) return;
            heads=tails=singles=0;
            for(int t=0;t<nt;t++) {
                int end=first[t]+len[t];
                heads|=bit(first[t]); tails|=bit(end-1);
                if(len[t]==1) singles|=bit(first[t]);
                for(int a=first[t];a<end;a++) { th[a]=t; po[a]=bit(end)-bit(a+1); }
            }
            fill(group,group+N,0);
            locations(0);
            return;
        }
        for(int s=min(n-i,top);s;s--) {
            first[nt]=i;len[nt++]=s;
            shapes(i+s,s); --nt;
        }
    }
    void run() {
        shapes(0,n-2);
        cerr<<n<<" layouts "<<layouts<<" tuples "<<tuples<<" cyclic "<<cyclic<<" mobile "<<mobile<<" fail "<<failed<<'\n';
    }
};
int main(int argc,char** argv) {
    if(argc==3 && string_view(argv[1])=="--line") {
        Search s;
        s.line=true;
        s.n=atoi(argv[2]);
        assert(s.n>=4 && s.n<=N);
        s.run();
        return 0;
    }
    if(argc==5 && string_view(argv[1])=="--plane") { // size, part, parts
        Search s;
        s.trim=false; s.plane=true;
        s.n=atoi(argv[2]); s.part=atoi(argv[3]); s.parts=atoi(argv[4]);
        assert(s.n>=4 && s.n<=N && 0<=s.part && s.part<s.parts);
        s.run();
        cerr<<"nontrivial "<<s.nontrivial<<'\n';
        return 0;
    }
    int hi=argc>1 ? atoi(argv[1]):N;
    assert(hi>=4 && hi<=N && argc<=3);
    assert(argc<3 || string_view(argv[2])=="--untrimmed" || string_view(argv[2])=="--symmetric");
    for(int n=4;n<=hi;n++) {
        Search s;
        s.trim=argc<3;
        s.symmetric=argc==3 && string_view(argv[2])=="--symmetric";
        s.n=n;s.run();
    }
}
