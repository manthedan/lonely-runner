# Lonely times for two complete grids

Write $`[m]=\{1,\ldots,m\}`$ and $`\|x\|=\min_{k\in\mathbb Z}|x-k|`$.
Let $`V=g_1[m_1]\cup g_2[m_2]`$ for positive integer steps and lengths.

**Exact bound.** There exists a time $`t`$ with $`\|vt\|\ge 1/(|V|+1)`$
for every $`v\in V`$. With $`D=|V|+1`$, one can take

```math
t=\frac{kD+1}{vD},\qquad v\in V,\quad 0\le k<v,\quad k\in\mathbb Z.
```

**Uniform measure with slack.** Fix $`0<e\le1/2`$ and set $`B=2^{124}/e^{10}`$.
For every natural scale $`N\ge(384B^2/e)^2`$ with $`m_1,m_2\le(1-e)N`$,

```math
\big|\{t\in[0,1] : \|vt\|\ge(1+e/4)/N\ \text{for all }v\in V\}\big|
\ \ge\ \frac{e^4}{2^{19} B^3}.
```

Here the outer bars denote Lebesgue measure. The constant is independent
of both steps. A subset inherits the same bound at the same scale.
The [Lean package](lean/README.md) proves both statements.

## 1. Exact bound

Divide both steps by $`g=\gcd(g_1,g_2)`$ and order the grids by length.
Write $`a[m]\cup b[n]`$ with $`m\ge n`$ and $`\gcd(a,b)=1`$. Dividing a successful
time by $`g`$ restores the original speeds. The shared indices are precisely
$`(bi,ai)`$, so

```math
s=\min(\lfloor m/b\rfloor,\lfloor n/a\rfloor),\qquad
d=n-s,\qquad D=m+d+1.
```

Use the coordinate $`x=Dt`$. A grid of length $`m`$ is safe at phase $`y=ax`$
if $`|jy-hD|\ge1`$ for every $`1\le j\le m`$ and integer $`h`$. The whole
closed window $`1\le y\le(D-1)/m`$ is safe, as are its translates by $`D`$.

### Three constructions

**Lifts.** Take $`ax=1+iD`$. The phases $`bx`$ modulo $`D`$ run through a
rotated mesh of spacing $`D/a`$, since multiplication by $`b`$ permutes
the residues modulo $`a`$. The closed safe window for $`b[n]`$ meets this
mesh if

```math
a(D-1-n)\ge nD.
```

Equality is enough. Explicitly, put $`r=\lceil(a-b)/D\rceil`$ and choose
$`bi\equiv r\bmod a`$. Then $`(b+rD)/a`$ is in $`[1,1+D/a)`$.
Failure gives $`(a-n)(m-s)<n(n+1)`$. If $`a>n`$, then $`s=0`$ and $`a\le2n`$.

**Rational times.** At $`t=1/q`$, a nonzero residue modulo $`q`$ gives distance
at least $`1/q`$. Thus it suffices to find $`m<q\le D`$ with $`\gcd(q,a)=1`$
and $`q/\gcd(q,b)>n`$. In particular a unit modulo $`ab`$ in $`(m,D]`$ works.

**Moving to a safe endpoint.** Suppose $`b>a`$, $`D\ge2n`$, and either
$`d\ge2`$ or $`d=1`$ and $`a=1`$. Vary $`ax`$ in its safe window, so that $`bx`$
ranges from $`y=b/a>1`$ to $`Y=b(D-1)/(am)`$. If $`y`$ is unsafe, take the
smallest $`j\le n`$ with $`|jy-hD|<1`$. Then $`h\ge1`$. The right endpoint
$`z=(hD+1)/j`$ is safe. Indeed, for any $`k\le n`$ and integer $`\ell`$,

```math
j|kz-\ell D|=|(kh-\ell j)D+k|.
```

If the integer determinant is nonzero this is at least $`D-k\ge j`$.
When it vanishes, $`k<j`$ would give $`|ky-\ell D|<1`$ at the original
point. Thus $`k\ge j`$ and the expression equals $`k`$. This argument
includes coincident centers and touching open forbidden intervals.

It remains to check $`z\le Y`$. We have $`bj/a>hD-1`$. For $`d\ge2`$,
$`(hD-1)d\ge2m`$, so $`(hD-1)(D-1)\ge m(hD+1)`$.
For $`d=1,a=1`$, integrality strengthens the lower bound to $`bj\ge hD`$,
and $`hD(D-1)\ge m(hD+1)`$. Both give the required inequality.

### Containment and one extra speed

If $`d=0`$ the second grid lies in the first, so $`t=1/(aD)`$ works.
Assume the lift test failed. When $`d=1`$ the following cases suffice.

