"""Exact finite checks. The analytic argument is in blueprint.md.
Card and oracle checks adapted from the Sprint 6 units and evenmiddle drafts.
"""
from fractions import Fraction as F
from math import gcd
from pathlib import Path
import gzip
import json
import sys
from system import base, linear, flip, row, degree, pairs, cuts, initial, branch, contradiction, C
from packing import check, prices, packed, families, sieve, M
D=Path(__file__).resolve().parent
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import oracle
import query_graph as graph

def card_test():
    ids=graph.load_object_ids()
    add=json.loads((D/'delta_objects.yaml').read_text())
    check(set(add)=={'objects','counterexamples'} and not add['counterexamples'])
    for obj in add['objects']:
        graph.check_fields(obj,{'id','kind','symbol','definition','status','source'},{'invariants'})
        check(obj in graph.parse_objects((graph.DIR/'objects.yaml').read_text())['objects'] and obj['status'] in graph.OBJECT_STATUSES[obj['kind']])
    claims=graph.load_claims()
    labels=[]
    for line in (D/'delta_claims.jsonl').read_text().splitlines():
        c=json.loads(line)
        check(claims[c['id']]==c and c['status']=='AUDITED' and c['evidence_paths'])
        graph.check_claim(c)
        for name in c['evidence_paths']:
            p=Path(name)
            check((p.parts[:-1]==('native','replays',D.name) or p==Path('native/blueprints', D.name+'.md')) and D.parents[2].joinpath(p).is_file(),name)
        labels.append(c['id'])
    errors=graph.validate(claims,ids)
    check(not errors,errors)
    assurance=graph.compute_transitive_assurance(claims)
    check(all(assurance[x]==('unconditional',[]) for x in labels))
    print('in-memory graph',*labels)

def mirror(r):
    terms,b=r
    return row([(flip(k),v) for k,v in terms],b)


def cert_test():
    B,U=linear(4),linear(2)
    check(len(B)==len(U) and {mirror(r) for r in B}==set(U))
    check(all(0<=k<C for t,b in B for k,v in t))
    check({(flip(k),flip(j)) for k,j in pairs(4)}==set(pairs(2)))
    print('per sign, base rows including linear pair rows',len(B),'pairs',len(pairs(4)))
    with gzip.open(D/'tree.json.gz','rt') as f:
        tree=json.load(f)
    stats=[0]*6
    gaps=[]
    used=set()
    loc={r:i for i,r in enumerate(U)}
    def visit(node,orig,ref,dep):
        stats[0]+=1
        stats[1]=max(stats[1],dep)
        if type(node) is list:
            a=branch(*orig,node,4)
            b=branch(*ref,node,2)
            stats[4+int(len(node)==6)]+=1
            for child,o,r in zip(node[-2:],a,b):
                visit(child,o,r,dep+1)
            return
        check(type(node) is dict and set(node)=={'w'})
        L=cuts(*orig,4)
        V=cuts(*ref,2)
        w=node['w']
        rows=B+L
        gap=contradiction(rows,w)
        check(gap>0,stats,gap)
        # Transport the positive-weight rows and check the dual independently.
        idx=loc.copy()
        idx.update({r:i+len(U) for i,r in enumerate(V)})
        trans={}
        for i,z in w:
            j=idx[mirror(rows[i])]
            trans[j]=trans.get(j,0)+z
        check(contradiction(U+V,sorted(trans.items()))==gap)
        stats[2]+=1
        stats[3]+=len(w)
        gaps.append(gap)
        used.update(i for i,z in w if i<len(B))
    visit(tree,initial(),initial(),0)
    check(stats[0]==2*stats[2]-1==449 and stats[3]==33905)
    print('nodes depth leaves weights resource_splits biclique_splits',*stats)
    print('both signs, base rows used',len(used),'minimum weighted contradiction',min(gaps))
    for w in ([],[[-1,1]],[[0,-1]],[[0,1],[0,1]]):
        try:
            contradiction(B,w)
        except ValueError:
            continue
        raise ValueError('malformed weight accepted')
    check(contradiction(B,[[0,1]])<=0)
    print('negative dual controls passed')


