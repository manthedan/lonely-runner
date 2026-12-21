# Local examples of linked returns

[Main results and proof index](README.md)

The lower bounds on the mass of successful pairs in [the linked relation theorem](mixed.md) and [the prime case](branches.md) are important. The local patterns can occur for polynomially bounded sets of low additive energy with no almost-cover property.

## 1. A single pair with many narrow third winners

Take $`P`$ tending to infinity with $`P\le N^{1/2}`$, $`Q_*\ge1`$ of at most polynomial size, and an odd integer $`r`$ with $`N\le r\le 2N+1`$. Take these parameters integral. We work for large $`N`$ so all primes in $`[P,2P)`$ are odd. Put

```math
D=2PNQ_*r+2,\qquad x=D+r,\qquad y=D-r,\qquad s=1/D.
```

The two speeds are odd, and their gcd divides $`2r`$. They are coprime since $`(D,r)=1`$. For each prime $`p\in[P,2P)`$ not dividing $`xyr`$, choose the unique integer $`a_p`$ in $`((1-p)/2,(1+p)/2]`$ satisfying

```math
y+2r a_p\equiv0\bmod p.
```

This leaves all but $`O(\log N/\log P)`$ primes of the interval. For instance one may take $`P`$ of size $`\sqrt N`$ along dyadic intervals with $`\gg P/\log P`$ primes. Such intervals at arbitrarily large scales follow by splitting a fixed sufficiently broad prime interval into dyadic parts and using elementary prime counts. Put

```math
b_p=1-a_p,\qquad z_p=(a_p x+b_p y)/p.
```

The two coefficients are nonzero by the exclusion of divisors of $`xy`$. We have $`|2a_p-1|\le p`$, hence

```math
|z_p-D/p|\le r.
```

The approximants $`D/p`$ for different primes are separated by at least $`D/(4P^2)>2r`$ for large $`N`$, so the $`z_p`$ are distinct, positive and smaller than $`y`$.

Use $`V=\{x,y\}\cup\{z_p\}`$. For every $`1\le Q\le Q_*`$ the only winners at $`s`$ at radius $`1/(PQN)`$ are $`x,y`$, with numerator one. Indeed $`x/D`$ and $`y/D`$ differ from one by $`r/D<1/(PQN)`$, while $`|z_p/D-1/p|\le r/D`$ places the other phases away from integers at that radius. At time $`ps`$, both still win, with numerator $`p`$, and $`z_p`$ wins with numerator one at radius $`1/(QN)`$. Indeed the signed errors are $`pr/D,-pr/D,(2a_p-1)r/D`$, with absolute values at most $`1/(QN)`$. The first two fractions are reduced because $`p\nmid xy`$. The third fraction is reduced as well, so all three win. No other $`z_{p'}`$ can hit at $`ps`$ since $`p/p'`$ has distance at least $`1/p'`$ from an integer while $`|p z_{p'}/D-p/p'|\le 2Pr/D`$.

The determinant vector for $`(x,y,z_p)`$ with these numerators is

```math
(y-pz_p,pz_p-x,p(x-y))=2r(-a_p,-b_p,p).
```

Its gcd is $`2r`$ since $`a_p+b_p=1`$. The primitive relation has sup norm $`p`$ and is the unique shortest direction since an independent relation would have norm at least $`x/(2p)>p`$ by the cross product. Thus the common determinant factor can be large while a different prime belongs only to the opposite coefficient.

The list has at most $`2P+2`$ speeds, so $`E(V)\le |V|^3=O(N^{3/2})`$ and its covered measure is $`o(1)`$. In particular $`L^2\mathbb E B_L\le4|V|^2/N^2=o(1)`$ for every $`L`$. The pointwise pattern gives no substitute for the mass conclusion in the theorem.

## 2. Isolated pairs on a finite product box

At $`N=47`$, put $`D=2310`$, $`s=1/D`$, $`x=D+1`$, $`y=D-1`$. Add the three speeds $`D/q-1,D/q,D/q+1`$ for each $`q`$ in $`\{2,3\}\{5,7\}=\{10,14,15,21\}`$. At every proper divisor $`r\mid q`$ the only winners at $`rs`$ at radius $`r/(qN)`$ are $`x,y`$. Indeed the other phases are $`r/q'`$ plus errors of magnitude at most $`r/D`$ with $`q'`$ one of the four products. A proper divisor $`r`$ of such a product is at most seven, so $`r/q'`$ is nonintegral and at distance at least $`1/21`$ from an integer. The two core labels have numerator $`r`$ and remain winners since $`r`$ divides $`D`$.

At the full product $`q`$, the three corresponding additional labels all have numerator one and win at radius $`1/N`$. For $`q'\ne q`$ none of the products divides another, so the fractions $`q/q'`$ are at distance at least $`1/21`$ from an integer. Since $`1/21-21/D>1/N`$, these are the only additional winners. All membership tests have slack, so the same example persists on a small interval of source times.

[Product checks](check_products.py) verify intermediate lifts in two speed lists, this finite box at thirteen nearby source times and the full winning lists at 3,237 prime dilates across seven parameter choices in §1. [Independent lift checks](check_lifts.py) verify 478 prime winner lists and include eight exclusions of primes dividing $`r`$. These examples address local arithmetic. They make no claim about sharpness of the asymptotic bounds.
