"""Independent complete fixed-r check via residue enumeration and lower bounds."""
from fractions import Fraction as F
from math import prod

U = 2048
H = 12
R = 6


def require(ok, *why):
    if not ok:
        raise ValueError(why)


def primes(N):
    keep = [True]*(N+1)
    for p in range(2, N+1):
        if keep[p]:
            yield p
            for j in range(p*p, N+1, p):
                keep[j] = False


def residue(i):
    # Minimize the product with a common residue n, without any gap formula.
    ps = [p for p in primes(H) if p > i]
    period = prod(ps)
    phi = prod(p-1 for p in ps)
    best = {}
    for n in range(period):
        costs = []
        for d in range(1, H+1):
            a = d*prod((p-1 if (n-d) % p == 0 else p) for p in ps)
            costs.append((a, d))
        costs.sort()
        num = 1
        for r, (a, d) in enumerate(costs[:R], 1):
            num *= a
            value = F(num, phi*period**(r-1))
            if r not in best or value < best[r][0]:
                best[r] = value, tuple(sorted(j for _, j in costs[:r]))
    print("period and height", period, H)
    return best


def objective(ds, ps):
    result = F(prod(ds))
    for p in ps:
        if p >= ds[-1]:
            break
        hits = [0]*p
        for d in ds:
            hits[d % p] += 1
        result *= F(p-1, p)**(max(hits)-1)
    return result


def candidates(pool, start, left, limit, ds):
    if not left:
        yield tuple(sorted(ds))
        return
    for j in range(start, len(pool)-left+1):
        weight, d = pool[j]
        if weight**left > limit:
            break
        yield from candidates(pool, j+1, left-1, F(limit, weight), ds+(d,))


def complete(i):
    ps = [p for p in primes(U) if p > i]
    prefix = F(1)
    pool = []
    for d in range(1, U+1):
        if d-1 in ps:
            prefix *= F(d-2, d-1)
        pool.append((d*prefix, d))
    pool.sort()
    require(pool[0] == (1, 1), "first")
    # Charging every repeated prime except on the least member gives
    # W(d)=d*prod_{i<p<d}(1-1/p) >= sqrt(d)/(2/i), also outside [1,U].
    c = 2//i
    require(all((w*c)**2 >= d for w, d in pool), "coercivity")
    require((c*pool[R-1][0])**2 < U+1, "prefix")
    short = residue(i)
    for r in range(1, R+1):
        cap, witness = short[r]
        require(objective(witness, ps) == cap, "residue", i, r)
        prefix = prod(w for w, _ in pool[:r-1])
        require((U+1)*prefix**2 > (c*cap)**2, "outside", i, r)
        # Translating towards 1 preserves all residue counts and reduces product.
        checked = 0
        best = cap
        winners = []
        for ds in candidates(pool, 1, r-1, cap, (1,)):
            checked += 1
            v = objective(ds, ps)
            if v < best:
                best = v
                winners = []
            if v == best:
                winners.append(ds)
        require(winners, "pruning", i, r)
        if r <= 2:
            require(best == (1 if r == 1 else F(3, 2) if i == 1 else 2), i, r)
        print("i r B all minimizers candidates", i, r, best, sorted(winners), checked)


if __name__ == "__main__":
    for g in (1, 2):
        complete(g)
