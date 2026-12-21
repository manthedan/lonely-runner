# Uniform lonely runner clearance for sparse reduced pairs

Let $`V`$ be a finite set of $`n`$ positive integers. Write $`\|x\|`$ for the
distance from $`x`$ to the nearest integer, and put

```math
U_c(V)=\{t\in[0,1]:\ \|vt\|>c/n\text{ for every }v\in V\}.
```

**Theorem A.** For every real $`c<3/4`$ there are positive constants
$`T,\varepsilon,\delta`$ such that, whenever $`n\ge2`$ and
$`B_T(V)\le\varepsilon`$, the Lebesgue measure of $`U_c(V)`$ is at least
$`\delta`$. Here $`D=2c/n`$ and the density counts ordered pairs,

```math
B_T(V)=D^2\#\{(v,u)\in V^2:\ v\ne u,\ D\max(v,u)\le T\gcd(v,u)\}.
```

For $`c>0`$, writing $`N=1/D`$ recovers the cutoff $`TN`$ on the larger
reduced speed and the normalization $`1/N^2`$.

**Consequences.** For pairwise-coprime speeds, including distinct primes,
the conclusion holds for all sufficiently large $`n`$ depending only on $`c`$.
Thus for each $`\eta>0`$ all sufficiently large such sets admit a time
at which every runner clears $`(3/4-\eta)/n`$ strictly. The theorem
leaves the endpoint $`c=3/4`$ open.

For example, at $`c=749/1000`$ one may take $`T=10^7`$,
$`\varepsilon=10^{-7}`$ and $`\delta=1/4{,}000{,}000{,}000`$.
Section 4 gives three finite sufficient conditions. The size threshold
for the coprime corollary is existential.

The size restriction matters. A singleton has $`B_T=0`$ for every $`T`$,
but $`U_c`$ is empty if $`c\ge1/2`$. The [Lean interface](lean/Challenge.lean)
also states the strongest nonempty version, which includes singletons
when $`c<1/2`$. See the [verification guide](lean/README.md) and
[solution](lean/Solution.lean).

## 1. Pairing covered times

For $`c\le0`$ the uncovered measure is one, since at worst a finite set
of exact integer hits is excluded. For $`0<c<1/2`$ each speed covers
measure $`2c/n`$ in a period, so the union bound gives $`|U_c|\ge1-2c`$.
This also proves the admissible singleton case.

Assume $`1/2\le c<3/4`$ and $`n\ge2`$. Let $`\mu=nD=2c`$. Pick
$`0<p\le1/2`$ with $`c(1+p)<1`$. This implies $`D(1+p)<1`$.
Write $`w=2p`$ for the width parameter of the grid kernel. The one-sided
construction only needs the outside point to precede the next hit.
There is no separate lower bound on $`N`$ in the statement.

Speed $`v`$ covers intervals of length $`a=D/v`$ centered at $`i/v`$.
At each covered $`t\in[0,1)`$ choose a hitting interval whose right
endpoint $`R=i/v+a/2`$ is largest. Any maximizer works. At a repeated
center only the slowest speed can be chosen, because its interval
contains the others and ends strictly later.

Use the representative $`0\le i<v`$. If the chosen center was $`1`$, shift
the center and the time down by one. A competing interval at the shifted
time lifts by adding one, so maximality still holds. Put
$`z=R-t\in[0,a]`$ in these coordinates. When converting back to a time in
one period use $`R-z`$ for $`z\le R`$ and $`R-z+1`$ for $`z>R`$. The two pieces
are disjoint in $`z`$ and both maps preserve length. Thus a bound on the
allowed $`z`$-length is a valid charge even at the seam.

**A common cutoff.** Write $`a_v=D/v`$. Choose $`\lambda\in[0,D]`$ with

```math
A_v=\min(a_v,\lambda),\qquad \sum_{v\in V}vA_v=1.
```

The [sum](lean/CoprimeClearance/Truncation.lean) varies continuously from zero to $`\mu\ge1`$, so such a
$`\lambda>0`$ exists. Charge all distances $`z>A_v`$ directly, at total
cost at most $`\sum_v v(a_v-A_v)=\mu-1`$. For the remaining distances
the following pairing uses the original right endpoint.

Pair $`R-z`$ with $`R+pz`$. The point $`z=0`$ costs zero measure. Otherwise $`R+pz>R`$ and it lies strictly before the next
hit of speed $`v`$ since $`(1+p)a<1/v`$. It belongs to $`[0,1]`$.

