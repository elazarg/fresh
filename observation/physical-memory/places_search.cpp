// Two finite searches for PLACES.md. Run from places_check.py.
//
//   places_search places N Q [part parts]
//     Histories with N operations and complete landing orders that fit Q equidistant points,
//     all at rest, and not Q-1. Prints them. The last column counts the hits.
//   places_search compare N [part parts]
//     Outcomes with N operations and reads alone that could test AC > AB for three given threads.
//     Prints those that no table below with AC <= AB allows.
//
// All distances are integers. A history fits a placement when no cycle has a sum >= 0. We multiply the
// distances by N+1 and ask for a gap of one on every edge. This is the same condition, since every
// cycle contains a strict edge and has at most N edges.
#include <algorithm>
#include <array>
#include <cstdio>
#include <cstdlib>
#include <functional>
#include <map>
#include <set>
#include <string>
#include <vector>
using namespace std;
constexpr int M=12;
using Table = array<array<int,6>,6>;
struct Cell { vector<array<int,2>> edges; vector<int> version; unsigned before=0, after=0; };
using Place = array<int,2*M>;             // site of each thread, then of each register

int n, nt, nr, part=0, parts=1;
int th[M], loc[M], len[M], start[M];
bool wr[M];
vector<int> on[M];                        // the operations on each register
long long layouts=0, placements=0, tried=0, fitted=0, hits=0;

int last(int t) { return start[t]+len[t]-1; }

// All coherent histories of one register: an order of its writes and a source for each read.
// Histories with the same read sources go into the same group.
vector<vector<Cell>> histories(int r, bool ordered) {
    vector<int> w, rd;
    for(int a:on[r]) (wr[a] ? w:rd).push_back(a);
    map<vector<int>,vector<Cell>> groups;
    do {
        bool ok=true;
        for(size_t i=0;i<w.size();i++) for(size_t j=i+1;j<w.size();j++)
            if(th[w[i]]==th[w[j]] && w[i]>w[j]) ok=false;
        if(!ok) continue;
        vector<int> v(n,0);
        for(size_t i=0;i<w.size();i++) v[w[i]]=i+1;
        const int base=w.size()+1;
        long long total=1;
        for(size_t i=0;i<rd.size();i++) total*=base;
        for(long long c=0;c<total;c++) {
            long long x=c;
            for(int a:rd) { v[a]=x%base; x/=base; }
            bool good=true;
            for(int a:on[r]) for(int b:on[r]) if(a<b && th[a]==th[b] && (wr[b] ? v[a]>=v[b]:v[a]>v[b])) good=false;
            if(!good) continue;
            Cell h;
            h.version=v;
            for(size_t i=0;i+1<w.size();i++) h.edges.push_back({w[i],w[i+1]});
            vector<int> key;
            for(int a:rd) {
                key.push_back(v[a] ? w[v[a]-1]:-1);
                if(v[a] && th[w[v[a]-1]]!=th[a]) h.edges.push_back({w[v[a]-1],a});
                if(v[a]<(int)w.size()) h.edges.push_back({a,w[v[a]]});
            }
            if(ordered) for(int a:w) key.push_back(a);
            for(auto [a,b]:h.edges) { h.after|=1u<<a; h.before|=1u<<b; }
            groups[key].push_back(h);
        }
    } while(next_permutation(w.begin(),w.end()));
    vector<vector<Cell>> out;
    for(auto& g:groups) out.push_back(g.second);
    return out;
}
bool fits(const vector<const Cell*>& h, const int* shift) {
    int t[M]={};
    for(int round=0;round<=n;round++) {
        bool changed=false;
        for(int a=0;a+1<n;a++) if(th[a]==th[a+1]) {
            const int v=t[a]+(n+1)*(shift[a+1]-shift[a])+1;
            if(v>t[a+1]) { t[a+1]=v; changed=true; }
        }
        for(auto* c:h) for(auto [a,b]:c->edges) if(t[a]+1>t[b]) { t[b]=t[a]+1; changed=true; }
        if(!changed) return true;
    }
    return false;
}
void shifts(const Place& p, const Table& d, int* s) {
    for(int a=0;a<n;a++) { const int x=d[p[th[a]]][p[nt+loc[a]]]; s[a]=wr[a] ? x:-x; }
}
// Calls f on one choice from each list until it returns true.
template<class T,class F> bool any_choice(const vector<vector<T>>& lists, F f) {
    vector<const T*> pick(lists.size());
    vector<size_t> i(lists.size(),0);
    for(;;) {
        for(size_t r=0;r<lists.size();r++) pick[r]=&lists[r][i[r]];
        if(f(pick)) return true;
        size_t r=0;
        while(r<lists.size() && ++i[r]==lists[r].size()) i[r++]=0;
        if(r==lists.size()) return false;
    }
}
void placed(int count, int sites, int i, int used, Place& p, const function<void(int)>& f) {
    if(i==count) { f(used); return; }
    for(int v=0;v<=used && v<sites;v++) { p[i]=v; placed(count,sites,i+1,max(used,v+1),p,f); }
}
void show(const vector<const Cell*>& h) {
    string s;
    for(int a=0;a<n;a++) {
        if(a) s+= th[a]!=th[a-1] ? " | ":" ";
        s+= wr[a] ? 'W':'R'; s+="xyzuvw"[loc[a]]; s+=char('0'+h[loc[a]]->version[a]);
    }
    puts(s.c_str());
}
template<class F> void each_kind(F f) {
    for(unsigned m=0;m<(1u<<n);m++) {
        bool ok=true;
        for(int a=0;a<n;a++) wr[a]=m>>a&1;
        // A thread with one read is idle: put it at its register and let it wait for the write.
        for(int t=0;t<nt;t++) if(len[t]==1 && !wr[start[t]]) ok=false;
        for(int r=0;r<nr;r++) if(none_of(on[r].begin(),on[r].end(),[](int a) { return wr[a]; })) ok=false;
        if(ok) f(m);
    }
}

