# Finite window forcing and doubling covers

This report proves six finite laws about simultaneous avoidance on the
unit circle. It accompanies the [Lean package](lean/README.md) and its
[formal statements](lean/Challenge.lean). Both are under the [MIT license](lean/LICENSE).
The arguments develop the Wave 6C report at research-index commit
`7033c4ba6dae2b365ae82710828cdf52d70cb43a` with the Wave 8B audit corrections.
The modular and measure lemmas adapt BandLaws at
`2c5fbd61a1f44ad5317cf00a4e262ab6a14a46f1`.

The main quantitative conclusions are the loss
$`N\sqrt{36p_N(V)/(5\kappa)}`$ in the doubling cover and a top count
with leading term $`2(H-p)/3`$ above a missing prime. The latter has
finite errors. The argument assumes the indicated prime exists.
It does not settle the general Lonely Runner conjecture or a stability
statement above height $`2N`$.

## Setup and transfer from rational times

Take integers $`N\ge3`$, $`H\ge1`$, and a set $`V\subseteq[1,H]`$ of distinct
integer speeds. Integer intervals in this report contain only integers.
Write $`\|x\|=\min_{k\in\mathbb Z}|x-k|`$. Rounding gives a minimizing
integer, including at ties. Let $`p_N(V)`$ be the length of the set of
times $`0<t<1`$ at which $`\|vt\|>1/N`$ for every $`v\in V`$. Replacing the
strict signs with weak ones and taking $`(0,1]`$ gives the same length.
For each positive speed equality occurs at finitely many points of the
interval, and the endpoints also have measure zero.

Let $`K(M)`$ count numerators $`0\le b<M`$ coprime to $`M`$ for which $`b/M`$
passes the strict test. The modulus is free when it divides no speed.
Put $`k=\lfloor M/N\rfloor`$ and take $`bs\equiv1\bmod M`$. Failure at a
speed $`v`$ means $`|bv-Mz|\le k`$ for some integer $`z`$. Multiplication by
$`s`$ gives exactly the forbidden congruences $`v\equiv js\bmod M`$ for
$`|j|\le k`$. Inversion permutes the units. When $`N\nmid M`$ the weak and
strict tests agree, since equality would give $`N|bv-Mz|=M`$.

For a denominator cutoff $`D\ge1`$ set

```math
w_M=\min\left\{\frac{(k+1)N-M}{MNH},\frac1{2D^2}\right\}.
```

A strict witness has distance at least $`(k+1)/M`$ at each speed. A change
of time by less than $`w_M`$ changes that distance by at most $`H`$ times
the change of time. Hence the whole open interval of radius $`w_M`$
passes the test. With $`V`$ nonempty its center is strictly between 0
and 1 and at least $`1/M`$ from either end. Distinct reduced fractions
through $`D`$ differ by at least $`1/D^2`$ by cross multiplication. Thus

```math
2\sum_{M=1}^D w_M K(M)\le p_N(V).
```

For $`V=\varnothing`$ the same estimate follows from $`K(M)\le D`$ and
the radius cap, since the miss is 1. Every weight is positive, so
zero miss implies $`K(M)=0`$ for every positive $`M`$.

## 1. Strip count and ladder

The strip is $`H<M`$ and $`2N\le M<3N`$. The test here includes $`j=\pm2`$
even at $`M=2N`$. The only possible weak/strict discrepancy in this
strip is at that left endpoint. Each pair of inverse residues $`\{s,-s\}`$
has exactly one representative $`0<a<M/2`$, since a unit equal to its
negative would give $`M\mid2`$. No speed reaches $`M`$. The four nonzero
residues therefore give the exact formula

```math
K(M)=2\,\#\{0<a<M/2:\gcd(a,M)=1,\
V\cap\{a,2a,M-2a,M-a\}=\varnothing\}.
```

The following reductions may overlap. They are independent implications.

* If $`H+2a<M`$, only $`a,2a`$ need testing.
* If $`H+a<M`$, only $`a,2a,M-2a`$ need testing. In particular this
  covers the range $`H+a<M\le H+2a`$.
* If $`H<2a`$, write $`b=M-2a>0`$. Only $`a,b,a+b`$ need testing.

