"""Exact row generator for the middle interval. C=A/B, bin widths 1/N and 1/(2N)."""
from itertools import product


def system(N,A,B):
    T=(2*N*(3*B+A))//(3*B)
    RES = (0,2,3,4)
    UNITS = (1,5)
    SPLITS = tuple(product(range(N//2),(2,3,4)))
    VARS = tuple(product(range(N//2),RES))+tuple(product(range(2*N,T),UNITS))
    GOAL = tuple(2 if t<N//2 else -1 for t,r in VARS)


    def valid(points):
        # x,y in units of 1/(2N), M or X throughout
        return all(2*N<=y and y+x<=T for x,y in points) and (
            all(B*y>=A*N and x+2*y<=6*N for x,y in points) or
            all(B*(x+2*y)>=2*A*N and 2*x+3*y<=8*N for x,y in points))


    def orientations(r):
        return UNITS if r==3 else ((3-r)%6,)


    def peaks(i,r):
        for j,side in product(range(2*N,T),range(2)):
            box = [(x,j+u-side*x) for x,u in product((2*i,2*i+2),(0,1))]
            if valid(box):
                for s in orientations(r):
                    yield (j,(-s if side else s)%6)


    def rows(choices):
        # All rows are (sum coeff * variable <= rhs).
        def row(terms,b=0):
            a=[0]*len(VARS)
            for coord,c in terms:
                a[VARS.index(coord)]+=c
            return (tuple(a),b)
        for i,r in product(range(N//2),RES):
            d=(i,r)
            if 2*i+1<N//2 and r!=3:
                pure=[(d,1),((2*i,2*r%6),1),((2*i+1,2*r%6),1)]
                if r==0:
                    pure.append(((i,3),1))
                yield row(pure,2)
            for j in range(2*N+1,T+1):
                if not valid([(2*i,j),(2*i+2,j-1)]):
                    continue
                y,z=j-1,j+2*i
                if r==0:
                    for s in UNITS:
                        yield row([(d,1),((y,s),-1),((z,s),-1)])
                else:
                    for s in orientations(r):
                        yield row([(d,1),((y,s),-1)])
                        yield row([(d,1),((z,-s%6),-1)])
            if r:
                for h in peaks(i,r):
                    yield row([(d,1),(h,-1)])
        for idx,bit in sorted(choices.items()):
            d=SPLITS[idx]
            for h in peaks(*d):
                if bit==0:
                    yield row([(d,64),(h,-19)])
                else:
                    yield row([(d,4),(h,-19)],-15)
            if bit==0:
                yield row([(d,4)],1)
            else:
                yield row([(d,-4)],-1)

    return VARS, GOAL, SPLITS, rows
