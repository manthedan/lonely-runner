#include "simultaneous.hpp"

enum Kind { Left, Right, PureLeft, PureRight };

template<int groups,class V>
struct Extensions {
    struct Move {
        int group; // -1 means stop here
        int target;
        int charge;
    };
    using Targets = array<vector<Move>,groups>;
    vector<bool> use;
    map<int,Targets> extra;
    array<vector<pair<int,Kind>>,groups> edges;

    static int target(const Profiles<V> &p,int row,int cap,Kind k) {
        if (k==PureLeft || k==PureRight) cap=p.pure(cap,row);
        if (k==Right || k==PureRight) cap=swap_sides(cap);
        return cap;
    }

    // A positive lower bound from a matched pair may involve both the
    // preceding and the present profile. This routine handles one child.
    static Projection improve(const Profiles<V> &p,int parent,int row,
                              const Counts &doubled,bool right) {
        const auto &w=p.w;
        const Counts &a=w.cells[parent/n], &b=w.cells[parent%n];
        const Counts &X=w.cells[right ? row/n : row%n];
        const Counts &Y=w.cells[right ? row%n : row/n];
        int cap=p.cap[row];
        Projection q{w.cells[n-1-cap/n],w.cells[n-1-cap%n]};
        for (int r=0; r<5; r++) for (int s=0; s<5; s++) if (r+s) {
            int t=(s-r+5)%5,z=(2*r)%5,f=p.f[(r+s)%5];
            int x=X[t],y=Y[z];
            if (!x || !y || f==5) continue;
            int h1=min(y,y-f+max(0,doubled[z]+b[s]-5));
            int h2=min({x,y,x+y-5+max(0,a[r]+b[s]-5)});
            int d=right ? (z-t+5)%5 : (t-z+5)%5;
            int u=right ? (2*t)%5 : (2*z)%5;
            q.d[d]=max({q.d[d],h1,h2});
            q.u[u]=max({q.u[u],right && h1>0 ? x : h1,h2});
        }
        return q;
    }

    void two_steps(const Profiles<V> &p,int i,int g,int j,Kind step) {
        auto &moves=extra[i][g];
        int cap=target(p,i,p.cap[i],step);
        const auto &w=p.w;
        bool right=step==Right || step==PureRight;
        const auto &doubled=w.cells[n-1-(right ? cap%n : cap/n)];
        // This continuation budget is already covered by the terminal bound
        // at i. A child of no greater loss can be skipped since B is nonpositive.
        int floor=-w.price[n-1-p.cap[i]%n];
        for (int row=cap;;) {
            int loss=p.loss[row];
            if (loss>floor) {
                auto q=improve(p,i,row,doubled,right);
                int stop=loss-w.price[encode(q.d)];
                if (stop>floor) {
                    floor=stop;
                    moves.push_back({-1,0,stop});
                }
                if (loss>floor) {
                    int next=N-1-n*encode(q.u)-encode(q.d);
                    for (auto [h,k]:edges[j])
                        moves.push_back({h,target(p,row,next,k),loss});
                }
            }
            if (!row) break;
            // Mixed-radix countdown over all vectors bounded by cap.
            for (int d=1; d<N; d*=6) {
                if (row/d%6) {
                    row-=d;
                    break;
                }
                row+=d*(cap/d%6);
            }
        }
    }

    void prepare(Profiles<V> &p) {
        if constexpr (groups==2) {
            edges[0]={{0,PureLeft},{0,Right},{1,Left}};
            edges[1]={{0,PureLeft},{0,Right}};
        } else if constexpr (groups==5) {
            edges[0]={{0,PureLeft},{1,PureLeft},{2,PureLeft}};
            edges[1]={{3,Left}};
            edges[2]={{4,Left},{4,Right}};
            edges[3]={{2,Right},{3,Right},{1,PureRight}};
            edges[4]={{0,PureRight}};
        }
        use.assign(N,false);
        Simultaneous check;
        ifstream input(filesystem::path(__FILE__).parent_path() / "extra.txt");
        require(bool(input),"cannot read extra.txt");
        string f,kind,a,b;
        while (input>>f>>kind>>a>>b) {
            if (parse(f)!=p.f) continue;
            for (int t=1; t<=4; t++) {
                auto permute=[&](const string &s) {
                    Counts x=parse(s),y;
                    for (int j=0; j<5; j++) y[j]=x[t*j%5];
                    return y;
                };
                if (permute(f)!=p.f) continue;
                Counts A=permute(a),B=permute(b);
                int i=n*encode(A)+encode(B);
                if (use[i]) continue;
                use[i]=true;
                extra[i]=Targets{};
                if (kind=="L") {
                    for (int g=0; g<groups; g++)
                        for (auto [j,k]:edges[g]) two_steps(p,i,g,j,k);
                } else {
                    require(kind=="D","unknown extension");
                    int c=p.cap[i];
                    require(c%n>0,"all difference counts full");
                    Counts d=p.w.cells[n-1-c%n];
                    require(!check.possible(A,B,p.f,d),"unjustified difference increase");
                    // At least one additional element occurs, in some low digit.
                    p.last[i]=max(-p.w.W,int(p.last[i])-p.w.U);
                    for (int digit=1; digit<n; digit*=6) if ((c/digit)%6)
                        for (int g=0; g<groups; g++)
                            for (auto [j,k]:edges[g])
                                extra[i][g].push_back({j,target(p,i,c-digit,k),0});
                }
            }
        }
        require(input.eof(),"malformed extra.txt");
    }

    template<class Update>
    void apply(int i,const array<vector<V>,groups> &B,Update update) const {
        const auto &choices=extra.at(i);
        for (int g=0; g<groups; g++)
            for (const auto &m:choices[g]) {
                int value=m.charge;
                if (m.group>=0) value+=B[m.group][m.target];
                update(g,value);
            }
    }
};