Each discarded speed is strictly above $`H`$. At equality a speed equal
to $`H`$ can still block. In the remaining range retain all four tests.
For a missing pair $`a,2a`$ and a positive $`v`$ coprime to $`a`$, put
$`M=2a+v`$. If $`M`$ is in the strip, $`H+a<M`$ and $`K(M)=0`$, the triple
test forces $`v\in V`$. Positivity of $`v`$ ensures $`2a<M`$. For $`x>y>H/2`$
coprime with $`x+y`$ in the strip, missing $`x,y,x-y`$ give a witness by
the third test with $`a=y`$.

More generally, if $`H+ks<M`$ with $`s`$ a positive unit, the positive
multiples $`js`$ for $`1\le j\le k`$ are below $`M`$. The negative lifts
$`M-js`$ exceed $`H`$ and zero cannot block. Thus the inverse of $`s`$ gives
a witness precisely when the whole ladder $`s,2s,\ldots,ks`$ is absent.
For $`k=0`$ the ladder is empty.

## 2. A sharp doubling cover and the quantitative loss

Join $`a`$ to $`2a`$ for $`1\le a\le\lfloor n/2\rfloor`$. Let $`T(n)`$ count
vertices in $`[1,n]`$ with odd exponent of 2. Every edge meets this set.
Pair each such vertex with its half. These edges are disjoint because
the lower endpoints have even exponent and doubling is injective.
Every cover therefore has at least $`T(n)`$ vertices, and equality holds.
In particular $`T(0)=0`$. The lower endpoints are exactly the even-exponent
vertices through $`q=\lfloor n/2\rfloor`$, so $`T(n)=q-T(q)`$.

For $`L=\lfloor\log_2 n\rfloor`$ with $`L(0)=0`$, the recurrence gives

```math
2n-2-L\le6T(n)\le2n+1+L.
```

Check $`n=0,1`$ directly. Otherwise $`L(q)=L-1`$, and substitution of the
two bounds for $`6T(q)`$ into $`6q-6T(q)`$ gives the inequalities using
$`2q\le n\le2q+1`$. In particular $`T(n)\ge n/3-(L+1)/4-2/3`$ and
$`T(n)/n\to1/3`$. This proves sharpness for the graph alone.

Call $`a`$ a hole if neither $`a`$ nor $`2a`$ is in $`V`$. Adding the lower
endpoint of each uncovered edge yields

```math
|V\cap[1,n]|\ge T(n)-\#\{a\le n/2:a\text{ is a positive hole}\}.
```

For each strip modulus, each coprime hole with $`H+2a<M`$ gives two
witnesses. If all strip counts vanish, no positive hole with $`H+3a<3N`$
exists. Indeed, the $`a`$ integers immediately after
$`\max(2N-1,H+2a)`$ are below $`3N`$ since $`a<N`$. They run through all
residues modulo $`a`$ and include a coprime integer, also when $`a=1`$.
For a prime $`P`$ in the strip, $`H+2a<P`$ already suffices.

For $`0<\eta\le1/2`$ restrict to strip moduli at most $`(3-\eta)N`$.
With $`D=3N`$ both terms in the weight are at least $`\eta/(9N^2)`$,
using $`M,H<3N`$ and $`3N-M\ge\eta N`$. Let $`c_a`$ count these moduli
with $`M>H+2a`$ and $`\gcd(a,M)=1`$. Since distinct pairs $`(M,a)`$ select
distinct signed classes, for any finite set $`A`$ of positive holes,

```math
\frac{4\eta}{9N^2}\sum_{a\in A}c_a\le p_N(V).
```

### The reciprocal totient estimate

For $`Y\ge1`$, expand $`a/\varphi(a)=\prod_{p\mid a}(1+1/(p-1))`$
over subsets of primes. A product $`d`$ of distinct primes divides at
most $`Y/d`$ integers through $`Y`$. Summing the expansion gives

```math
\sum_{a=1}^Y\frac a{\varphi(a)}
  \le Y\prod_{p\le Y}\left(1+\frac1{p(p-1)}\right)\le2Y.
```

