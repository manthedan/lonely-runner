"""Finite challenges to the staged paired search. Works in the isolated install or external archive."""
from fractions import Fraction as F
from hashlib import sha256
from itertools import combinations, product
from math import gcd, lcm, prod
from pathlib import Path
from subprocess import run
import sys


def check(ok, *detail):
    if not ok:
        raise ArithmeticError(detail)


def locate(suffixes, marker):
    for p in Path(__file__).resolve().parents:
        for suffix in suffixes:
            if p.joinpath(suffix,marker).is_file():
                sys.path.insert(0, str(p.joinpath(suffix)))
                return


locate(('native', 'base/native'), 'oracle.py')
relative = 'native/replays/frontier_paired_search'
locate(('.',), 'search.py')
import oracle
import search

app = Path(search.__file__).resolve()
check(sha256(app.read_bytes()).hexdigest() ==
      '4c555cdb912445111bb5bc52964263ae31bfe19b48ca4776e8905b1577e33da0')
for module,digest in [('digit_io.py','cc7b5c339cbeee8c460af96ed27626906af64a7f3f79a921df4d6fb7f6191e3a'),
                      ('paired_flow.py','fddf8ec5bbcc775c9ab86a23a4c622b05d25e83550d3618f4eaeb3dba9a01c0f')]:
    check(sha256(app.with_name(module).read_bytes()).hexdigest()==digest)
check(sha256(Path(oracle.__file__).read_bytes()).hexdigest() ==
      'a017c51f9cca9806aa3777fde1eb264fa39ad67f6eb9dba99e0da875bfad532b')


def cli(mode, number, budget, expected, *, stdin=False, digits=4300):
    args = [sys.executable, '-OB', '-S', '-X', 'int_max_str_digits='+str(digits),
            str(app), '-' if stdin else number, str(budget)]
    if mode:
        args.extend(['--mode', mode])
    p = run(args, input=(number+'\n').encode() if stdin else b'', capture_output=True,
            cwd=Path(__file__).resolve().parent, env={})
    check(p.returncode == 0 and not p.stderr and p.stdout == (expected+'\n').encode(),
          mode, len(number), p.returncode, p.stderr[:240], p.stdout[:160])


def exact(value, changes, flag):
    return ('Paired minimum in N^2 units '+value+'\nDepth and multiplier '+str(changes)
            +'\nUnrestricted equality certified by zero or size test '+str(flag))


def race(n, step, omit, new):
    start = {step*i for i in range(1, n)}
    deleted = {step*q for q in omit}
    check(deleted <= start and len(deleted) == len(new) == len(set(new)))
    check(min(new) > 0 and start.isdisjoint(new) and 4*len(new) < n)
    return n*n*oracle.exact_p_N((start-deleted) | set(new), n)