def row_test():
    counts=[0]*5
    for n in range(4,44):
        H=9*n//4
        def test(kind,q,x,answers):
            b=pow(x,-1,q)
            hits={u for u in range(1,H+1) if n*min(b*u%q,-b*u%q)<=q}
            check(hits=={v for v in answers if 1<=v<=H},n,x,q,hits,answers)
            if n<=14:
                check(hits=={u for u in range(1,H+1) if oracle.dist_to_int(F(b*u,q))<=F(1,n)})
            counts[kind]+=1
        for d in range(1,n):
            for h in range(n+1,3*n):
                if gcd(h,d)!=1:
                    continue
                if 4*h>9*n+8*d:
                    test(0,h,d,{d,2*d})
                if h<2*n and h>n+d and 4*(2*h-d)>9*n:
                    test(1,h,d,{h,d,h-d,h+d})
                if 4*(2*h+d)>9*n and 2*h+d<3*n:
                    test(2 if 8*h>9*n else 3,2*h+d,h,{d,h,2*h,h+d})
                if h+2*d<3*n and 4*(h+d)>9*n:
                    test(4,h+2*d,d,{d,2*d,h})
    check(min(counts)>0)
    print('ordinary direct scans pure P M-high M-low T',*counts)


def segment_test():
    # Reconstruct the segment rows by testing the original endpoint regions.
    groups=[set(),set()]
    for i in range(16):
        for h in range(24,49):
            for dx,dh in ((2,-1),(1,2),(1,-2)):
                pts=[(i,h),(i+dx,h+dh)]
                is_m=dx==2
                if is_m:
                    if not all(24<=y and 54<=2*y+x<=72 for x,y in pts):
                        continue
                    signs=(0,1)
                else:
                    if not all(y<=48 and y-x>=24 and 2*y-x>=54 for x,y in pts):
                        continue
                    signs=(-1,0,1)
                for p in (0,2,4):
                    for r in (1,3,5):
                        if gcd(p,r,6)!=1 or (is_m and h<=27 and r==3):
                            continue
                        terms=[(6*k+p,F(1,dx)) for k in range(i,i+dx)]
                        for m in signs:
                            lo,hi=sorted(y+m*x for x,y in pts)
                            check(24<=lo<hi)
                            terms.extend((6*k+(r+m*p)%6,F(1,hi-lo))
                                         for k in range(lo,hi) if k<54)
                        groups[int(is_m)].add(row(terms,1))
    B=base()
    check(set(B[28:])==groups[0]|groups[1] and len(B[0][0])==174 and B[0][1]==-84)
    # Double both lifts, which together cover one doubled class.
    check({(2*r)%12 for r in range(6)}==set(range(0,12,2)))
    for r in (0,2,4):
        check({2*r%12,(2*r+6)%12}=={2*r%6,2*r%6+6})
    print('endpoint rows P M',len(groups[0]),len(groups[1]),'paired lifts mod 12 passed')