Indeed the product for $`2,3,5,7,11`$ is less than $`19/10`$ by direct
multiplication. Pair each larger prime $`p`$ with $`p-1`$. These pairs are
disjoint, with both entries greater than 10. The decreasing kernel
$`f(j)=1/(j-1)-1/j`$ gives $`2\sum_{p>11}f(p)\le1/10`$ by telescoping.
The remaining product is at most $`\exp(1/20)\le20/19`$ by the
geometric series bound. This also gives the empty-sum estimate at zero.

### Explicit finite bound

Suppose $`2N-1\le H\le3N-16`$. Put $`d=3N-H`$, $`\kappa=d/N`$,
$`Y=\lfloor d/8\rfloor`$, $`\eta=\kappa/4`$ and take $`A`$ to be all
positive holes through $`Y`$. Here $`16\le d\le N+1`$ so the chosen
$`\eta`$ is permissible. Before imposing coprimality there are exactly
$`\lfloor3d/4\rfloor-2a`$ candidate moduli above $`H+2a`$. Each complete
block of $`a`$ consecutive integers contains $`\varphi(a)`$ coprime entries.
If $`q`$ is the number of complete blocks, then

```math
qa\ge\lfloor3d/4\rfloor-3a\ge3d/8-1\ge5d/16.
```

Consequently $`c_a\ge(5d/16)\varphi(a)/a`$. Cauchy–Schwarz and the
reciprocal estimate give

```math
|A|^2\le\left(\sum_{a\in A}\varphi(a)/a\right)2Y
  \le\frac45\sum_{a\in A}c_a
  \le\frac{36N^2p_N(V)}{5\kappa}.
```

Taking square roots in the repair inequality yields

```math
|V\cap[1,2Y]|\ge T(2Y)-N\sqrt{\frac{36p_N(V)}{5\kappa}}.
```

The right side is positive exactly for
$`p_N(V)<5\kappa T(2Y)^2/(36N^2)`$. The floors matter in this test.

## 3. The half law for missing differences

For a missing $`b\ge1`$ let $`A_b(\eta)`$ contain the integers $`a>H/2`$
coprime to $`b`$ with $`M=2a+b`$ in the strip and $`M\le(3-\eta)N`$.
Here $`\gcd(a,M)=\gcd(a,b)`$ and $`2a<M`$. The Schur reduction says the
inverse gives a witness exactly when $`a,a+b`$ are both absent.

If all strip counts vanish, every edge in $`A_b(0)`$ is hit. Both
endpoints lie strictly between $`H/2`$ and $`(3N+b)/2`$. A speed can occur
once as a lower endpoint and once as an upper endpoint, so this
interval contains at least $`|A_b(0)|/2`$ speeds.

For $`0<\eta\le1/2`$ write $`A=A_b(\eta)`$. At least
$`[|A|-|V\cap A|-|V\cap(b+A)|]_+`$ edges fail, by counting the two
possible ways to hit them. The map $`(b,a)\mapsto(2a+b,a)`$ is injective.
The weight estimate from Section 2 therefore gives

```math
p_N(V)\ge\frac{4\eta}{9N^2}
\sum_{1\le b<3N,\ b\notin V}
[|A_b(\eta)|-|V\cap A_b(\eta)|-|V\cap(b+A_b(\eta))|]_+.
```

For $`V=\{2,4,\ldots,2N\}`$ and $`H=2N`$, odd $`b<N`$ gives opposite
parities, with both endpoints positive and at most $`2N`$. Exactly one
is present. In fact for $`N=4q+2`$ and $`b=1`$, the allowed $`a`$ are
$`N+1,\ldots,6q+2`$ and the window contains the doubles of
$`2q+1<i\le3q+1`$. This gives $`2q`$ tests and $`q`$ speeds. It proves
sharpness of the occupancy factor without claiming optimality of the
measure constant.

## 4. Four windows and additive pairs

Suppose $`N\le m<2N`$, $`H<2m`$ and $`m\notin V`$. No positive multiple
of $`m`$ is present. Fold a residue $`r\in[0,m)`$ to $`\min(r,m-r)`$.
There are $`\varphi(m)/2`$ unit folds. Let $`r_m`$ count coprime speeds,
$`h_m`$ count occupied unit folds and $`c_m=r_m-h_m`$. The band index
is one. A unit fold is empty exactly when both inverse residues
give witnesses. Thus