* If $`n=1`$, then $`am<m+2`$. For $`a=1`$, either $`b=1`$ or the endpoint
  argument applies. Otherwise $`a=2,m=1`$. For $`b\ge3`$ interchange the
  grids and use lifts. The remaining coprime possibility $`b=1`$ admits
  $`q=3`$.
* If $`n\ge2`$, then $`a(n-1)\le n`$. For $`a=1`$, the first $`n-1`$ multiples
  of $`b`$ are at most $`m`$ and $`bn\le2m`$. At most one of $`m+1,m+2`$
  divides $`bn`$, since such a divisor must equal $`bn`$. Otherwise
  $`a=n=2`$ and $`b\le m`$. The odd candidate among $`m+1,m+2`$ divides
  neither $`b`$ nor $`2b`$.

### The remaining interval of denominators

Now $`n,d\ge2`$. Equal coprime steps are both one. For $`a>b`$ we have
$`a\ge2`$, hence $`2s\le n`$. For $`a<b`$ the endpoint argument leaves only
$`D<2n`$. This implies $`m\le n+s-2`$ and $`s\ge2`$, whence
$`b\le1+(n-2)/s\le n/2`$. For $`(a,b)=(1,2)`$ choose an odd candidate.
Otherwise $`b\ge3`$ gives $`3s\le m\le n+s-2`$. In all remaining cases

```math
a\le2n,\qquad b<a\ \text{or}\ 2b\le n,\qquad
L=D-m=n-s+1\ge n/2+1.
```

Let $`w`$ count the distinct prime factors of $`ab`$. For $`w\le7`$, every
interval of $`J_w`$ consecutive integers contains a unit modulo $`ab`$.

| $`w`$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $`J_w`$ | 1 | 2 | 4 | 6 | 10 | 18 | 36 | 63 |
| Trials for odd $`ab`$ | 1 | 2 | 3 | 5 | 9 | 18 | 30 | 63 |
| Odd trials for even $`ab`$ | — | 1 | 2 | 3 | 5 | 9 | 18 | 30 |

Take $`t`$ consecutive entries in the odd-product row and $`t`$ consecutive
odd entries in the even-product row. Each odd prime $`p`$ strikes at most
$`\lfloor(t-1)/p\rfloor+1`$ entries, because the stride is coprime to $`p`$.
Substituting the first $`w`$ or $`w-1`$ odd primes respectively gives a total
strictly below $`t`$ in each column. Larger primes only improve the bound.

For $`w\ge8`$ use the following counting argument. After excluding the first
$`i`$ prime divisors in increasing order, multiply the survivor count on
any interval $`(u,v]`$ of integer endpoints by the product of $`p/(p-1)`$
over those primes. Its difference from $`v-u`$ has absolute value at most
$`E_i`$, where

```math
(E_0,\ldots,E_8)=(0,1,4,11,27,61,134,286,605),\qquad
E_{8+j}=605\cdot3^j.
```

Indeed, to insert the next prime $`p`$, subtract the previous survivor
count on $`(\lfloor u/p\rfloor,\lfloor v/p\rfloor]`$ and multiply the
normalized difference by $`p/(p-1)`$. The discrepancy between $`v-u`$ and
$`p(\lfloor v/p\rfloor-\lfloor u/p\rfloor)`$ is at most $`p-1`$. Thus
$`E_{i+1}\ge 2pE_i/(p-1)+1`$ suffices. The displayed values satisfy this
using the prime lower bounds $`2,3,5,7,11,13,17,19`$, then $`19`$ thereafter.

The product of eight distinct primes is at least
$`9699690>16\cdot605^2`$. Each further prime contributes at least 19
while the squared error grows by a factor of 9. Hence
$`16 E_w^2\le ab\le4n^2<16L^2`$. The normalized survivor count is positive.

### Short exceptions

Suppose $`w\le7`$ and $`L<J_w`$. Write $`R_w`$ for the product of the first
$`w`$ primes. If $`a\le n`$ then $`b\le n`$. Having $`s\ge2`$ would give
$`2a,2b\le n`$ and $`n+4\le2J_w`$, contradicting $`4R_w\le n^2`$ in the
table. Thus $`s\le1`$ and $`n<J_w`$. Comparing $`R_w\le n^2`$ and $`L\ge3`$
leaves $`w=2,n=3`$, forcing $`(a,b)=(3,2)`$. Use $`q=5`$ for $`m=3,4`$ and
$`q=7`$ for $`m=5`$. For $`m\ge6`$ choose one of $`m+1,m+2`$ coprime to 3.
It exceeds every speed of the second grid.