// ---------------------------------------------------------------- equidistant points
int Q;
Table apart;
void places() {
    vector<Place> sites, fewer;
    vector<unsigned> single;               // operations that are alone between their two sites
    Place p{};
    placed(nt+nr,Q,0,0,p,[&](int used) {
        if(used<Q) return;
        // Its own waiting time makes up for the distance of a thread with a single write.
        for(int t=0;t<nt;t++) if(len[t]==1 && p[t]!=p[nt+loc[start[t]]]) return;
        int count[6][6]={}, who[6][6]={};
        for(int a=0;a<n;a++) {
            const int x=min(p[th[a]],p[nt+loc[a]]), y=max(p[th[a]],p[nt+loc[a]]);
            ++count[x][y]; who[x][y]=a;
        }
        unsigned u=0;
        // Two sites without an operation between them can be merged.
        for(int x=0;x<Q;x++) for(int y=x+1;y<Q;y++) {
            if(!count[x][y]) return;
            if(count[x][y]==1) u|=1u<<who[x][y];
        }
        sites.push_back(p); single.push_back(u);
    });
    if(sites.empty()) return;
    ++layouts; placements+=sites.size();
    placed(nt+nr,Q-1,0,0,p,[&](int) { fewer.push_back(p); });
    unsigned heads=0, tails=0;
    for(int t=0;t<nt;t++) { heads|=1u<<start[t]; tails|=1u<<last(t); }
    each_kind([&](unsigned w) {
        vector<vector<Cell>> all;
        set<vector<vector<int>>> seen;
        for(size_t i=0;i<sites.size();i++) {
            // Merging two sites sets one delay to zero if a single operation connects them. That
            // can only hurt a cycle entering a write from its register and leaving by its thread,
            // or entering a read from its thread and leaving by its register.
            const unsigned uw=single[i]&w, ur=single[i]&~w;
            if((uw&tails) || (ur&heads)) continue;
            if(all.empty()) for(int r=0;r<nr;r++) {
                all.emplace_back();
                for(auto& g:histories(r,true)) all.back().push_back(g[0]);
            }
            vector<vector<Cell>> left(nr);
            bool dead=false;
            for(int r=0;r<nr && !dead;r++) {
                unsigned here=0;
                for(int a:on[r]) here|=1u<<a;
                for(auto& c:all[r]) if(!(uw&here&~c.before) && !(ur&here&~c.after)) left[r].push_back(c);
                dead=left[r].empty();
            }
            if(dead) continue;
            int s[M];
            shifts(sites[i],apart,s);
            any_choice(left,[&](const vector<const Cell*>& h) {
                ++tried;
                if(!fits(h,s)) return false;
                ++fitted;
                vector<vector<int>> key;
                for(auto* c:h) key.push_back(c->version);
                if(!seen.insert(key).second) return false;
                for(auto& q:fewer) { int z[M]; shifts(q,apart,z); if(fits(h,z)) return false; }
                ++hits; show(h);
                return false;
            });
        }
    });
}