```math
K(m)+2h_m=\varphi(m),\qquad 2c_m=2r_m-\varphi(m)+K(m).
```

For integer $`X\ge0`$ with $`2X\le m+1`$, let $`u=u_m(X)`$ count positive
units below $`X`$ and $`W`$ count speeds in the four disjoint windows

```math
[1,X),\quad(m-X,m),\quad(m,m+X),\quad(2m-X,2m).
```

The four possible lifts of a unit fold $`t`$ are $`t,m-t,m+t,2m-t`$.
More generally the windows select precisely the speeds with fold
below $`X`$. At least $`u-K(m)/2`$ of these folds are occupied. At
least $`h_m-u`$ distinct speeds must occur outside. This proves

```math
u-K(m)/2\le W\le u+|V|-\varphi(m)/2+K(m)/2.
```

The upper bound counts each nonunit at most once. The strict upper
endpoints exclude the midpoint when $`m`$ is even.

Count pairs $`x<y`$ in $`V`$ with $`\gcd(x,m)=1`$ and either $`y-x=m`$
or $`x+y\in\{m,2m,3m\}`$. These conditions are exactly agreement of
unit folds, since $`0<x<y<2m`$. A fold with $`j`$ hits contributes
$`\binom j2`$ pairs and $`(j-1)_+`$ collisions. For $`0\le j\le4`$ the
former lies between the latter and twice the latter. Hence

```math
c_m\le P_m\le2c_m=2r_m-\varphi(m)+K(m)
  \le2|V|-\varphi(m)+K(m).
```

## 5. Three windows, conservation and the parity cutoff

Assume additionally $`m\le H`$ and $`2H<3m`$. Write $`n=H-m`$.
Then $`2n<m`$ and $`X=n+1`$ is allowed. The smallest possible fourth
lift in its window is $`2m-n>H`$. Write $`L,B,U`$ for the counts in
$`[1,n]`$, $`[m-n,m)`$ and $`(m,H]`$, respectively. With $`u=u_m(n+1)`$,

```math
u-K(m)/2\le L+B+U\le u+|V|-\varphi(m)/2+K(m)/2.
```

In particular, subtracting $`L+B`$ bounds the top count. The strict
cutoff matters. With $`N=m=4`$, $`H=6`$, $`V=\{1,2,6\}`$ the sum is
4 because two windows overlap, while the proposed upper bound is 3.

Let $`J=\{a:m-n\le2a<m\}`$ and $`Z`$ count holes in $`J`$. Each member
of $`J`$ is present, has its double present, or is a hole. The doubles
are distinct, so $`B\ge[|J|-|V\cap J|-Z]_+`$. If $`5H<6m`$ then
$`3a>H`$ and $`a<N`$ throughout $`J`$. Only $`a,2a`$ can be multiples in
range, hence a hole there is precisely a free modulus with
$`K(a)=\varphi(a)`$ by band zero. Combining the middle estimate with
the repair inequality, and denoting the number of holes through
$`\lfloor n/2\rfloor`$ by $`A`$, gives

```math
U\le n-T(n)+A+|V|-\varphi(m)/2+K(m)/2-[|J|-|V\cap J|-Z]_+.
```

### Conservation with explicit errors

The nonunits among $`1,\ldots,n`$ are among the $`m-\varphi(m)`$
nonunits modulo $`m`$. Substituting $`n-(m-\varphi(m))\le u\le n`$
gives, for $`W=L+B+U`$,

```math
n-(m-\varphi(m))-K(m)/2\le W
  \le n+[2|V|-\varphi(m)]_+/2+K(m)/2.
```

In a sequence with $`|V|\le N+o(N)`$, $`m=2N-o(N)`$,
$`m-\varphi(m)=o(N)`$ and $`K(m)=o(N)`$, this says $`W=n+o(N)`$.
It follows that $`U\le\varepsilon N+o(N)`$ exactly when
$`L+B\ge n-\varepsilon N-o(N)`$. For fixed positive $`\varepsilon`$
this still allows order $`\varepsilon N`$ exceptions. A vanishing
fraction requires $`\varepsilon\to0`$. The Lean result states the
finite inequalities from which these implications follow.

### Missing prime and exact covers