If $`a>n`$, then $`s=0`$, $`L=n+1`$, $`b<a\le2n`$, and $`(a-n)m<n(n+1)`$.
Use $`R_w\le ab<4n^2`$ and $`n+1<J_w`$. The only possible lengths $`n`$
are $`2,3,4,8`$, with product lower bounds $`6,30,30,210`$, respectively.
Listing coprime steps subject to these weaker bounds gives the following
table. It includes some additional rows because it does not require the
actual prime count to equal $`w`$.

| $`n`$ | $`(a,b)`$ | $`m`$ | $`q`$ in corresponding order |
| --- | --- | --- | --- |
| 2 | (3,2) | 2–4, 5 | 5, 7 |
| 2 | (4,3) | 2 | 5 |
| 3 | (6,5) | 3 | 7 |
| 4 | (6,5) | 4–6, 7–9 | 7, 11 |
| 4 | (7,5) | 4–5, 6 | 6, 8 |
| 4 | (7,6) | 4, 5–6 | 5, 10 |
| 4 | (8,5) | 4 | 7 |
| 4 | (8,7) | 4 | 5 |
| 8 | (15,14) | 8–10 | 11 |
| 8 | (16,15) | 8 | 11 |

Each row satisfies the rational-time test. In particular,
$`10/\gcd(10,6)=5>4`$. This proves existence for every size.

**Finite rational witnesses.** Return to the original speeds and reduce
a successful time $`u`$ modulo one. For each $`v`$ put $`k_v=\lfloor vu\rfloor`$.
The successful interval containing $`u`$ for this speed is
$`[(k_v+1/D)/v,(k_v+1-1/D)/v]`$. The largest left endpoint belongs
to all the intervals, and $`0\le k_v<v`$. This proves the stated formula.

## 2. Uniform positive measure

Now order by step, independently of length. Write the steps as $`ga,gb`$
with $`a\le b`$ and $`\gcd(a,b)=1`$. Keep $`g`$ throughout the count.
We use a finite collection of disjoint half-open intervals of length

```math
\lambda=\frac{e}{8gbN^2}.
```

### Denominators

Call $`q`$ good if $`(1-e)N<q\le(1-e/2)N`$ and
$`S(q)=\sum_{p\mid q}1/p\le3/8`$, where the sum is over primes.
In particular $`N/2\le q\le N`$.

For any integer $`1\le C\le B^2`$, there are at least $`eN/(96C)`$ good
denominators coprime to $`C`$. To see this, set $`K=6C`$, $`A=(1-e)N`$ and
$`X=eN/(2K)`$. The size assumption gives $`X\ge32\sqrt N`$.
Take $`t=\lfloor7X/8\rfloor+1`$ consecutive terms of the progression
$`1\bmod K`$ starting at $`K(\lfloor A/K\rfloor+1)+1`$. The last is at
most $`A+K(t+1)\le A+KX`$. Each term is coprime to $`K`$. A prime $`p`$
off $`K`$ divides at most $`t/p+1`$ terms. No prime below 5 occurs. Thus

```math
\sum_q S(q)\le t\sum_{d=5}^N d^{-2}+\sum_{d=1}^N d^{-1}
  \le t/4+2\sqrt N.
```

The last two bounds telescope using $`1/d^2\le1/(d-1)-1/d`$ and
$`1/d\le2(\sqrt d-\sqrt{d-1})`$. At most $`(8/3)(t/4+2\sqrt N)`$ terms
fail the load test. At least $`X/8=eN/(96C)`$ remain.

### Primitive phases

For a good $`q`$, call an approximation of a phase $`y`$ valid when
$`\gcd(i,q)=1`$ and $`|qy-i|\le e/(4N)`$. Two valid approximations
$`i/q,j/r`$ to the same phase satisfy $`|ri-qj|\le e/2<1`$.
The determinant vanishes, so the two reduced fractions are identical.

For $`1\le k\le(1-e)N<q`$ and any integer $`h`$ we have $`ki-qh\ne0`$.
If $`|ky-h|<(1+e/4)/N`$, then

```math
1\le |ki-qh|\le k|i-qy|+q|ky-h|
  < e/4+(1-e/2)(1+e/4)\le1,
```

a contradiction. Valid approximations to both $`ga t`$ and $`gb t`$
therefore suffice. Moving a time by at most $`\lambda`$ changes either
residual by at most $`Ngb\lambda=e/(8N)`$. We take intervals
$`(z-\lambda,z]`$ ending at centers $`z=i/M`$ with $`1\le i\le M\le gbN`$,
so the intervals lie in $`[0,1]`$.

### Bounded reduced step