If the outside point is covered, choose a partner speed $`u\ne v`$ and
center $`j/u`$, $`0\le j\le u`$. The partner has length $`b=D/u`$ and
ends strictly later than $`R`$. It must miss the inside point by
maximality. Write $`d=j/u-i/v`$ and $`r=d-(a+b)/2`$. The partner's left
endpoint is $`R+r`$, so, allowing extra boundary points, we must have

```math
0\le z\le a,\qquad -z\le r,\qquad pz-b\le r\le pz.
\tag{1}
```

The partner starts strictly after $`R-z`$ and ends strictly after $`R`$.
Averaging those endpoint inequalities shows its center lies strictly
to the right of $`i/v`$. Let $`S_{a,b}(d)`$ be the set in (1) with
$`d\ne0`$, and define

```math
C(v,u)=\sum_{0\le i<v}\sum_{0\le j\le u}
|S_{a,b}(j/u-i/v)|.
```

Write $`C_\lambda(v,u)`$ for the same sum with each slice intersected
with $`[0,A_v]`$. For outside points in $`U=U_c(V)`$ retain only the slowest
representative at each center and count the right wings $`[R,R+pa]`$ of those intervals.
Let $`Y`$ be the sum of their indicators. The map $`z\mapsto R+pz`$ gives
a charge at most $`p^{-1}\int_U Y`$. Taking the union of the possible
charges proves

```math
1\le |U|+(\mu-1)+p^{-1}\int_U Y+
  \sum_{v\in V}\sum_{u\in V\setminus\{v\}}C_\lambda(v,u).
\tag{2}
```

No measurable selection rule is required. The proof covers every
selected point by a finite union of measurable sets.

## 2. Displacement counts and the missed wings

Write $`g=\gcd(v,u)`$ and $`P=vu`$. The center difference is $`d=mg/P`$,
where $`m=(v/g)j-(u/g)i`$ is an integer. For fixed $`m`$, coprimality
determines $`i`$ modulo $`v/g`$ and then $`j`$ is unique for each $`i`$.
Hence each $`m`$ occurs at most $`g`$ times. An interval of length $`h`$
contains at most $`Ph+g`$ pairs. The nonzero differences with $`|d|\le H`$
number at most $`2PH`$, by counting each sign starting at $`g/P`$.

The diagonal contribution to $`\int Y^2`$ is at most
$`\sum_v vpa=p\mu`$. This uses **only the right wing**, including on
the diagonal. Different retained centers have nonzero difference. For
two wings to meet, $`|d|\le\max(a,b)`$ since $`1/2+p\le1`$. Their overlap
is at most $`p\min(a,b)`$. For each ordered speed pair the nonzero
contribution is therefore at most

```math
2P\max(a,b)\,p\min(a,b)=2pD^2.
```

We may include same-speed pairs in this upper estimate. No two distinct
retained intervals have the same center. It follows that

```math
\int Y^2\le p\mu+2p\mu^2,\qquad
p^{-1}\int_U Y\le \frac{L}{2p}|U|+
  \frac{p\mu+2p\mu^2}{2Lp}
\tag{3}
```

for every $`L>0`$, by integrating $`2L\,1_U Y\le L^2 1_U+Y^2`$.
In particular the diagonal is $`w\mu/2`$ as in the one-wing repair.
Keeping the short wing length in cross terms improves the estimate
obtained by enlarging both wings to full intervals.

## 3. The Fubini identity and a uniform grid bound

Set $`k=1+p`$. At fixed $`z`$ the displacement interval in (1) has length
$`\min(kz,b)`$. Its area is

```math
A(a,b)=\int_0^a\min(kz,b)\,dz
=\begin{cases}
  ka^2/2 & ka\le b,\\
  ab-b^2/(2k) & b\le ka.
\end{cases}
\tag{4}
```

Counting displacements directly at fixed $`z`$ would give an error
proportional to $`a`$, too large when $`b/a`$ is small. Instead, for fixed
$`d`$, translate $`z`$ by the lower endpoint of its interval. Write
$`t=z-\max(-r,r/p)`$. Substituting in (1) gives