def finite():
    for v,n in oracle.CANONICAL_SETS.values():
        check(oracle.exact_p_N(v,n) == oracle.exact_p_N([2*k for k in v],n))
    count = 0
    instances = [(9,2,5), (10,1,6), (17,4,2), (24,2,1), (27,2,1), (28,1,2)]
    for n,m,step in instances:
        values = {}
        for depths in combinations(range(1,n),m):
            menus = [range(2,1+(n-1)//(2*d)) for d in depths]
            for mult in product(*menus):
                plan = tuple(zip(depths,mult))
                value = race(n,step,[n-d for d in depths],[step*(n-d)*t for d,t in plan])
                check(search.paired_price(n,plan) == value,n,plan,value)
                values[plan] = value
        count += len(values)
        b,plan = search.best_paired(n,m)
        check(b == values[plan] == min(values.values()),n,m,plan,b)
        cli('exact', str(n), m, exact(str(b),plan,b==0))
    check(race(5,2,[4],[18]) == F(10,9) < search.best_paired(5,1)[0] == F(5,4))
    cli('exact','5',1,exact('5/4',((1,2),),False))
    print('Canonical dilations, complete paired placements, CLI minima',len(oracle.CANONICAL_SETS),count,len(instances))
    print('Unrestricted competitor at N=5 Q=2 removes 8, adds 18, P=10/9 below B=5/4')


def lifts():
    # Check the advertised aggregate weight, including a denominator with >b eligible indices.
    n,step = 25,5
    omit,new = [24,12,8,6,4,3],[24,125,130,135,140,145]
    w = race(n,step,omit,new)
    check(all(24%q == 0 and (24//q)*(n-q)<2*step*n for q in omit))
    weight = sum((F(1,step) for q in omit), F(0))
    check(1 < weight == F(6,5) <= 2 and w > 0)
    # The exact central divisibilities for one numerator are heavily dependent.
    n,step,q = 32,30,31
    bs = (2,3,5,6,10,15,30)
    P = race(n,step,range(25,32),[step*q//b for b in bs])
    prob = prod(F(b-1,b) for b in bs)
    for h in range(1,q):
        free = sum(all((h+j*q)%b for b in bs) for j in range(step))
        check(F(free,step) == F(4,15) > prob)
    check(P > 0)
    print('Unpaired lift controls: weight',weight,'joint avoidance 4/15, physical prices',w,P)
    # On each safe interval of the low list, R times either endpoint is integral.
    # A row R*k+1 runs k R full turns per unit length plus the old unit-speed phase.
    n,step=5,3
    low=[3,6,9]
    R=n*lcm(*low)
    lowP=n*n*oracle.exact_p_N(low,n)
    old=race(n,step,[4],[1])
    for k in (1,2,5,(1<<32768)+1):
        v=R*k+1
        pred=F(R*k,v)*F(n-2,n)*lowP+F(1,v)*old
        if k<=5:
            check(race(n,step,[4],[v])==pred)
        check(gcd(v,step)==1 and v%4 and 0<=lowP-pred<=12)
    print('Reduced outsider Q=3, direct periodic reductions 1,2,5 and analytic row bits',v.bit_length())


def full(n,D,modified,jmax):
    # Exact integer objective on all 2^D sides. A zero mask as target means sink.
    scale=prod(n-d for d in range(1,D+1))*lcm(*range(1,2*D))
    rows={}
    isolate=set()
    for d in range(1,D+1):
        bit=1<<(d-1)
        rows[bit]=[(0 if f%2 else 1<<(d-f//2-1),
                     n*(2*d-f)*(scale//(f*(n-d)))) for f in range(d,2*d) if gcd(n-d,f)==1]
        if modified and sum(w for _,w in rows[bit])**2 < d*scale**2:
            isolate.add(bit)
    cuts=[]
    for mask in range(1<<D):
        capacity=sum(w for bit,arcs in rows.items() if bit&mask for target,w in arcs
                     if bit in isolate or target in isolate or not target&mask)
        cuts.append((capacity,scale*mask.bit_count()))
    sequence=[]
    previous=0
    for j in range(jmax+1):
        scores=[value-j*size for value,size in cuts]
        best=min(scores)
        side=(1<<D)-1
        for mask,score in enumerate(scores):
            if score==best:
                side &= mask
        check(scores[side]==best and previous&side==previous and (j or side==0))
        sequence.extend(d for d in range(1,D+1) if (side^previous)&(1<<(d-1)))
        previous=side
        if len(sequence)==D:
            break
    return sequence


def small_orders():
    count=0
    for n in (5,14,18,29,38,41,46,50,52):
        D=(n-1)//4
        for mod in (False,True):
            seq=full(n,D,mod,2*D)
            check(len(seq)==D)
            for m in range(1,D+1):
                check(search.orders(n,m,mod)==seq[:m],n,m,mod)
                count+=1
            if n in (18,50):
                cli('order' if mod else 'original', str(n), 3, 'Depths in entry order '+str(seq[:3]))
    cli(None,'18',3,'Depths in entry order [2, 3, 4]')
    # The preliminary odd check retains a superset, not necessarily the exact sublevel.
    check(list(search.screened(5,1,1))==[1] and search.paired_price(5,((1,2),))==F(5,4)>1)
    print('Both order rules vs exhaustive subsets, prefixes',count)


def big_orders():
    # A direct price-one certificate with no call to depth_limit, screened or the flow code.
    text='6'+'0'*4299+'3'
    n=6*10**4300+3
    T=16*n.bit_length()
    check(T>=4096 and T>1024*(1+(2*T).bit_length()))
    residues=[n%f for f in range(1,2*T,2)]
    exacts=[]
    for d in range(10,T):
        mass=0
        for f in range(d|1,2*d,2):
            if gcd(residues[f//2]-d,f)==1:
                mass+=2*d-f
                if mass>=2*d:
                    break
        else:
            exacts.append(d)
            check(sum((F(2*d-f,f) for f in range(d|1,2*d,2) if gcd(n-d,f)==1),F(0))>=1,d)
    check(exacts==[13])
    print('Large order price 1, tail from',T,'direct odd screens',T-10,'exact fallback',exacts)
    for mode,expected in (('original',[1,2,3,4,6,9]),('order',[3,6,9])):
        seq=full(n,9,mode=='order',1)
        check(seq==expected,mode,seq)
        cli(mode,text,3,'Depths in entry order '+str(seq[:3]),stdin=mode=='original')
        cli(mode,hex(n),3,'Depths in entry order '+str(seq[:3]),stdin=True,digits=640)
        print('4301 decimal digits and stdin hex',mode,'full first batch',seq,'tested prefix',seq[:3])
    # q=n-3 kills F=3,4,5. Neither depth 1 nor 2 is zero, so no early shortcut applies.
    check(all(gcd(n-3,f)>1 for f in range(3,6)) and gcd(n-2,2)==1)
    cli('exact',text,1,exact('0',((3,2),),True),digits=640)
    print('4301 digits at limit 640, searched zero at depth 3')


def digits():
    expected=exact('0',((2,2),),True)
    for length in (639,640,641,4299,4300,4301,200001):
        cli('exact','6'+'0'*(length-2)+'2',1,expected,stdin=length>4300,
            digits=4300 if length>641 else 640)
    high=(6<<(1<<22))+2
    cli('exact',hex(high),1,expected,stdin=True)
    print('Decimal boundaries 639/640/641, 4299/4300/4301 and 200001 digits, stdin hex bits',high.bit_length())
    # Reduced Fermat example. The smallest prime divisor must be 1 mod 2J.
    for J in (1<<14,1<<22):
        n=(1<<J)+1
        T=16*n.bit_length()
        check((T-1)//(2*J)==8 and all(n%(1+2*J*k) for k in range(1,9)))
        value=F(n,n-1)
        check(T>1024*(1+(2*T).bit_length())*value and T>=4096)
        check(search.paired_price(n,((1,2),))==value)
        if J==1<<14:
            cli('exact',hex(n).upper(),1,exact(hex(n)+'/'+hex(n-1),((1,2),),False),stdin=True,digits=640)
            print('Positive exact CLI, hex fraction component bits',n.bit_length(),(n-1).bit_length())
        else:
            L=n.bit_length()
            check(T>30*1024*(1+(2*T).bit_length()))
            check(L>=512*L.bit_length()**2 and L>131072*L.bit_length())
            print('Positive witness and modular certificate only, bits',L)


def platform():
    # Only in the separate Linux resource test. Bound each child even on larger machines.
    import resource

    def bounded():
        resource.setrlimit(resource.RLIMIT_AS,(128<<20,128<<20))

    # CPython's finite index limit in the sieve, independent of the model of bit operations.
    if sys.implementation.name=='cpython':
        n=4*(sys.maxsize+1)
        m=(sys.maxsize+1)//2
        check(4*m<n and 2*((n-1)//4)>sys.maxsize)
        for mode in ('order','original'):
            p=run([sys.executable,'-OB','-S',str(app),str(n),str(m),'--mode',mode],
                  env={}, capture_output=True, preexec_fn=bounded)
            check(p.returncode!=0 and b'OverflowError' in p.stderr and b'bytearray' in p.stderr)
        print('Expected CPython index overflow at N=4*(sys.maxsize+1), m=(sys.maxsize+1)//2 in both orders')

    # Size-test-positive N. A 128 MiB process cannot even allocate the sieve.
    n=(1<<(1<<22))+1
    x=(hex(n)+'\n').encode()
    for mode in ('order','original','exact'):
        p=run([sys.executable,'-OB','-S',str(app),'-','1','--mode',mode],
              input=x,env={},capture_output=True,preexec_fn=bounded)
        check(p.returncode!=0 and b'MemoryError' in p.stderr and b'bytearray' in p.stderr,
              mode,p.returncode,p.stderr[:200])
        print('Expected 128 MiB address-space failure, N=2^(2^22)+1, m=1,',mode,
              'diagnostics follow')
        print(p.stderr.decode().strip())


if __name__=='__main__':
    if sys.argv[1:]==['--platform']:
        platform()
        sys.exit(0)
    finite()
    lifts()
    small_orders()
    digits()
    big_orders()
    print('PASS. Exact finite controls.')