Assume $`p_N(V)=0`$, $`|V|\le N`$, $`2N-1\le H<3N`$ and a prime
$`p\notin V`$ with $`2H/3<p<\min(2N,H)`$. Then $`p\ge N`$. Set
$`n=H-p`$ and $`r=n\bmod2`$. The exact criterion for applying the
small-pair range throughout the low window is

```math
\lfloor n/2\rfloor\le\lfloor(3N-1-H)/3\rfloor
  \quad\Longleftrightarrow\quad
5H\le6N+3p-2+3r.
```

Indeed multiply $`3(n-r)/2\le3N-1-H`$ by two and substitute for $`n`$.
The correction is $`-2`$ for even $`n`$ and $`+1`$ for odd $`n`$. Under
this sufficient condition there are no low holes, so $`L\ge T(n)`$.
Now $`K(p)=0`$, $`u=n`$, $`\varphi(p)=p-1`$, and $`B\ge0`$. Thus

```math
U\le n-T(n)+N-(p-1)/2
  \le\frac{2n}3+\frac{2N-p+1}2+
  \frac{\lfloor\log_2 n\rfloor+1}4+\frac23.
```

For an explicit density statement let $`\varepsilon>0`$, $`n\ge16`$,
$`\varepsilon^2 n\ge16`$ and $`2N-p\le\varepsilon n`$.
Writing $`\ell=\lfloor\log_2 n\rfloor`$, induction from 4 gives
$`\ell^2\le2^\ell\le n`$. Hence $`4\ell\le\varepsilon n`$ and
$`16\le\varepsilon n`$. Substitution yields $`U/n\le2/3+\varepsilon`$.
In particular the upper limit is at most $`2/3`$ when $`n\to\infty`$
and $`2N-p=o(n)`$.

An error-free finite cap is false. Take $`N=3,H=6,p=5`$ and
$`V=\{2,4,6\}`$. For any $`t`$, two of $`0,2t,4t,6t`$ modulo one have
circular separation at most $`1/4`$ by the four cyclic gaps. Thus
the miss is zero. The parity threshold holds, yet the only integer
above the prime through $`H`$ is present.

## 6. Prime rigidity below twice the target

Take primes $`p<q<r<2N`$ with $`2N+H\le2p`$ and $`|V|\le N`$.
Then $`H<2N`$ and all three primes exceed $`H`$. Suppose $`K`$ vanishes
at these primes and at every positive modulus below $`N`$.
Let $`E=[1,N-1]\setminus V`$ and $`F=V\setminus[1,N-1]`$.
Counting gives $`|F|\le|E|+1`$. Each $`a\in E`$ has $`2a\le H`$,
since otherwise it would be free in band zero and give
$`K(a)=\varphi(a)>0`$.

For each prime $`j`$ on the list, $`a`$ is a unit below $`j/2`$.
The first-band fold $`\{a,j-a\}`$ must be occupied, and $`j>H`$
prevents other lifts. Therefore $`j-a\in V`$ and $`j-a\ge N`$.
If $`E`$ is nonempty, let $`a_0=\min E`$. All $`|E|`$ values in $`p-E`$
belong to $`F`$, as do $`q-a_0`$ and $`r-a_0`$, both larger than the
first set. This contradicts the count. Hence $`[1,N-1]\subseteq V`$.

Otherwise a tested denominator has a strict witness. Use $`D=2N`$
in the transfer inequality. The integer numerator in the uncapped
weight is at least one, while $`MNH\le4N^3`$. The cap $`1/(8N^2)`$
is also at least $`1/(4N^3)`$. Doubling gives $`p_N(V)\ge1/(2N^3)`$.

For the one-prime statement assume $`|V|<N`$ and $`2N+H<2p<4N`$.
Any free $`M\le N`$ supplies the weak time $`1/M`$ because every
speed then has distance at least $`1/M`$. Otherwise use
$`E=[1,N]\setminus V`$ and $`F=V\setminus[1,N]`$. Now $`|F|<|E|`$,
and again every missing $`a`$ has $`2a\le H`$. If $`K(p)=0`$, reflection
would put $`p-E`$ in $`F`$ because the strict cutoff gives $`p-a>N`$.
This is impossible. A strict witness at $`p`$ is also weak, completing
the claimed denominator alternative.