def disjoint_test():
    # Test the upper payments, including the exact ordinary extra activation.
    size=0
    for n in range(4,401):
        A={2*x for x in range(1,n) if 2*x>n}
        B={3*x for x in range(2,n,2) if 3*x>2*n and 4*x<3*n}
        J={2*h for h in range(n+1,2*n) if 8*h<9*n and gcd(h,6)==1}
        check(max(A|B|J|{1})<=9*n//4)
        check(len(A|B|J)==sum(map(len,(A,B,J))))
        size+=len(A|B|J)
    print('disjoint upper payments',size)


def grid_match(d,unit):
    """Independent path DP at cell midpoints. Positions scaled by 12*den(d)."""
    b=12*d.denominator
    a=12*d.numerator
    stride=a
    mass=0
    for origin in range(24*b+1,24*b+stride,2):
        for phase in range(3):
            # score[k] is the maximum packing on the suffix from k.
            points=range(origin,54*b,stride)
            score=[0]*(len(points)+3)
            for k in reversed(range(len(points))):
                y=points[k]
                unit_h=not unit or (phase+k)%3!=0
                hiM=y>27*b and 2*y+a<72*b
                loM=y<27*b and 2*y+a>54*b and unit_h
                def P(h):
                    return h<48*b and h-a>24*b and 2*h-a>54*b
                choices=[score[k+1]]
                if hiM or loM:
                    choices.append(1+score[k+2])
                if P(y+a):
                    choices.append(1+score[k+(2 if y+2*a>54*b else 3)])
                if a>12*b and y+a>54*b and y+2*a<72*b:
                    choices.append(1+score[k+1])
                score[k]=max(choices)
            mass+=score[0]
    return F(2*mass,3*b)


def pair_test():
    # For every edge independently check the four corners and one interior
    # integer pair, allowing both lifts exactly where activation permits them.
    n=24*32
    for e in (4,2):
        counts=[0]*5
        for k,j in pairs(e):
            i,r=divmod(k,6)
            l,t=divmod(j,6)
            check(gcd(r,t,6)==1 and t%2)
            corners=[(d,v) for d in (i,i+1) for v in (l,l+1)]
            if i>=12:
                check(12<=i<16 and r%2==0)
                check(all(v+d>=54 and v+2*d<=72 for d,v in corners))
                kind=4
            else:
                check(r%2==1)
                if (r+t)%6==e and all(v>=27 and v+d<=42 and 2*v+d<=72 for d,v in corners):
                    kind=0
                elif (t-r)%6==e and all(27<=v-d<=42 and 2*v-d<=72 for d,v in corners):
                    kind=1
                elif t%3 and (t+r)%6==e and all(24<=v<=27 and v+d<=42 and 2*v+d>=54 for d,v in corners):
                    kind=2
                else:
                    check((t-r)%6==e and all(24<=v-d<=42 and 2*v-d>=54 and v<=48 for d,v in corners))
                    check(all(v+d>=54 for d,v in corners) or
                          ((t+r)%6==e and all(v+d<=42 for d,v in corners)))
                    kind=3
            d,v=next((d,v) for d in range(32*i+1,32*i+32)
                     for v in range(32*l+1,32*l+32)
                     if d%6==r and v%6==t and gcd(d,v)==1)
            q,x=[(2*v+d,v),(2*v-d,v-d),(2*v+d,v),(v,d),(v+2*d,d)][kind]
            b=pow(x,-1,q)
            check(n<q<2*n or 9*n<4*q<12*n)
            hits={m for m in range(1,9*n//4+1) if n*min(b*m%q,-b*m%q)<=q}
            left={m for m in hits if not (m%6==e and n<m and 4*m<7*n)}
            allowed={d,v}
            if i>=12:
                allowed.add(2*d)
            if 8*v<9*n and v%3:
                allowed.add(2*v)
            check({d,v}<=left<=allowed,k,j,d,v,left)
            counts[kind]+=1
        check(min(counts)>0 and min(degree(e).values())>=10)
        print('missing',e,'rectangles high M, upper M, low M, P, T',*counts,
              'minimum low odd degree',min(degree(e).values()))


def pack_test():
    check(sieve()[0]==0 and sieve()[M]==M)
    print('mark bins',M,'CDF at floor(4M/5)/M',sieve()[4*M//5])
    check(F(84,72)*F(13,10)*8**2<128 and 15*F(3,4)*F(13,10)*36**2<20000)
    check(F(24*3,2*6)<=8 and F(72,10)<=8)
    check(F(13,10)<F(4,3)**2)
    count=0
    for units in (False,True):
        costs=prices(units)
        check(min(costs)>=6)
        print('pivot prime to three',int(units),'prices',*costs)
        for i,c in enumerate(costs):
            rules=families(i>=12)
            for j in (1,3,7,9,10):
                d=F(11*i+j,11)
                match=packed(rules,d,units)
                check(match>=c and grid_match(d,units)==match,d,units)
                count+=1
    print('interior pack checks',count)


def controls():
    check(oracle.verify_g2_barrier_exact() and oracle.verify_239_240_exact())
    check(oracle.verify_f_kill_mass())
    oracle.verify_wave10_examples()
    check(oracle.exact_L([1,3,4,7])[0]==F(1,5))
    print('G2, 239/240, F_KILL including two-sided saturation, wave10 and 1347 passed')
    print('name n size fits ordinary_misses p(V) middle2_selected/available middle4_selected/available')
    def show(name,V,n):
        V=set(V)
        cnt=sum(oracle.exact_K_at_M(V,n,q) for q in range(1,3*n) if q not in (n,2*n))
        pv=oracle.exact_p_N(V,n)
        W=[{h for h in range(n+1,2*n) if 4*h<7*n and h%6==r} for r in (2,4)]
        print(name,n,len(V),max(V)<=9*n//4,cnt,pv,*(str(len(V&S))+'/'+str(len(S)) for S in W))
        check(pv>0 or cnt==0)
        return cnt,pv
    for key,(V,n) in oracle.CANONICAL_SETS.items():
        show(key,V,n)
    check(show('1347',[1,3,4,7],5)==(0,0))
    check(show('truncated_odds',set(range(1,25))|set(range(25,73,2)),48)[0]>0)
    check(show('upper_half',range(49,97),48)[0]>0)
    for e in (2,4):
        mid={h for h in range(97,168) if h%2 or h%6==e}
        S=set(range(1,97-len(mid)))|mid
        check(len(S)==96 and show('odds_plus_'+str(e),S,96)[0]>0)
        others={h for h in range(97,168) if h%6!=e}
        V=set(range(1,97-len(others)))|others
        check(len(V)==96 and show('except_'+str(e),V,96)[0]>0)
    for g in (1,2):
        check(show('grid'+str(g),[g*i for i in range(1,41)],40)==(0,0))
    check(show('n22',[1,4,5,6,7,16,25,29,*range(34,48)],22)[0]==4)
    for m in [1,2,3,5,11]:
        show('3m',[*range(1,m),*range(4*m+1,6*m+1)],3*m)
    V=(set(range(1,74))-{70,72})|{140,144}
    check(show('sprint4_tight',V,74)==(0,0))
    check(all(74*min(v%74,-v%74)>=74 for v in V))
    # A surrogate saturating all near-unit orders in a two-sided collar of 2.
    n=80
    collar={q for q in range(1,9*n//4+1) if 8*abs(q-2*n)<n and 10*oracle.euler_phi(q)>=9*q}
    V=set(range(1,n+1-len(collar)))|collar
    check(len(V)==n and collar and min(collar)<2*n<max(collar))
    check(show('near_unit_collar',V,n)[0]>0)
    print('collar labels',*sorted(collar))

    check(show('n22_odd_middle',[*range(1,12),*range(13,34,2)],22)[0]>0)
    # M-low has a genuine fourth label even when its companion is killed.
    for e,x in [(2,13),(4,15)]:
        n,h=48,49
        q=2*h+x
        b=pow(h,-1,q)
        check(gcd(h,6)==1 and n<h and 8*h<9*n and 4*q>9*n and q<3*n)
        check((x+h)%6==e and n<x+h and 4*(x+h)<7*n)
        hits={u for u in range(1,9*n//4+1) if oracle.dist_to_int(F(u*b,q))<=F(1,n)}
        check(hits=={x,h,2*h,x+h})
        print('missing',e,'low M lift',n,q,b,sorted(hits))
    # T can be paid by 2d in class zero, regardless of which sign is absent.
    n,d,h=96,54,167
    q=h+2*d
    b=pow(d,-1,q)
    check(9*n<4*(h+d) and q<3*n and 2*d%6==0 and n<2*d<2*n)
    hits={u for u in range(1,9*n//4+1) if oracle.dist_to_int(F(u*b,q))<=F(1,n)}
    check(hits=={d,2*d,h})
    print('T with surviving middle double',n,q,b,sorted(hits))


if __name__=='__main__':
    row_test()
    segment_test()
    pair_test()
    disjoint_test()
    controls()
    pack_test()
    cert_test()
    card_test()
