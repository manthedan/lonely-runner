from repair import *
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'repo_merge/native'))
import oracle
import ast, json
def audit_old(name):
    bad=Counter()
    for l in original(name):
        geo,*rest=l.rsplit(' ',7);a,b,r,s,v,p,wt=map(int,rest)
        dirs,seg=geometry(geo)
        check(0<=a<4 and 0<=b<4 and (a|b)&1 and 0<=r<3 and 0<=s<3 and (r or s) and (v==-2 or 0<=v<len(dirs)) and -1<=p<len(dirs) and wt>0,'invalid params')
        for j,k,g,t,lo,hi in seg:
            if g%3==0:
                x,y=dirs[t]
                if v==-2:check((x*r+y*s)%3,'invalid transverse')
                elif (x*dirs[v][1]-y*dirs[v][0])%3==0:bad[geo[0]]+=1
                else:bad['other']+=1
    print(name,'old tripling failures',dict(bad))
def verify(name):
    p,b0,b1,target=cases[name]
    cost=make_cost(F(1,p))
    A=[];rhs=[];y=[];counts=Counter();total=Counter()
    def add(v,b,w):
        line=[0]*1080
        for i,x in v.items():line[i]=x
        A.append(line);rhs.append(b);y.append(w)
    for l in Path(name+'.txt').read_text().splitlines():
        geo,*rest=l.rsplit(' ',6)
        a,b,r,s,t,w=map(int,rest)
        check(w>0,'positive weight')
        v=row(geo,a,b,r,s,t)
        counts[geo[0]]+=1
        for i,x in v.items(): total[i]+=x*F(w,scale)
        add(v,1,F(w,scale))
    pen={}
    for i,c in enumerate(cost):
        d=total[i]-c
        forced=b0<=i%54<b1 and i//54<4
        if d>0:
            if forced and i>=54:
                pen[i]=d;add({i:-1},0,d)
            else:add({i:-1},-1,d)
        elif d<0 and forced and i<54:
            add({i:1},1,-d)
    mass=oracle.verify_lp_dual_exact(A,rhs,cost,y)/24
    worst=(mass-1)*24/sum(pen.values())
    integ=(mass-1)/max(v/cost[i] for i,v in pen.items())
    print(name,counts,'mass',mass,'non-U',worst,integ,'target',target)
    check(mass>target>1,'target')
    if name=='CERT_J_35':
        check(worst>=F(31116389,823738965) and integ>=F(31116389,98975003400),'J35 gap')
    if name=='CERT_J_37':
        check(worst>=F(96182614,1691874735) and integ>=F(48091307,125956465110),'J37 gap')
    return dict(counts=counts,mass=str(mass),max=str(worst),integral=str(integ))
if __name__=='__main__':
    for p in ('repair.py','verify_repair.py'):
        for n in ast.walk(ast.parse(Path(p).read_text())):
            check(not isinstance(n,ast.Assert) and not (isinstance(n,ast.Constant) and isinstance(n.value,float)),'AST')
    for name in cases:audit_old(name)
    Path('results.json').write_text(json.dumps({name:verify(name) for name in cases},indent=2))
