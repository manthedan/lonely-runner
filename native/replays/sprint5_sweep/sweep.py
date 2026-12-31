"""Return exact grid deletion measure as (single numerator, pair numerator, denominator)."""
from math import lcm


def factors(n):
    table = list(range(n))
    for p in range(2,n):
        if table[p] == p:
            for v in range(p*p,n,p):
                if table[v] == v:
                    table[v] = p
    return table


def signed(q,table):
    out = [(1,1)]
    while q > 1:
        p = table[q]
        out += [(p*m,-s) for m,s in out]
        while q%p == 0:
            q //= p
    return out


def components(n, holes):
    if type(n) is not int or n < 3:
        raise ValueError('n must be an integer at least 3')
    missing = bytearray(n)
    for q in holes:
        if type(q) is not int or not 1 <= q < n or missing[q]:
            raise ValueError('supply distinct deleted indices in [1,n)')
        missing[q] = 1
    table = factors(n)
    T = 1
    for q in range(1,n):
        T = lcm(T,q)
    b = [0]+[T//j for j in range(1,n)]
    H = [0]
    for j in range(1,n):
        H.append(H[-1]+b[j])
    count = [0]*n
    weight = [0]*n
    top = n-1
    main = 0
    extra = 0
    for q in range(1,n):
        if not missing[q]:
            continue
        d = n-q
        while top > d:
            if missing[top]:
                for m,_ in signed(top,table):
                    count[m] += 1
                    weight[m] += b[top]
            top -= 1
        phi = 0
        cost = 0
        pairs = 0
        for m,mu in signed(q,table):
            phi += mu*(q//m)
            cost += mu*((H[(n-1)//m]-H[(d-1)//m])//m)
            pairs += mu*(T*count[m]-d*weight[m])
        main += 2*n*d*b[q]*cost
        for v in range(2*q,n,q):
            if not missing[v]:
                main -= 2*n*T*b[v]*phi
                break
        extra += n*b[q]*pairs
    den = n*n*T*T
    if min(main,extra)<0 or main+extra>den:
        raise ArithmeticError('invalid measure')
    return main,extra,den


def decimal_integer(x):
    """Format a nonnegative integer without changing interpreter conversion limits."""
    if x<0:
        raise ValueError('expected a nonnegative integer')
    parts = []
    while x>=10**9:
        x,r = divmod(x,10**9)
        parts.append(f'{r:09d}')
    return str(x)+''.join(reversed(parts))


def ratio(a,b):
    from fractions import Fraction
    f = Fraction(a,b)
    return decimal_integer(f.numerator)+('' if f.denominator==1 else '/'+decimal_integer(f.denominator))


def main():
    from argparse import ArgumentParser
    p = ArgumentParser(description=__doc__)
    p.add_argument('n',type=int)
    p.add_argument('holes',nargs='*',type=int)
    p.add_argument('--parts',action='store_true')
    args = p.parse_args()
    try:
        a,b,c = components(args.n,args.holes)
    except ValueError as error:
        p.error(str(error))
    if args.parts:
        print(ratio(a,c),ratio(b,c))
    print(ratio(a+b,c))


if __name__ == '__main__':
    main()
