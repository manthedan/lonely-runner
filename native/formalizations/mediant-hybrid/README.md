# Mediant gaps, triple correlations and hybrid grids

These are three finite results about the lonely runner problem. They
give a local obstruction to coverage, a sign rule for a Fourier kernel,
and a quantitative guarantee for sets containing part of an arithmetic
grid. They do not resolve the general conjecture.

The arguments below develop sections 2, 3 and 4.1 of the
[Wave 4B report](https://raw.githubusercontent.com/manthedan/lonely-runner/research-index/fable_wave4_strike.md)
and the folded-residue extension in the Wave 5A audit. The
[Lean interface](lean/Challenge.lean), [proved exports](lean/Solution.lean)
and [verification guide](lean/README.md) accompany the proofs.

## Conventions

Let $`N \ge 2`$ be an integer. On the circle $`\mathbb R/\mathbb Z`$,
write $`\lambda`$ for length, normalized to one, and $`\|x\|`$ for distance
to the nearest integer. Between consecutive integers the nearest is
one of the endpoints, so this distance is $`\min(\{x\},1-\{x\})`$.
For a finite set $`V`$ of positive integer speeds define

```math
A_v=\{t:\|vt\|<1/N\},\qquad
U_V=\bigcap_{v\in V} A_v^c,\qquad p_N(V)=\lambda(U_V).
```

We integrate periodic sets on $`(0,1]`$. The hit inequality is strict.
The free sets are closed by continuity of distance. No cardinality
relation between $`N`$ and $`V`$ is required.

## 1. An exact gap law below height 3N

Take positive coprime $`q,r<N`$ with $`q+r\ge N`$. Use the adjacent
fractions $`a/q<b/r`$ in $`[0,1]`$ satisfying $`bq-ar=1`$.
Assume $`q,r,q+r\notin V`$ and every $`v\in V`$ satisfies
$`v<3q`$ and $`v<3r`$. For nonempty $`V`$ this is the top layer
$`q,r>\max V/3`$, with $`\max V<3N`$ automatic.

**Exact length.** For $`I=(a/q,b/r)`$,

```math
\lambda(U_V\cap I)
  =\frac1{qr}
  -\frac{\mathbf 1_{2q\in V}}{2Nq}
  -\frac{\mathbf 1_{2r\in V}}{2Nr}
\ \ge\ \frac{2N-q-r}{2Nqr}>0.
```

Equality in the lower bound holds exactly when both $`2q`$ and $`2r`$
belong to $`V`$. This includes $`q+r=N`$.

### Localization and proof

Suppose $`t\in I`$ and $`|vt-k|<1/N`$ for an integer $`k`$. The integers

```math
x=vb-kr,\qquad y=kq-va
```

are nonnegative. Indeed, $`kr<vb+r/N<vb+1`$ and
$`va<kq+q/N<kq+1`$. The determinant gives
$`v=xq+yr`$ and $`k=xa+yb`$. Dividing $`x,y`$ by their positive gcd
gives primitive nonnegative coordinates. The corresponding numerator
and denominator are coprime because the inverse matrix is integral.
A zero coordinate gives an endpoint. Two positive coordinates give
an interior centre whose reduced denominator divides $`v`$.
This localization uses neither the height bound nor the missing speeds.

Under the height bound, $`x+y\ge3`$ would force
$`v\ge3\min(q,r)`$. The possibilities with sum one and the possibility
$`(1,1)`$ are excluded by the three absent speeds. Only $`(2,0)`$ and
$`(0,2)`$ remain. Their arcs trim lengths $`1/(2Nq)`$ and $`1/(2Nr)`$
from the respective ends if present. Even their combined length is
less than $`1/(qr)`$ since $`q+r<2N`$. The open remaining interval lies
in the free set, which lies in its closure inside the gap. This proves
the formula and both directions of the equality test.

### Sum closure

For any finite family $`P`$ of eligible **ordered** pairs,

```math
p_N(V)\ge\sum_{(q,r)\in P}\frac{2N-q-r}{2Nqr}.
```

To construct the gap choose $`0\le a<q`$ solving $`ar\equiv-1\pmod q`$
by Bézout and put $`b=(ar+1)/q`$. Then $`0<b\le r`$ and both fractions
are reduced. This works at $`q=1`$ as well. Every rational $`c/s`$ strictly
inside has $`cq-as\ge1`$ and $`bs-cr\ge1`$, whence
$`s=r(cq-as)+q(bs-cr)\ge q+r\ge N`$. Two overlapping open gaps can
therefore have no endpoint strictly inside the other. They coincide,
and reduction gives identical ordered denominator pairs. Finite
additivity proves the bound, including for the family of all eligible
pairs.

If $`q,r`$ are missing and satisfy the other denominator and height
conditions, $`p_N(V)<(2N-q-r)/(2Nqr)`$ forces $`q+r\in V`$ by applying
the estimate to a singleton. In particular this holds for every
zero-miss set. The strict cutoff matters since a third endpoint
multiple can appear at height $`3\min(q,r)`$.

## 2. The triple Fourier kernel

Put $`c_m=\sin(2\pi m/N)/(\pi m)`$ for $`m\ne0`$ and $`c_0=0`$.
For $`a,b,c>0`$ let

```math
K_3(a,b,c;N)=\sum_{n\in\mathbb Z}c_{na}c_{nb}c_{nc}.
```

Absolute convergence follows from comparison with
$`1/(\pi^3abc|n|^3)`$ away from zero. We allow positive real inputs.
Write $`P(x)=x^3-3x^2/2+x/2`$, $`B(x)=P(\{x\})`$ and

```math
F(x,y,z)=B(x+y-z)+B(x-y+z)+B(-x+y+z)-B(x+y+z).
```

Then $`K_3=F(a/N,b/N,c/N)/(3abc)`$.

### Fourier identity

The periodic cubic is continuous, with matching first derivatives at
the endpoints, integral zero and $`P''(1)-P''(0)=6`$. Three integrations
by parts give coefficient $`-6/(2\pi i n)^3`$ for $`n\ne0`$, using
the convention $`e^{-2\pi i n x}`$ in the integral. Pairing opposite
frequencies gives

```math
\sum_{n\ge1}\frac{\sin(2\pi n x)}{n^3}=\frac{2\pi^3}{3}B(x).
```

For completeness the coefficient computation determines the function
everywhere. The series converges uniformly, so the difference is
continuous with every Fourier coefficient zero. Its convolution with
$`M^{-1}|\sum_{j=0}^{M-1}e^{2\pi i j x}|^2`$ vanishes, since this is a
finite trigonometric polynomial. The kernel is nonnegative, integrates
to one by orthogonality, and is bounded by
$`1/(M\sin^2(\pi\delta))`$ where $`\|x\|\ge\delta`$ for
$`0<\delta<1/2`$, by the geometric sum. Uniform continuity on the
remaining neighbourhood makes the convolution converge to the
difference itself, proving it vanishes.

Expanding sines of sums gives
$`4\sin X\sin Y\sin Z=\sin(X+Y-Z)+\sin(X-Y+Z)+\sin(-X+Y+Z)-\sin(X+Y+Z)`$.
The coefficients are even in the harmonic. Doubling the positive sum
and applying this identity and the cubic series gives the claimed factor
$`2(1/4)(2/3)=1/3`$. Lean specializes Mathlib's Bernoulli sine series
to degree three and proves the sum over integers including the zero term.

### First lobe, including the boundary

Suppose $`0<a\le b\le c`$ and $`S=a+b+c\le N`$. Put
$`x=a+b-c`$, $`Q=4ab-\max(x,0)^2`$ and $`w=Q/(N^2abc)`$. Then

```math
K_3=w-\frac8{N^3},\qquad
  \frac3{N^2c}\le w\le\frac4{N^2c},\qquad
K_3\ge\left(1-\frac{8c}{3N}\right)w.
```

Of the arguments of $`B`$ only $`x/N`$ can be negative. Substituting $`P`$
in all four terms cancels the linear terms and gives
$`3(4ab-x^2)/N^2-24abc/N^3`$. On $`[-1,0]`$ the correction
$`P(u+1)-P(u)=3u^2`$ cancels the negative square when $`x<0`$.
At $`S=N`$ one uses $`P(1)=P(0)`$. Division by $`3abc`$ proves the formula.
Since $`0\le\max(x,0)\le a\le b`$, we have $`3ab\le Q\le4ab`$.
The relative bound follows from the lower bound on $`w`$.

If $`x>0`$, then $`QS-8abc=x(2a-x)(2b-x)>0`$ and $`N\ge S`$ gives

```math
K_3\ge\frac{x(2a-x)(2b-x)}{N^2abcS}>0.
```

Here $`2c<S\le N`$. If $`x\le0`$, the exact expression is
$`4(1-2c/N)/(N^2c)`$. Thus throughout the first lobe the sign is the
sign of $`N-2c`$, including equality. In particular all inputs below
$`N/3`$ give a positive kernel.

### All residues

Let $`u`$ range over the three fractional parts of $`a/N,b/N,c/N`$.
A zero or half residue gives zero. Otherwise the sign is
$`(-1)^h`$ where $`h`$ counts the residues greater than $`1/2`$.

Indeed $`F`$ is symmetric, periodic in each coordinate, and odd in each
coordinate since $`P(1-u)=-P(u)`$. Oddness and periodicity force zero
at 0 and $`1/2`$. Reflecting an upper residue to $`1-u`$ changes one sign.
Only the numerator is transformed, so the positive original denominator
cannot change the answer.

Sort the reflected phases as $`0<x\le y\le z<1/2`$.
If $`x+y+z\le1`$ the first-lobe sign rule at scale one gives positivity.
Otherwise each of the three differences lies in $`(0,1)`$, while
$`u=x+y+z`$ lies in $`(1,3/2)`$. Using $`P(u-1)=P(u)-3(u-1)^2`$
and expanding gives
$`F(x,y,z)=3(1-2x)(1-2y)(1-2z)>0`$. This proves the complete rule.

## 3. Hybrid grids

Write $`[m]=\{1,\ldots,m\}`$ and $`g[m]=\{g,2g,\ldots,mg\}`$.
Let $`1\le m\le N-2`$, $`g\ge1`$, $`G\subseteq g[m]`$ and let $`R`$
be any finite set of positive speeds. For $`r\in R`$ put $`d_r=\gcd(g,r)`$
and define

```math
\eta_r=\min\left(\frac{Nd_r}{2g},\frac{Nmd_r}{r}\right),\qquad
c_*=\min\left(\frac{N-m}{4N},\frac{(N-m)^2}{8Nm}\right).
```

**Explicit bound.** For every such choice,

```math
p_N(G\cup R)\ge c_*\left(1-\frac2N\sum_{r\in R}(1+\eta_r)\right).
```

The lower bound is positive if the sum is strictly below $`N/2`$.
There is no unconditional guarantee of positive miss for arbitrary
extras. For example $`R=[N-1]`$ alone has zero miss. To see this,
arrange $`0,t,\ldots,(N-1)t`$ cyclically. Some spacing is at most
$`1/N`$ and equality in the minimum requires equally spaced points.
Only finitely many times can do that.

**Grid majority.** Suppose $`0<\kappa\le1/2`$ and
$`|R|\le(1/2-\kappa)N`$. If for each $`r\in R`$ at least one of

```math
\frac g{d_r}\ge\frac N{2\kappa},\qquad
  \frac r{d_r}\ge\frac{Nm}{\kappa}
```

holds, then $`p_N(G\cup R)\ge\kappa(1+2\kappa)c_*>0`$.
Indeed either threshold implies $`\eta_r\le\kappa`$, and
$`1-(1-2\kappa)(1+\kappa)=\kappa(1+2\kappa)`$. Equality at either
threshold is allowed. The count hypothesis already implies
$`\kappa\le1/2`$. At $`g=1`$ the second estimate can still suffice.

### The exact fibre count

Fix one positive speed $`r`$. Write $`d=\gcd(g,r)`$, $`L=g/d`$ and $`u=r/d`$.
For any real $`t`$,

```math
h_{g,r}(t)=\frac1g\sum_{j=0}^{g-1}\mathbf1_{A_r}(t+j/g)
  =\frac1L\#\{k\in\mathbb Z:|Lrt-k|<L/N\}.
```

Indeed the phase is $`rt+uj/L`$. Adding $`L`$ to the shift index adds
an integer, so there are $`d`$ identical blocks. For $`0\le j<L`$, a
hit means $`|rt+uj/L-z|<1/N`$ for a unique integer $`z`$. Uniqueness
uses the strict inequality even at $`N=2`$. Set $`k=Lz-uj`$. Conversely
each counted integer determines a unique $`j`$ in the block by
$`uj\equiv-k\pmod L`$, since $`u,L`$ are coprime. This also determines
$`z`$. The integer count in an open interval $`(A,B)`$ of positive length
is $`\lceil B\rceil-\lfloor A\rfloor-1`$, within one of $`B-A`$.
Consequently $`|h_{g,r}(t)-2/N|\le d/g`$ for every $`t`$.

### Invariant subsets

Let $`f`$ be an integrable weight with period $`1/g`$. The product
$`f\mathbf1_{A_r}`$ is one-periodic. Translating by $`j/g`$ preserves its
integral over one turn and leaves $`f`$ unchanged pointwise. Averaging over
$`j`$ therefore gives $`\int f\mathbf1_{A_r}=\int f h_{g,r}`$.

For any measurable $`E\subseteq U_G`$ invariant under translation by $`1/g`$,
translation invariance of length gives
$`\lambda(E\cap A_r)=\int_E h_{g,r}`$. Indeed every summand integrates
to the same value over $`E`$. The union bound gives

```math
p_N(G\cup R)\ge\lambda(E)-\sum_{r\in R}\int_Eh_{g,r}
  \ge\lambda(E)\left(1-\sum_{r\in R}(2/N+d_r/g)\right).
```

When $`g`$ divides all speeds in $`G`$, choose $`E=U_G`$. This general result
has no grid-length restriction and never divides by the mass of $`E`$.

### Two estimates for intervals

Let $`W`$ be any finite set with $`G\subseteq gW`$. Choose $`J`$ disjoint
half-open intervals inside $`(0,1]\cap U_W`$ of total length $`p>0`$.
For $`s`$ in their union all $`g`$ times $`(s+j)/g`$ are free for $`G`$.
For any integrable function $`f`$ on one turn, the function
$`g^{-1}\sum_{j=0}^{g-1}f((s+j)/g)`$ has the same integral over
$`(0,1]`$ by substitution on the $`g`$ adjacent subintervals.
Apply this to the indicator of $`U_{G\cup R}`$. On the chosen intervals
its average is at least $`1-\sum_r h_{g,r}(s/g)`$, and elsewhere it is
nonnegative.

The loss from $`r`$ is at most $`p(2/N+d/g)`$ by the fibre count.
There is another estimate. As a function of $`s`$, the average
$`h_{g,r}(s/g)`$ has period $`1/u`$, because $`Lr/g=u`$ and the count
is unchanged by integer translations of its centre. Its integral on
one turn is $`2/N`$, the single-speed hit length, by the substitution
above. Each complete period therefore contributes $`2/(Nu)`$.
Enclose an interval of length $`\ell`$ in $`\lceil u\ell\rceil`$ periods
starting at its left endpoint. Nonnegativity bounds its loss by
$`(2/N)(\ell+1/u)`$. Summing gives the second estimate
$`(2/N)(p+Jd/r)`$. Taking the smaller estimate separately for each
speed proves

```math
p_N(G\cup R)\ge p\left(1-\frac2N\sum_{r\in R}
  \left(1+\min\left(\frac{Nd_r}{2g},\frac{Jd_r}{pr}\right)\right)\right).
```

### Producing enough free intervals

For a reduced fraction $`a/q`$ with $`0\le a<q\le m`$ and $`q+m<N`$ take

```math
I_{a,q}=\left[\frac aq+\frac1{Nq},\quad
  \frac aq+\frac{N-q}{Nqm}\right].
```

Write $`t=a/q+s`$ in this interval. For $`1\le j\le m`$ we have
$`js\le1/q-1/N`$. If $`q\nmid j`$, the initial distance of $`ja/q`$ to
the integers is at least $`1/q`$ and decreases by at most $`js`$.
If $`q\mid j`$, then $`js\ge qs\ge1/N`$ and $`js\le1-1/N`$.
Thus the entire closed interval is free for $`[m]`$.

Each interval lies strictly between $`a/q`$ and $`a/q+1/(qm)`$.
A larger distinct reduced fraction of denominator $`r\le m`$ is at least
$`1/(qr)\ge1/(qm)`$ away. This separates the intervals and also places
them below one by comparison with $`1/1`$. Dropping left endpoints gives
the half-open intervals used above without changing their lengths.

Take $`Q=\min(m,\lfloor(N-m)/2\rfloor)\ge1`$ and use all centres with
$`q\le Q`$. There are $`\varphi(q)`$ centres for each denominator, including
$`0/1`$. Each length satisfies

```math
\ell_q=\frac{N-q-m}{Nqm}\ge\frac{N-m}{2Nmq}\ge\frac1{Nm}.
```

Thus $`J/p\le Nm`$. For the total mass we use
$`\sum_{q\le Q}\varphi(q)/q\ge(Q+1)/2`$. Indeed, grouping the fractions
$`j/n`$ for $`1\le j\le n`$ by reduced denominator gives
$`\sum_{q\mid n}\varphi(q)=n`$. Summing over $`1\le n\le Q`$ gives
$`Q(Q+1)/2=\sum_{q\le Q}\varphi(q)\lfloor Q/q\rfloor`$.
Replace the floor by $`Q/q`$ and divide by $`Q`$. Hence

```math
p\ge\frac{(N-m)(Q+1)}{4Nm}\ge c_*,
```

since $`Q+1\ge\min(m,(N-m)/2)`$. The interval estimate with $`W=[m]`$
now gives the explicit bound whenever its stated bracket is nonnegative.
For a negative bracket the bound follows directly from nonnegativity
of measure. This completes the argument for all extra sets.

## License

The [MIT license](lean/LICENSE) covers this writeup and the accompanying
Lean package.