```math
0\le t\le M=\min(a,b/p),\qquad
\underbrace{\frac{a+b}{2}+\max\left(t-a,\frac{pt-b}{k}\right)}_{\ell(t)}
  \le d\le
  \underbrace{\frac{a+b}{2}+p(a-t)}_{h(t)}.
\tag{5}
```

Indeed, the upper constraint $`z\le a`$ gives $`t-a\le r\le p(a-t)`$,
and $`pz-b\le r`$ gives $`pt\le b`$ and $`pt-b\le kr`$. The two lower
constraints on $`z`$ give $`t\ge0`$. For $`0\le t\le M`$ we have
$`0<\ell(t)\le h(t)`$. Positivity follows from
$`\max(-a,-b/k)>-(a+b)/2`$. The translation preserves the length at each
$`d`$. Fubini therefore gives $`\int_0^M(h-\ell)=A(a,b)`$. The
[Lean evaluation](lean/CoprimeClearance/LayerArea.lean) also computes
this directly by splitting at $`b=pa`$ and $`b=ka`$.

Applying the displacement count of Section 2 to (5) and integrating
over $`t`$ proves the directed estimate

```math
C(v,u)\le P A(a,b)+g\min(a,b/p).
\tag{6}
```

For the discrete kernel define $`G(a,b;y)=\sum_{m\ge1}|S_{a,b}(m/y)|`$.
Terms vanish above $`m=y((a+b)/2+pa)`$. Each section in (5) contains
between $`y(h-\ell)-1`$ and $`y(h-\ell)+1`$ grid points. Thus

```math
|G(a,b;y)-yA(a,b)|\le\min(a,b/p).
```

Normalize the larger interval length to one and put $`s\in(0,1]`$ for
the ratio of the smaller to the larger. For reduced speeds $`sy,y`$ the
symmetric grid kernel and its continuum limit are

```math
K_w(s,y)=\frac{G(1,s;y)+G(s,1;y)}{2sy},\qquad
K_{w,\infty}(s)=\frac{A(1,s)+A(s,1)}{2s}.
```

Indeed, if $`v\le u`$ and $`s=v/u`$, divide lengths by $`a=D/v`$. The two
lengths become $`1,s`$ and $`d/a=mg/(Du)=m/y`$ for $`y=Du/g`$.
Multiplying the grid sum by $`ga`$ and dividing by $`D^2`$ gives the
factor $`1/(sy)`$ before symmetrization. The two errors
are at most $`s/p`$ and $`s`$, giving the uniform estimate

```math
|K_w(s,y)-K_{w,\infty}(s)|\le\frac{1+2/w}{2y}.
\tag{7}
```

This replaces a variation estimate with an interval count. From (4),

```math
K_{w,\infty}(s)=
\begin{cases}
  1/2+s(k-1/k)/4 & ks\le1,\\
  1-(s+1/s)/(4k) & ks\ge1.
\end{cases}
```

The first expression increases and the second attains its maximum at
$`s=1`$. They agree at $`s=1/k`$. The maximum is
$`1-1/(2k)=(1+w)/(2+w)`$, tending to $`1/2`$ from above as $`w\downarrow0`$.
For $`0<w\le2`$ the grid kernel vanishes if $`(1+p)y<1`$. Otherwise
$`2y\ge1`$ and (7) gives $`K_w(s,y)\le3+2/w`$.

## 4. Summing the truncated costs

Write $`A_k(a,b)`$ for the integral in (4), with its slope displayed.
For a primary of length $`a=a_v`$ and partner of length $`b=a_u`$, put
$`d'=d-(a-A_v)/2`$. Then $`d'-(A_v+b)/2=r`$, so the inequalities in
(1) for $`z\le A_v`$ still hold with length $`A_v`$ and displacement $`d'`$.
If $`d'\le0`$, then $`z\ge(A_v+b)/2`$ implies $`b\le A_v`$, whereas
$`pz\le(b-A_v)/2`$ contradicts $`z>0`$. Thus the shifted slice satisfies
the nonzero displacement condition too. Translating both ends in (5)
back by $`(a-A_v)/2`$ leaves the width unchanged. Applying (6) gives

```math
C_\lambda(v,u)\le P A_k(A_v,b)+g\min(A_v,b/p).
```

For $`0\le z\le A_v`$ we have $`z\le\lambda`$ and hence
$`\min(kz,b)\le k\min(z,A_u)`$. The two integrals at slope one
partition a rectangle along its diagonal,

```math
A_1(A_v,A_u)+A_1(A_u,A_v)=A_v A_u.
```

