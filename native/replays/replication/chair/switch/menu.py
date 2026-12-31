"""The six-speed menu. Exact single-hole clipping with multiple different blockers."""
from verify import F,check,product,gcd,exact_p_N,log_bounds,clauses,measure,solve,edges

def cost(N,choices):
    check(38*len(choices)<N and N%2==0)
    prices=F(0)
    for l,v in enumerate(choices,1):
        q=N-2*l
        blocks={}
        for i,t in enumerate(choices[:l-1],1):
            for j in range(2,t,2):
                k=t*2*(l-i)
                if k%j: continue
                f=k//j
                if f>=2*v*l or f<2*l or gcd(f,q)>1: continue
                a=F(N*j-q,t*(N-2*i))
                b=F(N*j+q,t*(N-2*i))
                blocks.setdefault(f,[]).append((a,b))
        charges=F(0)
        for f in range(2*l,2*l*v):
            if gcd(f,q)>1: continue
            x=F(1,v)
            y=F(2*l,f)
            for left,right in sorted(blocks.get(f,())):
                charges+=max(0,min(y,left)-x)
                x=max(x,right)
            charges+=max(0,y-x)
        prices+=F(2*charges,N*q)
    return prices

def small():
    total=0
    for N,m,opts in [(40,1,(2,3,4,5,6)),(78,2,(2,3,4,5,6)),(118,3,(3,5))]:
        for choices in product(opts,repeat=m):
            V=[v for v in range(1,N) if N-v not in range(2,2*m+1,2)]+[(N-2*j)*t for j,t in enumerate(choices,1)]
            check(len(set(V))==N-1 and cost(N,choices)==exact_p_N(V,N),N,m,choices)
            total+=1
    for c in ((2,2),(3,2),(2,3),(3,3),(5,2)):
        V=[v for v in range(1,212) if v not in (210,208)]+[210*c[0],208*c[1]]
        check(exact_p_N(V,212)==cost(212,c))
        total+=1
    print('Full races with variable multipliers',total)
    m=2
    for r in range(2,10):
        m*=2
        # Products of all small primes impose the same contacts at every length.
        M=1
        for p in range(2,max(10,6*m)+1):
            if all(p%d for d in range(2,p)): M*=p
        N=M+2
        check(all(gcd(M,f)>1 for f in range(2,10)))
        check(gcd(N-4,5)==1)
        check(all(gcd(N-2*l,3*(l-1))>1 for l in range(4,m+1)))
    print('Exceptional first choice, maximum m and bits',m,N.bit_length())

def menus():
    total=0
    for N,m in ((212,2),(116,3),(154,4),(166,4),(214,5),(236,6)):
        D=tuple(range(2,2*m+1,2))
        graph=clauses(N,D,(2,3))
        val,S=solve(edges(graph))
        options=[]
        for choices in product((2,3,5),repeat=m):
            p=cost(N,choices)
            options.append((p,choices))
            if 5 not in choices: check(p==measure(graph,{i*2 for i,t in enumerate(choices,1) if t==3}))
            total+=1
        opt,c=min(options)
        check(opt<=val)
        if N==212: check(c==(5,2) and val-opt==F(107,23150400))
        print('Menu instance',N,m,'winner',c,'binary gap',val-opt)
    print('Menu combinations',total)

def constants():
    lo,hi=log_bounds(F(5,3))
    check(lo-F(2,15)-F(1,25)>F(1,3))
    check(log_bounds(F(3,2))[0]-F(1,6)>F(7,90))
    check(log_bounds(F(5,2))[0]-F(3,10)>F(7,50)+F(4,15))
    check(log_bounds(F(2))[0]>F(3,5))
    check(F(8,45)+F(1,10)-F(1,3)==-F(1,18))
    check(-F(1,18)-F(1,12)-F(log_bounds(F(2))[0],5)<-F(1,4))
    check(F(5,2)**4>18)
    print('Exact analytic inequalities passed')

if __name__=='__main__':
    constants()
    small()
    menus()