When $`b\le B`$, take $`C=ab`$ and the good denominators supplied above.
For each $`q`$ use centers $`z=i/(gq)`$ with $`1\le i\le gq`$ and
$`\gcd(i,q)=1`$. There are at least $`gq/2\ge gN/4`$ such numerators,
since at most $`gq S(q)`$ are removed. The phases have numerators
$`ai,bi`$ over $`q`$, both coprime to $`q`$. Their residuals vanish at the
center. Uniqueness of the first approximation recovers $`q`$ and $`i`$,
so the intervals are disjoint. Their total measure is at least

```math
\frac{eN}{96ab}\frac{gN}{4}\lambda
  =\frac{e^2}{3072ab^2}
  \ge\frac{e^4}{2^{19}B^3}.
```

### Large reduced step

Suppose $`b>B`$. Use $`C=1`$ for two lists of good denominators $`q,r`$.
First we keep many pairs with small $`H=\gcd(aq,br)`$. Put

```math
U=2^{17}b^{1/4}/e,\qquad Y=2^{16}/e^2,\qquad T=eb/32.
```

For every positive integer $`c`$, the number of divisors satisfies
$`\tau(c)\le256c^{1/4}`$. Indeed, for prime $`p`$ and $`k\ge0`$,
$`(k+1)^4\le c_p^4 p^k`$ with $`c_p=4`$ at $`2,3`$, $`c_p=2`$ at
$`5,7,11,13`$, and $`c_p=1`$ thereafter. Check $`k=0,\ldots,5`$ at the
lower bounds $`2,5,16`$ in these three ranges. For $`k\ge6`$,
$`(k+1)^4\le2k^4`$. Multiply over the prime factors.

Discard $`q`$ with $`\gcd(q,b)>U`$. Summing over divisors of $`b`$ above $`U`$
loses at most $`N\tau(b)/U\le eN/512`$. The same estimate applies to $`r`$
with $`\gcd(r,a)>U`$. Each list retains at least $`eN/128`$ entries.
Pairs with $`\gcd(q,r)>Y`$ number at most

```math
N^2\sum_{d>Y}d^{-2}\le2N^2/Y.
```

This leaves at least $`e^2N^2/32768`$ pairs. By coprimality of $`a,b`$
and the inequality $`\gcd(x,yz)\le\gcd(x,y)\gcd(x,z)`$,

```math
H\le\gcd(q,b)\gcd(r,a)\gcd(q,r)
  \le U^2Y=2^{50}\sqrt b/e^4\le T/8.
```

The last inequality uses $`\sqrt b\ge 2^{62}/e^5`$.

**Counting matching centers.** Fix a remaining pair and write
$`A=aq`$, $`R=br`$. For $`0\le j<gR`$, divide $`jA=iR+d`$ with $`0\le d<R`$.
Keep exactly $`0<d\le T`$. Since $`T<R`$, the number of such indices is

```math
gH\lfloor T/H\rfloor\in[g(T-H),gT].
```

Indeed, on each block of $`R/H`$ consecutive indices, multiplication
by $`A/H`$ permutes the residues modulo $`R/H`$. In particular, the upper
bound $`gT`$ holds without any restriction on $`H`$.

If a prime $`p`$ divides $`q`$ and $`i`$, division of $`A,i,d`$ by $`p`$ shows
that at most $`gT/p`$ indices have this defect. If $`p`$ divides $`r`$ and
$`j`$, divide $`R,j,d`$ by $`p`$ for the same bound. These estimates use
the strict exclusion of $`d=0`$. After both filters at least

```math
g(T-H)-gT(S(q)+S(r))\ge gT/8
```

indices remain. For each take $`z=j/(gR)`$. At the center the second
phase has exact numerator $`j`$ over $`r`$. The first has residual
$`qga z-i=d/R\le e/(16N)`$ since $`r\ge N/2`$. Both approximations remain
valid throughout $`(z-\lambda,z]`$. Their uniqueness recovers $`q,r,j`$,
so all intervals are disjoint across all pairs. The total measure is
at least

```math
\frac{e^2N^2}{32768}\frac{gT}{8}\lambda
  =\frac{e^4}{2^{26}}\ge\frac{e^4}{2^{19}B^3}.
```

This finishes the measure proof using only finite counts and interval lengths.

## Provenance

This account follows the proofs checked in [Lean](lean/Solution.lean).
It adapts sections 1 and 2 of *Lonely times for unions of integer grids*
and the independent audit in section 1.1 of *Lonely times for several
grids, translates and boxes*. The recursive sieve and the direct count
of positive offsets give the versions used here.

The [MIT license](lean/LICENSE) applies to this writeup and the Lean package.