Thus the two main terms together cost at most $`k(vA_v)(uA_u)`$.
Summing over ordered pairs, including the diagonal for this upper
bound, and dividing by two gives $`k/2`$ by the cutoff equation.

Suppose $`v\le u`$, so $`a\ge b`$, and write $`y=Du/g`$. The two counting
errors together are at most $`(1+1/p)gb=(1+1/p)D^2/y`$. For $`y>T`$
use $`T`$ in the denominator. For $`y\le T`$ use $`C_\lambda\le C`$.
If $`(1+p)y<1`$ no positive gap can contribute. Otherwise (6) and the
continuum maximum give

```math
C(v,u)+C(u,v)\le D^2\left(\frac{1+2p}{1+p}+\frac{1+1/p}{y}\right)
  \le (6+2/p)D^2.
```

Only distinct pairs receive this last charge. Combining (2) and (3)
with the ordered sum yields

```math
1\le \left(1+\frac{L}{2p}\right)|U|+(\mu-1)+\frac{1+p}{2}
  +\frac{(1+1/p)\mu^2}{2T}+(3+1/p)B_T(V)
  +\frac{2\mu^2+\mu}{2L}.
\tag{8}
```

For $`1/2\le c<3/4`$ take

```math
p=(3/2-\mu)/8,\qquad T=p^{-2},\qquad
\varepsilon=p^2,\qquad L=4/p.
```

Then $`0<p\le1/16`$ and $`D(1+p)\le c(1+p)<1`$ even at $`n=2`$.
When $`B_T(V)\le\varepsilon`$, the excess above $`\mu-1/2`$ in the
terms independent of $`|U|`$ is at most

```math
p/2+(p+p^2)\mu^2/2+3p^2+p+(2\mu^2+\mu)p/8 < 4p
```

by $`\mu\le3/2`$ and $`p\le1/16`$. Since $`3/2-\mu=8p`$,
$`\delta=p/(1+2/p^2)>0`$ suffices.

The [numerical corollaries](lean/CoprimeClearance/Consequences.lean)
substitute the following choices directly into (8) using exact rational
arithmetic. Each row applies when $`n\ge2`$ and $`B_T(V)\le\varepsilon`$.

| $`c`$ | $`p`$ | $`L`$ | $`T`$ | $`\varepsilon`$ | Lower bound for $`\lvert U\rvert`$ |
| --- | --- | --- | --- | --- | --- |
| $`7/10`$ | $`1/100`$ | $`1000`$ | $`25000`$ | $`10^{-5}`$ | $`1/20{,}000{,}000`$ |
| $`37/50`$ | $`1/100`$ | $`500`$ | $`10^5`$ | $`10^{-5}`$ | $`1/4{,}000{,}000`$ |
| $`749/1000`$ | $`1/1000`$ | $`5000`$ | $`10^7`$ | $`10^{-7}`$ | $`1/4{,}000{,}000{,}000`$ |

## 5. Pairwise-coprime and prime speeds

For $`c>0`$ and fixed $`T`$, put $`X=Tn/(2c)`$. In a pairwise-coprime set
every counted pair has both speeds at most $`X`$. Map each such speed
greater than one to its least prime divisor. This map is injective,
so the number of small speeds is at most $`1+\pi(X)`$. Consequently
$`B_T(V)\le(2c(1+\pi(X))/n)^2`$, uniformly in the set.

For completeness, $`\pi(X)=o(X)`$ follows from a binomial estimate. Each
prime in $`(m,2m]`$ divides $`\binom{2m}{m}\le4^m`$. Summing the logarithms
over dyadic blocks up to the least power of two above $`X`$ bounds
$`\sum_{q\le X,\ q\ {\mathrm{prime}}}\log q`$ by $`2X\log4`$ for $`X\ge2`$.
At most $`\sqrt X`$ primes are below $`\sqrt X`$, and each remaining prime
contributes at least $`(\log X)/2`$. Thus $`\pi(X)/X\to0`$.
The [formal proof](lean/CoprimeClearance/Sparsity.lean) uses Mathlib's
Chebyshev upper bound. It follows that $`B_T(V)\le\varepsilon`$ once
$`n`$ is sufficiently large. Distinct primes are pairwise coprime.
Positive measure gives a witness in every case.

## License

The [MIT license](lean/LICENSE) applies to this proof and the Lean package.