// ---------------------------------------------------------------- AC > AB with reads alone
struct Space { int size; Table d; };
vector<Space> spaces;
void compare() {
    int big=0;
    while(big<nt && len[big]>1) ++big;     // the threads whose position matters
    if(big<3) return;
    ++layouts;
    const int count=big+nr;
    each_kind([&](unsigned) {
        vector<vector<vector<Cell>>> all(nr);
        for(int r=0;r<nr;r++) {
            for(auto& g:histories(r,false)) {
                // A first read of 0 can move to the distant past. A last write that nobody reads
                // can move to the distant future. A shortest test has neither.
                bool ok=true;
                for(int a:on[r]) {
                    const int v=g[0].version[a];
                    if(!wr[a] && a==start[th[a]] && !v) ok=false;
                    if(wr[a] && a==last(th[a])) ok&=any_of(on[r].begin(),on[r].end(),
                        [&](int b) { return !wr[b] && g[0].version[b]==v; });
                }
                if(ok) all[r].push_back(g);
            }
            if(all[r].empty()) return;
        }
        any_choice(all,[&](const vector<const vector<Cell>*>& pick) {
            vector<vector<Cell>> orders;
            for(auto* g:pick) orders.push_back(*g);
            ++tried;
            // Which of the roles (A,B,C) are still open?
            set<array<int,3>> roles;
            for(int a=0;a<big;a++) for(int b=0;b<big;b++) for(int c=0;c<big;c++)
                if(a!=b && a!=c && b!=c) roles.insert({a,b,c});
            for(size_t k=0;k<spaces.size();k++) {
                const auto& [size,d]=spaces[k];
                bool yes=false;            // possible in the two-point space with A = B != C?
                Place p{}, full{};
                long long total=1;
                for(int i=0;i<count;i++) total*=size;
                for(long long c=0;c<total && !roles.empty();c++) {
                    long long x=c;
                    for(int i=0;i<count;i++) { p[i]=x%size; x/=size; }
                    if(k && none_of(roles.begin(),roles.end(),
                                    [&](auto& r) { return d[p[r[0]]][p[r[2]]]<=d[p[r[0]]][p[r[1]]]; })) continue;
                    for(int i=0;i<big;i++) full[i]=p[i];
                    for(int r=0;r<nr;r++) full[nt+r]=p[big+r];
                    int s[M];
                    shifts(full,d,s);
                    if(!any_choice(orders,[&](const vector<const Cell*>& h) { return fits(h,s); })) continue;
                    yes=true;
                    erase_if(roles,[&](auto& r) { return d[p[r[0]]][p[r[2]]]<=d[p[r[0]]][p[r[1]]]; });
                }
                if(!yes && !k) return false;
                if(roles.empty()) return false;
                if(!k) ++fitted;
            }
            ++hits;
            vector<const Cell*> h;
            for(auto& g:orders) h.push_back(&g[0]);
            show(h);
            return false;
        });
    });
}

// ---------------------------------------------------------------- programs up to renaming
bool comparing=false;
long long number=0;
void layout(int a, int used) {
    if(a<n) {
        for(int r=0;r<=used && r<n/2;r++) { loc[a]=r; layout(a+1,max(used,r+1)); }
        return;
    }
    nr=used;
    for(int r=0;r<nr;r++) on[r].clear();
    for(int b=0;b<n;b++) on[loc[b]].push_back(b);
    // A register used by one thread can stand there and constrains nothing.
    for(int r=0;r<nr;r++) if(all_of(on[r].begin(),on[r].end(),[&](int b) { return th[b]==th[on[r][0]]; })) return;
    // Exchanging two threads of equal length must not give an earlier sequence of registers.
    for(int t=0;t+1<nt;t++) if(len[t]==len[t+1]) {
        int name[M], next=0, order=0;
        fill(name,name+M,-1);
        for(int b=0;b<n && !order;b++) {
            const int c= th[b]==t ? b+len[t] : th[b]==t+1 ? b-len[t] : b;
            if(name[loc[c]]<0) name[loc[c]]=next++;
            order=name[loc[c]]-loc[b];
        }
        if(order<0) return;
    }
    if(number++%parts!=part) return;
    comparing ? compare():places();
}
void shapes(int left, int most) {
    if(!left) {
        for(int t=0,a=0;t<nt;t++) { start[t]=a; for(int k=0;k<len[t];k++) th[a++]=t; }
        // With fewer than two longer threads one place is enough.
        if(nt>1 && len[1]>1) layout(0,0);
        return;
    }
    for(int k=min(left,most);k;k--) { len[nt++]=k; shapes(left-k,k); --nt; }
}
int main(int argc, char** argv) {
    comparing=string(argv[1])=="compare";
    n=atoi(argv[2]);
    int i=3;
    if(!comparing) Q=atoi(argv[i++]);
    if(argc>i) { part=atoi(argv[i]); parts=atoi(argv[i+1]); }
    if(n>M || Q>6) abort();
    for(int a=0;a<6;a++) for(int b=0;b<6;b++) apart[a][b]=a!=b;
    Table path{}, ring{}, layers{};
    for(int a=0;a<4;a++) for(int b=0;b<4;b++) { path[a][b]=abs(a-b); ring[a][b]=min((a-b+4)%4,(b-a+4)%4); }
    // The two layers of COMPLETE.md at AB = AC = BC = 4. Label 0 is A, 1 is B and 2 is C.
    for(int a=0;a<6;a++) for(int b=0;b<6;b++) if(a!=b) {
        const int x=min(a%3,b%3), y=max(a%3,b%3);
        layers[a][b]= x==y ? 1 : a/3==b/3 || x ? 4 : y==1 ? 3 : 5;
    }
    spaces={{2,apart},{3,apart},{4,path},{4,ring},{6,layers}};
    shapes(n,n);
    printf("%lld %lld %lld %lld %lld\n",layouts,placements,tried,fitted,hits);
}
