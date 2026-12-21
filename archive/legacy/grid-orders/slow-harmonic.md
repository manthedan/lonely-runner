# Small support and the cost of multiplying a direction

[Main results and proof index](README.md)

## 1. Hypotheses

Let $`N`$ grow and fix $`C,\xi>0`$. Use natural logarithms and put

```math
\mathcal L=\log N,\qquad \lambda=\log\log N,\qquad
R=\exp\big(\sqrt{\mathcal L/\lambda}\big).
```

Let $`g\le N^C`$ and take a set $`W\subset[1,N^C]`$ of at most $`N`$ distinct positive integers. We assume minimum additive order greater than $`N^{1+\xi}`$ modulo $`g`$. Take [two bands of residue class sizes](grid-harmonic.md#2-a-sum-over-residue-classes) as there, with

```math
U=N/m,\quad V=N/n,\quad
T=\max(U,V)=N^{o(1)},\qquad
  \frac{\log T}{\sqrt{\mathcal L\lambda}}\longrightarrow\infty.
```

The bands can use the same list. Allow $`1\le K\le R`$.

Keep any residue class pairs $`(r,s)`$ for which the solutions of

```math
ar\equiv bs\pmod g,\qquad 0<|a|,|b|\le KN\tag{1}
```

are nonempty and all collinear through the origin. As in [the earlier harmonic estimate](../high-order/harmonics.md#1-counting-hypotheses), each has a shortest nonzero solution $`(a_*,b_*)`$ with $`a_*>0`$, and all solutions are its signed integer multiples in the box. Require that

```math
H\le\max(|a_*|,|b_*|)<2H
```

in one common dyadic band. Count by $`B`$ the ordered pairs of labels in the retained class pairs, and by $`F(k)`$ the solutions of $`av-bw=kg`$ over those pairs, using (1).

**Claim.** If $`B\ge N^2/R`$, then

```math
\sum_{k\ne0} F(k)^2\le N^4/R^2\tag{2}
```

for all large $`N`$.

## 2. Counting just the shortest vectors

Let $`D(j)`$ count ordered pairs giving $`a_*v-b_*w=jg`$. We show

```math
\sum_{k\ne0}F(k)^2\le\frac{N}{H}R^{O(1)}
\sum_{j\ne0} D(j)^2 .\tag{3}
```

For two nonzero integers $`j,j'`$ the number of nonzero multipliers of absolute value at most $`KN/H`$ giving the same output from $`j,j'`$ is at most

```math
\frac{2KN}{H}\frac{\gcd(j,j')}{\max(|j|,|j'|)}.
```

Combine signs at cost two. On positive integers up to $`X=N^{C+3}`$, which suffices here, for any nonnegative $`f`$ we have

```math
\sum_{u,v\le X} f(u)f(v)\frac{\gcd(u,v)}{\sqrt{uv}}
  \le R^{O(1)}
\sum_{u\le X} f(u)^2 .\tag{4}
```

Indeed bound the gcd by the sum of all common divisors. The left side is at most

```math
\sum_{q\le X}\left(\sum_{r\le X/q} f(qr)/\sqrt r\right)^2
  \le\left(\sum_{r\le X}\frac{1}{r w(r)}\right)
\sum_{u\le X}f(u)^2\sum_{r\mid u}w(r)
```

by Cauchy, using the completely multiplicative weight

```math
w(p)=\max\left(p^{-1/2},
  \min\left(\frac12,\frac{\log p}{\sqrt{\mathcal L\lambda}}\right)\right)
```

on primes. We use $`\pi(z)\ll z/\log z`$ for the number of primes up to $`z\ge2`$. Indeed the primes between $`n`$ and $`2n`$ excluding $`n`$ divide $`\binom{2n}{n}\le4^n`$. Summing over dyadic intervals bounds $`\sum_{p\le z}\log p`$ by $`O(z)`$, giving the claim by splitting at $`\sqrt z`$.

In the two Euler products the logarithmic contributions are bounded by constant multiples of the sums of $`1/(pw(p))`$ over $`p\le X`$ and $`w(p)`$ over $`p\mid u`$ respectively, since both terms are at most $`1/\sqrt2`$. The primes through $`\mathcal L`$ cost

```math
O\left(\sum_{p\le\mathcal L}p^{-1/2}
  +\frac{\sum_{p\le\mathcal L}\log p}{\sqrt{\mathcal L\lambda}}\right)
  =O(\sqrt{\mathcal L/\lambda}).
```

Here the first sum is $`O(\sqrt{\mathcal L}/\lambda)`$ by the prime estimate on dyadic intervals. Above $`\mathcal L`$ the second product costs at most

```math
O\left(\frac{\log u}{\sqrt{\mathcal L\lambda}}\right)
```

on the logarithmic scale, since $`\log p/\sqrt{\mathcal L\lambda}\ge p^{-1/2}`$ there. The cost for the first is

```math
O\left(\sum_{p\le X}1/p+
  \sqrt{\mathcal L\lambda}\sum_{p>\mathcal L}\frac1{p\log p}\right)
  =O\left(\lambda+\frac{\sqrt{\mathcal L\lambda}}{\lambda}\right)
```

again by dyadic summation. This proves (4) and then (3).

For every $`j`$, $`D(j)\le N\min(U,V)`$ since at a fixed first label and second class the second label is determined, and likewise in reverse. Thus (3) suffices if $`H>T^2`$. Assume $`H\le T^2`$ from now on. We also have $`H\ge T^{1/3-o(1)}`$. Indeed the class pairs number at least $`UV/(4R)`$ since each accounts for fewer than $`4mn`$ label pairs. At a fixed first class there are $`O(H^2)`$ possible coefficient pairs, each giving at most $`|b_*|`$ second residue classes. Reverse the roles as well to get the lower bound.

For the rest of the proof put

```math
\omega=\min\left(\lambda,\sqrt{\mathcal L/\log T}\right),\qquad
E=\exp((\log T)/\omega).
```

Thus $`\omega\to\infty`$, $`E=T^{o(1)}`$ and $`\log E/\log R\to\infty`$.

**Short divisors.** Every nonzero integer $`z`$ of size $`N^{O(1)}`$ has at most

```math
O_A(\sqrt H E^{-A})
```

positive divisors up to $`2H`$, for every fixed $`A>0`$. Indeed take $`\delta=1/2-5A/\omega`$, eventually between $`1/4`$ and $`1/2`$. The count is bounded by

```math
(2H)^\delta\prod_{p\mid z}(1-p^{-\delta})^{-1}.
```

The logarithm of the product is $`O(\mathcal L^{1-\delta}/\lambda)`$, using dyadic prime counts up to $`\mathcal L`$ and at most $`O(\mathcal L/\lambda)`$ larger prime factors. This is $`o(\log E)`$. If $`\omega=\lambda`$ we have $`\mathcal L^{1-\delta}=e^{5A}\sqrt{\mathcal L}`$. Otherwise $`\log T>\mathcal L/\lambda^2`$ and $`\mathcal L^{1-\delta}\le\mathcal L^{3/4}`$. The result follows from $`\log H\ge(\log T)/4`$.

## 3. A bound on the support sizes

We claim

```math
\sqrt{UV}\ll_A H^{3/2} E^{-A}\qquad (A>0).\tag{5}
```

We count all solutions at the level of distinct classes in the two bands with multipliers bounded by $`2H`$ and nonzero. Use the additive orders

```math
D_1=d_r=Me,\qquad D_2=d_s=Mf,\qquad
e=\gcd(D_1,a),\qquad f=\gcd(D_2,b),
```

where $`M`$ is the order of $`ar=bs`$ in the additive group modulo $`g`$. Take unit representatives $`r/(g/D_1)`$ and $`s/(g/D_2)`$ modulo $`M`$. By [the order reduction](../modular-boxes/orders.md#1-removing-nonunit-factors) the multipliers $`a/e,b/f`$ are units there and the products agree. Every occurring $`M>N^{1+\xi}/(2H)`$ exceeds all fixed powers of $`T`$.

Write $`L_{Me,e}`$ for the sum of squares of multiplicities of the first unit representatives modulo $`M`$ over the original classes of order $`Me`$. Write $`L'_{Mf,f}`$ for the corresponding second quantity. The contribution of given $`M,e,f`$ is at most

```math
H E^{O(1)}\sqrt{\frac{L_{Me,e} L'_{Mf,f}}{ef}} .\tag{6}
```

To see this, for a fixed set of at most $`T`$ units modulo $`M`$ form the matrix with entry at $`x,y`$ equal to the number of unit multipliers $`u,v`$ with $`0<|u|,|v|\le Y`$ and $`ux=vy\bmod M`$, where $`1\le Y\le 2H`$. The matrix is a Gram matrix, indexed by the starting units with coordinates at the product residues. Its largest eigenvalue is at most $`YE^{O(1)}`$. In fact in the trace of its $`j`$th power for $`j=\lceil\omega\rceil`$, a closed walk forces $`\prod u=\prod v`$ modulo $`M`$ and hence exactly. Indeed $`j\log(2H)=O(\sqrt{\mathcal L\log T})=o(\mathcal L)`$, while $`M>N^{1+\xi}/(2H)`$. After choosing the starting unit, all successive units are determined by the multipliers. Thus the trace is at most

```math
T\,4^j\sum_{n\le Y^j}\tau_j(n)^2,
```

where $`\tau_j`$ counts ordered positive factorizations into $`j`$ terms and $`4^j`$ allows both signs at every step.

We have $`\tau_j(n)^2\le\tau_{j^2}(n)`$. For each prime power dividing $`n`$ exactly, the two exponent distributions on $`j`$ slots are row and column sums of some nonnegative integer $`j`$ by $`j`$ table, as seen by matching individual copies of the prime. Hence the pair is in the image of the map from a $`j^2`$-factorization taking row and column products. For any $`Z\ge1`$,

```math
\sum_{n\le Z}\tau_{j^2}(n)
  \le Z(1+\log Z)^{j^2-1}
```

by summing trivially over the last factor and using the harmonic series on each other factor. Taking the $`j`$th root of the trace bounds the largest eigenvalue by

```math
4Y\exp\big((\log T)/j+O(j\lambda)\big)\le YE^{O(1)},
```

since $`j=O(\lambda)`$ and $`\lambda^2=o(\log E)`$. Now apply Cauchy on the product residues with $`Y=2H/e,2H/f`$ on the two sides and their respective multiplicity weights to get (6).

We have

```math
\sum_{M,e}\frac{L_{Me,e}}{e}\le U E^{O(1)}
```

where $`1\le e\le2H`$ and $`Me\mid g`$. Each pair $`r,r'`$ contributing has the same order $`D_1=Me`$ and satisfies $`e(r-r')=0`$ modulo $`g`$. Thus its contributions sum to at most

```math
(1+\log(2H))/d(r-r'),
```

where $`d`$ denotes additive order modulo $`g`$. Apply [the reciprocal-order bound](../composite-energy/orders.md) to the set of at most $`U`$ distinct points $`r/g`$ modulo one. Its factor above the diagonal is

```math
\exp\big(O((\log T)/\log\log T)\big)\le E^{O(1)},
```

since $`\log\log T\ge\lambda/2`$. This also bounds $`1+\log(2H)`$. The same estimate holds on the other side.

For each $`M`$, the number of possible $`e`$ is $`O_A(\sqrt H E^{-A})`$ for any fixed $`A>0`$ since $`e\mid g`$ and $`e\le2H`$. Hence

```math
\sum_M\left(\sum_e\sqrt{L_{Me,e}/e}\right)^2
  \ll_A \sqrt H U E^{-A+O(1)}.
```

Use this and its analogue in Cauchy over $`M`$ when summing (6). The resulting total bound

```math
O_A(H^{3/2}\sqrt{UV} E^{-A+O(1)}),
```

together with the lower bound $`UV/(4R)`$ on class pairs, proves (5). Here and below the $`O(1)`$ in the exponent is independent of $`A`$, so we may start with a larger constant to absorb it.

## 4. Large and small frequencies of the coefficients

At each fixed $`r`$ mark each $`a_*`$ occurring on more than $`V/\sqrt H`$ class pairs there. There are at most $`\sqrt H`$ such values. Mark similarly the $`b_*`$ occurring on more than $`U/\sqrt H`$ class pairs at a fixed $`s`$.

For the contribution to $`D(j)`$ with a marked first value, fix $`v`$ and one of its at most $`\sqrt H`$ marked $`a_*`$. Then

```math
b_* w=a_* v-jg.
```

For a solution the right side is nonzero and polynomially bounded. There are $`O_A(\sqrt H E^{-A})`$ choices of the signed divisor $`b_*`$ by Section 2 and then $`w`$ is determined. The same argument works for marked second values. Consequently the total contribution from class pairs with a mark has maximum $`O_A(N H E^{-A})`$ and sum at most $`N^2`$. Its sum of squares is therefore $`O_A(N^3 H E^{-A})`$.

For the remaining class pairs apply [the grid estimate (2)](grid-harmonic.md#2-a-sum-over-residue-classes) with $`Y=2H`$, $`L=1`$ and $`J=1/\sqrt H`$. Here $`m,n\ge N/T`$ exceed all fixed powers of $`T`$. The divisor term is $`E^{O(1)}`$ since its argument is bounded by $`4T^4`$ and the [elementary divisor bound](../high-order/harmonics.md#5-allowing-larger-multiplicities) costs $`\exp(O((\log T)/\log\log T))`$. The factor $`\log N`$ is also $`E^{O(1)}`$. Thus the sum of squares on this part is at most

```math
N^3\sqrt{UV}\,H^{-1/2} E^{O(1)}
  \ll_A N^3 H E^{-A}
```

by (5) with a larger constant. Combining the two parts and applying (3) proves (2) since $`\log R=o(\log E)`$.
