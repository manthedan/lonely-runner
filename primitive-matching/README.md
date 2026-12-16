# Primitive sums and a sharp matching bound

**Preprint for independent review, 16 December 2026.** AI-assisted mathematics. A written proof with [rational checks](check_matching.py) for finite comparisons. We have no Lean verification of this result.

Take two copies of the integers modulo $`n>1`$. Pick any set $`E`$ of allowed differences, of density $`\alpha`$. Join $`x`$ to $`y`$ when $`y-x\in E`$ and $`\gcd(x,y,n)=1`$. If $`P`$ is the smallest prime divisor of $`n`$, there is a matching of size at least

```math
n\left(1-(1-\alpha)^{\log P/\log(P/(P-1))}\right).
```

For instance, if every prime divisor is at least eleven, allowing at least half of all differences leaves at most one vertex in $`2^{25}`$ unmatched on either side. The exponent is best possible. The proof below gives a weighted version, handles infinite products and determines the equality cases.

[Sharp stability](matching-stability.md) · [Local density tests on integers](matching-local.md) · [Extension to many linear forms](matching-many.md) · [Finite stress test](stress_exchange.cpp)

## 1. Result

Let $`\mathcal P`$ be any nonempty set of primes with least element
$`P`$. Give $`G=H\times\prod_{p\in\mathcal P}\mathbf Z_p`$ its probability
Haar measure, where $`H`$ is an arbitrary compact abelian group.
A pair is **primitive** when no prime in $`\mathcal P`$ divides both
labels in their corresponding prime-adic coordinate. The factor
$`H`$ is unrestricted. Write

```math
K(p)=\frac{\log p}{\log(p/(p-1))}.
```

**Theorem.** Suppose $`E\subseteq G`$ is measurable and
$`A,B:G\to[0,1]`$ are measurable, with

```math
A(h)+B(h+q)\le1 \tag{1}
```

for almost all primitive pairs $`(h,q)`$ with $`q\in E`$. Then

```math
\boxed{\quad\int A+\int B\le1+(1-|E|)^{K(P)}.\quad} \tag{2}
```

This exponent is sharp. At interior density $`0<|E|<1`$ the following
are precisely the equality cases, up to null sets.

* $`E`$ is the set of multiples of $`P`$. Both functions are one there.
  On each other residue modulo $`P`$ they are constants adding to one,
  with a separate choice on each residue.
* If $`P=2`$ and $`3\in\mathcal P`$, another possibility is that $`E`$ is
  the union of the multiples of two and the multiples of three.
  Both functions are its indicator.

The result applies unchanged to finite cyclic groups, with $`\mathcal P`$
the set of prime divisors of the order. In the classification,
multiples of $`p`$ means labels divisible by $`p`$ in the tested
$`p`$-adic coordinate, with the other factors unrestricted.

To recover the matching assertion, take any independent set in the finite bipartite graph and let $`A,B`$ be the indicators of its two parts. Inequality (2) bounds its size by $`n(1+(1-\alpha)^{K(P)})`$. Its complement is a vertex cover, so the assertion follows from König's matching theorem. For $`E`$ the multiples of $`P`$, all multiples of $`P`$ are isolated on each side, attaining the claimed bound.

In particular, for arbitrary three measurable sets of profinite
integers with no positive measure of primitive solutions of $`x+y=z`$,

```math
|X|+|Y|+|Z|\le2 .
```

Use $`A=\mathbf1_X`$, $`E=Y`$, $`B=\mathbf1_Z`$ and $`K(2)=1`$.
If the three densities are interior, equality forces all three sets
to be the union of the multiples of two and the multiples of three.
Indeed the first equality pattern at two has at least one full partner for binary functions.
For a single set this gives the finite cyclic bound of
[Eberhard and Mellon, Proposition 5.4](https://doi.org/10.1112/blms.70154)
and identifies the unique extremizer at $`2/3`$.
When two and three are absent from the primitivity test, (2) has
exponent at least $`K(5)>7`$. If all primes below eleven are absent
it has exponent at least $`K(11)>25`$.

## 2. The cycle inequality

Let nonnegative costs on the nonzero residues modulo a prime $`p`$
be such that any nonempty sequence of total residue zero costs at
least $`p`$. If their increasing rearrangement is $`c_1,\ldots,c_{p-1}`$,
then

```math
\sum_{i=1}^r c_i\ge r(r+1)/2 \quad (1\le r<p). \tag{3}
```

Indeed, for any partition $`p=i_1+\cdots+i_k`$ into positive parts
below $`p`$, take in each part the set containing zero and the $`i_j`$
cheapest nonzero residues. The sum of the first $`k-1`$ sets has size
at least $`p-i_k+1`$ by [Cauchy–Davenport](https://www.sfu.ca/~mdevos/notes/misc/kneser.pdf). It meets the negative of the
last set in at least two elements. Using a nonzero one and omitting
any zero summands gives $`\sum_j c_{i_j}\ge p`$.

For integers $`n>r\ge1`$ there is a random partition of $`n`$ into
parts $`1,\ldots,r`$ such that each size occurs equally often in
expectation. Induct on $`n+r`$, the case $`r=1`$ being immediate.

* If $`2r\ge n`$, choose a pair $`i,n-i`$ with $`i`$ uniform from $`n-r`$
  through $`r`$. Mix this law with the induction law on the remaining
  initial interval of sizes if nonempty, choosing the mixture to
  equalize expected counts.
* If $`n\ge2r+2`$, concatenate a uniform pair summing to $`r+1`$ with
  the induction law for $`n-r-1`$ on all $`r`$ sizes.
* If $`n=2r+1`$, take a uniform pair summing to $`r+1`$ and add a
  part of size $`r`$. Mix with the law for $`n`$ on the first $`r-1`$
  sizes to compensate the extra part at $`r`$.

Apply this with $`n=p`$. Each expected count is $`2p/(r(r+1))`$,
proving (3). Consequently for every nondecreasing concave $`g`$,

```math
\sum_{i<p}g(c_i)\ge\sum_{i<p}g(i). \tag{4}
```

For $`g(s)=\min(s,t)`$ take minima in (3) after adding $`(p-1-r)t`$,
allowing $`r=0`$. The general case follows by piecewise linear
interpolation on the finite set of arguments.

## 3. Removing a prime

First take finitely many tested primes, with $`H`$ arbitrary.
All product integrals may be taken with completed product measure. For an arbitrary compact factor the same calculations are valid for Haar-measurable functions. Approximate in $`L^1`$ by continuous functions and then by finite sums of products of continuous functions on the factors. This gives product-measurable representatives up to null sets. The linear changes of variables used below preserve Haar measure and all the single-coordinate marginals in the tests have Haar law.

Use simultaneous layers $`\mathbf1_{A>s},\mathbf1_{B>1-s}`$,
$`0<s<1`$. The inequalities still hold on each layer. It suffices
to work with binary $`A,B`$, since the upper bound is independent
of $`s`$ and equality requires equality on almost every layer.

Use induction, exposing the smallest prime $`p`$ and assuming the
result for the tested primes above $`p`$. If there are no tested
primes then the inequality holds with every positive exponent,
by integrating (1) at a typical translation whenever $`|E|>0`$.
Let $`\ell`$ be any available exponent for the remaining primes,
possibly weakened.

Restrict the input to residue $`i`$ at $`p`$ and the output to
residue $`j`$. For $`(i,j)\ne(0,0)`$ the primitivity test at $`p`$
is automatic. The remaining test is exactly (1) on the smaller
product $`G'`$ with unrestricted factor $`H\times p\mathbf Z_p`$.
Indeed, subtract an integral representative of $`i`$ from the
input's $`p`$-adic coordinate, a representative of $`j`$ from the
output's, and their difference from the translation's.
All three fibers have their conditional Haar laws. Write $`E_0`$
for the translated fiber at residue zero, viewed as a set on $`G'`$.

Write $`a_i,b_j`$ for the conditional means of the two indicators
and $`u_j`$ for the conditional probability outside $`E`$ at residue
$`j`$. Set $`u=u_0`$, $`z=\sum_j u_j/p=1-|E|`$ and

```math
r=\sum_i(a_i+b_i-1),\qquad \delta=r/p,\qquad t=u^\ell.
```

For $`(i,j)\ne(0,0)`$ the tail theorem gives

```math
a_i+b_j-1\le u_{j-i}^\ell . \tag{5}
```

For each nonzero shift, averaging on that shift gives
$`u_j^\ell\ge\delta`$. The diagonal gives $`r\le1+(p-1)t`$.

For an ordinary index $`i\ne0`$ write $`m_i=\min(a_i,b_i)`$,
$`w_i=\max(a_i,b_i)`$. Then

```math
m_i\le u+(1-w_i)^\ell. \tag{6}
```

Indeed the diagonal excludes primitive triples from the two binary
sets and $`E_0`$. The primitivity condition on $`h,q,h+q`$ is invariant
under permutations and sign changes of the terms of the equation.
So apply the tail theorem with the larger binary set as the
translation set, and the smaller set and $`E_0`$ as the other two.

## 4. The range left by cycles at an odd prime

Here and through §6 suppose $`p\ge3`$. Write

```math
L=\log p,\qquad b=1/K(p),\qquad a=1/\ell,\qquad d=b-a>0 .
```

For $`p\ge23`$ choose $`d=2/(p(p+1)L)`$. This exponent is available
since $`K`$ increases, the next prime is at least $`p+2`$, and

```math
b-1/K(p+2)\ge\log(1+2/((p-1)(p+2)))/L\ge d.
```

At the smaller primes use the following table, where the other
rows are bounds used below.

```math
\begin{array}{c|rrrrrrr}
 p&3&5&7&11&13&17&19\\\hline
 \ell&7&12&25&32&46&54&70\\
 c&.898&.935&.966&.9725&.98&.983&.986\\
 r_0&.62&.29&.4&.03&.1&.002&.03
\end{array} \tag{7}
```

The target inequality is $`\delta\le z^{K(p)}`$. Its reverse, with equality allowed, is (8) below because $`p^b=p/(p-1)`$.
The cases $`z=0,1`$ follow directly from the shift bounds or the
trivial estimate. We may take $`\delta>0`$. Suppose $`0<z<1`$ and

```math
pz\le(p-1)r^b. \tag{8}
```

We will recover the equality case. Necessarily $`0<\delta<1`$,
since $`\delta=1`$ would force $`t=1`$ on the ordinary diagonal and
$`u_j=1`$ on every nonzero shift. Also $`t<\delta`$, as otherwise
$`z\ge\delta^a>\delta^b`$.

Give nonzero residue $`j`$ cost $`(u_j^\ell-t)/(\delta-t)`$. Every
nonempty zero sum costs at least $`p`$. A shortest counterexample
would have distinct partial sums up to the return to zero. They
give a cycle through zero with the indicated differences. Fix all
other residues. Summing (5) on this permutation would give
$`r<pt+p(\delta-t)=r`$. Thus by (4), with $`x=t/\delta`$,

```math
\frac{pz}{\delta^a}\ge
                    \sum_{j=0}^{p-1}(x+j(1-x))^a=:f(x). \tag{9}
```

Put $`\chi=.3^\ell`$, $`T=(p-1)\chi`$ and $`C=\sum_{j=1}^{p-1}j^a`$.
We have

```math
.3+(1-\chi)C>p(p-(p-1)\chi)^{-d}. \tag{10}
```

Numerical details for this and all other range bounds are given
in §8. The diagonal implies $`\delta\le1/(p-(p-1)x)`$. By (8)–(9)
we have $`f(x)\le p(p-(p-1)x)^{-d}`$. The left side is concave and
the right side convex, agreeing at one. At $`\chi`$ the left side is
at least $`.3+(1-\chi)C`$, so necessarily $`x<\chi`$.

Consequently $`u<.3`$ and $`r\le1+T`$. Also

```math
u+(1-\chi)C(r/p)^a\le(p-1)r^b. \tag{11}
```

For $`p\ge23`$, (11) implies $`r>r_0=e^{-.7p}`$. For smaller primes
put $`R=\min(1,r)`$ and use

```math
(1-\chi)Cp^{-a}/(p-1)>c+T,\qquad c>r_0^d .
```

Then (11) gives

```math
R^d>c+u/(p-1),\qquad r>r_0. \tag{12}
```

For $`r>1`$ use $`r^b\le1+T`$ here. In particular $`u<.28`$ throughout
(7).

## 5. A concentrated tail and large shifts

For $`y\in G'`$ put

```math
\Delta(y)=1-\prod_{q>p,\ q\mid y}(1-1/q),
```

using the tail primes. This is the measure of labels sharing a
prime with $`y`$. Use the moment bound

```math
\Pr(\Delta\ge v)\le M(1-v)^s\quad(0\le v\le1) \tag{13}
```

where $`s=2p,M=25`$ for $`p\ge23`$. For the smaller primes take $`s=32`$
and $`M=10^5,400,20,7`$ at $`3,5,7,\ge11`$ respectively. See §8.

At each ordinary index,

```math
m_i\le M(1-w_i+u)^s. \tag{14}
```

For almost any fixed label in the smaller binary set, all but at
most mass $`u`$ of the larger set must share a prime with the fixed
label, by the diagonal test. Thus $`\Delta\ge w_i-u`$ there. Also,
for any $`(i,j)\ne(0,0)`$ with $`v=a_i+b_j-1\ge0`$,

```math
u_{j-i}\ge G(v):=
                   \max(v^a,1-M(1-v)^s). \tag{15}
```

For a typical fixed translation in $`E_{j-i}`$ the binary sets
overlap after translation in mass at least $`v`$, necessarily at
nonprimitive partners. Thus its $`\Delta`$ is at least $`v`$.
Combine (13) and (5).

Drop the $`k`$ ordinary indices with $`a_i+b_i<S`$, using $`S=0`$ when
none are to be dropped. Suppose $`m_i\le U`$ at all retained ordinary
indices. Then

```math
\begin{aligned}
 r&\le1+T-k(1-S),\\
 pz&\ge u+(p-1-k)G\big(\max(\delta,
                         r+k(1-S)-2U-T)\big)+k\delta^a .
\end{aligned} \tag{16}
```

The first line sums the diagonal. Form sets $`X,Y`$ containing zero
in both. Assign every retained ordinary index to $`X`$ if $`a_i\ge b_i`$
and to $`Y`$ otherwise. Since $`|X|+|Y|=p+1-k`$, at least $`p-1-k`$
nonzero shifts occur in $`Y-X`$ by Cauchy–Davenport. For each such
pair $`i\in X,j\in Y,i\ne j`$,

```math
a_i+b_j-1\ge r+k(1-S)-2U-T.
```

For two nonzero indices, bound the diagonal excess at zero by one,
$`b_i+a_j`$ by $`2U`$, the dropped terms by $`S-1`$ and all other terms
by $`t`$. If one index is zero use the trivial bound one at its
unused mass and $`U`$ at the unused ordinary mass. Also every nonzero
shift has a pair of excess at least $`\delta`$ by averaging.
Apply (15) on the displayed shifts and (5) on the others.

The following choices work.

```math
\begin{array}{c|rrrrrr}
 &3&5,\ u\le.16&5,\ u>.16&7&11\ldots19&p\ge23\\\hline
 S&0&.57&0&.65&.75&.8\\
 U&.0002&.0001&.0001&10^{-6}&3\cdot10^{-8}&e^{-1.2p}
\end{array} \tag{17}
```

Here are the estimates. At $`p=3`$, (12) and
$`R^d\le1-d(1-R)`$ imply

```math
r-2u\ge(1-4d)R+4(d+c-1)>.555.
```

Thus every ordinary sum $`a_i+b_i\ge r-T`$ exceeds both $`.6`$ and
$`2u+.55`$. By (6) we have $`m_i\le u+.7^7`$, so by (14)
$`m_i\le10^5(.45+.7^7)^{32}<.0002`$.
At $`p=5,u>.16`$, (12) gives $`R^d>.975`$, hence $`R>.63`$.
The function $`R-8(R^d-c)`$ is increasing on $`[.63,1]`$ and exceeds
$`.311`$ there. Thus $`r-T-2u>.31`$ and the ordinary sums exceed $`.62`$.
Use (6) to get $`m_i\le u+.69^{12}`$, then (14) to get
$`m_i\le400(.69+.69^{12})^{32}<.005`$, then again
$`m_i\le400(.53+.005)^{32}<.0001`$.

For the other columns of (17) below $`23`$, start with
$`m_i\le u+(1-S/2)^\ell`$ by (6), then iterate
$`m_i\le M(1-S+u+m_i)^s`$ from (14). Using $`u\le.16,.21,.28`$
at $`5,7,\ge11`$ respectively, valid successive upper bounds are

```math
\begin{array}{c|rrrr}
 5&.178&.086&.0015&.0001\\
 7&.2101&.0048&.000001&\\
 11\ldots19&.280001&.0084&.00000003&
\end{array}
```

For $`p\ge23`$, use $`w_i\ge.4`$ then $`w_i\ge.8-m_i`$ in (14).
Successive bounds are $`25(.9)^{2p}<.2`$, $`25(.7)^{2p}<.001`$
and $`25(.501)^{2p}<e^{-1.2p}`$.

## 6. Finishing the odd-prime step

We have

```math
D:=\frac{2U+T}{r}<\min\big(d/10,.01/(p-1)\big),
           \qquad (p-1)T<.001. \tag{18}
```

For the small primes substitute $`r>r_0`$ in (7), (17). For
$`p\ge23`$ use $`\ell>(p-1)L>2.8p`$ and $`T<e^{-2.6p}`$ to get
$`D<3e^{-.5p}<p^{-3}<d/10`$.

If $`k\ge1`$ in (16), the ratio of the displayed argument of $`G`$
to $`r`$ is at least

```math
\frac{1-2U}{1+T-k(1-S)}\ \ge\ \frac1{1-k(1-S)+.002}
                     =:1/Y .
```

Indeed $`r\le1+T-k(1-S)`$ and $`2U+T<.002`$. Thus

```math
\frac{pz}{r^a}\ge (p-1-k)Y^{-a}+kp^{-a}
              \ge p-1+a\big((p-1-k)\log(1/Y)-kL\big)>p-1 .
```

To check strictness, at $`5,7`$ only $`k=1`$ is possible by $`r>r_0`$.
Here $`5(.572)^3<1`$ and $`7(.652)^5<1`$. For $`11\le p\le19`$
we have $`k\le3`$, and $`p^k(1.002-k/4)^{p-1-k}<1`$, checked at
$`p=11`$ for $`k=1,2,3`$ and decreasing thereafter. For $`p\ge23`$
we have $`k\le5`$ and $`(p-6)\cdot.198>L`$.
This contradicts (8) since $`r<1`$.

For $`k=0`$ use the same inequalities to obtain

```math
\frac{pz}{r^a}\ge u/r^a+(p-1)(1-D).
```

If $`r\le.9`$ this contradicts (8) since $`r^d\le1-.1d`$.
If $`u\ge.05`$ it also contradicts (8), since $`u/r^a>.025`$
and $`(p-1)r^d\le(p-1)(1+T)`$.

It remains that $`r>.9`$ and $`u<.05`$. Put $`w=(1-r)_++u<.15`$.
We have $`(p-1)t\le u/p^3`$. Also $`(p-2)t\le.01u`$ since $`u<.05`$ and either $`p\le19,\ \ell\ge7`$ or $`\ell>2.8p`$. Every ordinary sum is at least
$`r-(p-2)t`$, hence

```math
m_i\le M(1.01w+m_i)^s.
```

If $`m_i>w/100`$, this is impossible since $`m_i\le U\le.0002`$
and $`102M(.16)^{s-1}<1`$. Thus (16) can now use $`U'=w/100`$
and replace $`T`$ by $`(p-1)t`$ throughout. The argument of $`G`$
is at least $`1-1.03w`$. Hence

```math
pz\ge u+(p-1)(1-M(1.03w)^s)
                   \ge u+(p-1)(1-w/p^3)
                   \ge(p-1)r^b .
```

For $`r\le1`$ use $`r^b\le1-b(1-r)`$ and $`b>1/p^3`$ in the last
step. For $`r>1`$ use $`r-1\le(p-1)t\le u/p^3`$.
The comparison is strict when $`w>0`$. Thus (8) forces $`u=0`$,
$`r=1`$ and $`z=(p-1)/p`$, proving the odd-prime inequality.

At interior equality $`E`$ must be the full set of multiples of $`p`$.
Summing the diagonal now gives $`a_0=b_0=1`$ and $`a_i+b_i=1`$ at
each ordinary index. By (6) we have $`m_i\le m_i^\ell`$, so
$`m_i=0`$. Averaging the layers gives the asserted complementary
constants in each ordinary residue.

## 7. The prime two and passage to general products

For $`p=2`$ take $`\ell=K(3)`$, so $`(2/3)^\ell=1/3`$. If three is
absent one can adjoin it with the inputs independent of its label.
As above consider $`0<z<1`$ and suppose $`r\ge u+v`$, where $`v=u_1`$.
By the two off-diagonals of (5), $`2v^\ell\ge r\ge u+v>0`$,
so $`v\ge2/3`$. With $`m=m_1`$, $`W=w_1`$, we also have
$`r\le v^\ell+m`$ by keeping one off-diagonal bound and bounding
the unused zero mass by one. Further $`r\le m+W`$. Thus with
$`y=m-u`$ and $`t'=v^\ell`$,

```math
y\ge v-t',\qquad W\ge v-y,\qquad
                  y\le(1-W)^\ell
```

by (6). Since $`W\ge y`$, these imply

```math
y\le1/3,\qquad y^{1/\ell}-y\le1-v.
```

On $`[v-t',1/3]`$ the concave function $`y^{1/\ell}-y`$ takes
values at least $`1-v`$ at both endpoints. Indeed $`v\ge2/3`$,
and for the lower endpoint use

```math
(t')^{1/\ell}-t'-(1-t')^\ell\ge0,
```

which follows by concavity on $`[1/3,1]`$ with zeros at the ends.
Both comparisons are strict if $`2/3<v<1`$.

When $`v=1`$ the diagonal yields $`1+u\le r\le1+u^\ell`$,
forcing $`u=0`$ and $`r=1`$ by interiority. Classification is as
in §6. At $`v=2/3`$, $`y=W=1/3`$ follows, hence $`u=0`$,
$`m=W=1/3`$, $`a_0=b_0=1`$ and $`r=2/3`$. Both off-diagonal bounds
are sharp on the tail at three. By §6 the odd part of $`E`$ is
the multiples of three among the odd labels, and both binary
sets on that residue are the same set, since their off-diagonal
partners are full. This applies to almost every layer.
If three was absent, independence excludes this case.
This proves the theorem on finite products. The stated examples
give equality by inspection.

For an infinite product first use simultaneous layers on $`A,B`$
themselves. For each of the three binary sets project to $`H`$ and
the first $`n`$ primes, retaining fibers of relative measure above $`.9`$.
The measures converge to the original measures by martingale
convergence. For almost any pair satisfying the three projected
tests, the conditional probability of satisfying the three original
tests is at least $`.7`$ by the union bound. The probability of
failing primitivity on the tail is at most
$`\sum_{q\text{ in tail}}q^{-2}=o(1)`$. Fubini thus gives the exact
exclusion on each sufficiently long finite product. Take limits.
The equality argument at a single prime now applies to arbitrary
tails using the inequalities already proved.

Finite cyclic groups lift to the prime-adic products by reduction.

## 8. Details of the elementary estimates

For (13) use Markov's inequality on the moment

```math
\mathbb E(1-\Delta)^{-s}=
          \prod_{q>p}\Big(1+\big((q/(q-1))^s-1\big)/q\Big).
```

For $`s=32`$ the products up to $`97`$ at $`p=3,5,7,11`$ are less
than $`76000,300,15,5.1`$. For $`q\ge101`$ use
$`e^{32/(q-1)}-1<40/(q-1)`$ and telescope over odd integers with
$`1/(q(q-1))\le(1/(q-2)-1/q)/2`$. The remaining factor is at
most $`e^{20/99}<1.23`$. For $`s=2p`$ the logarithm of the whole moment
is at most

```math
(e^2-1)p\sum_{q>p,\ q\text{ odd}}\frac1{q(q-1)}
        \le(e^2-1)/2<\log25
```

by convexity of the exponential on $`[0,2]`$.

For the large-prime estimates in §4, integrate the concave logarithm
on $`[1/2,p-1/2]`$ using the midpoint rule. Since
$`a\ge(1-3/(2p))/(pL)`$ and $`e^s\ge1+s`$,

```math
C\ge p-1+a\sum_{j=1}^{p-1}\log j
    \ge p-1+a\big((p-1/2)L-p+1/2\big)
    \ge p-\Gamma,\quad \Gamma=\frac1L+\frac2p-\frac2{pL}.
```

As $`d(.7p+L)<.04`$, use $`1-e^{-s}\ge.98s`$ on this range to get

```math
\begin{aligned}
 p(1-(r_0/p)^d)&\ge.98pd(.7p+L)>1.3/L>\Gamma+\chi C,\\
 p(1-(p-(p-1)\chi)^{-d})&\ge.98pd\cdot.999L>1.85/p .
 \end{aligned}
```

Here $`2L/p<.28`$ and $`\chi C<e^{-2p}`$. Finally
$`\Gamma-1.85/p=(1-2/p)/L+.15/p<.299`$ by checking $`p=23`$ and
differentiating. This proves (10) and the bound $`r>r_0`$ from (11).

For completeness, the only comparisons involving roots or
logarithms at the small primes are strict with the following
lower bounds. Each $`\ell`$ is smaller than $`K`$ at the next prime
by direct integer powers. The second column below bounds the
difference of the two sides of (10). The last two bound the
margins in the two estimates preceding (12).

```math
\begin{array}{c|rrr}
 p&\text{(10)}&\text{first margin}&\text{second margin}\\\hline
 3&.063&.00060&.00049\\
 5&.003&.00021&.00117\\
 7&.085&.00087&.00129\\
 11&.007&.00037&.00185\\
 13&.055&.00075&.00156\\
 17&.017&.00027&.00073\\
 19&.055&.00096&.00019
\end{array}
```

These entries are easily reproduced by taking $`\ell`$th roots down
to $`10^{-10}`$ by integer bisection and bounding logarithms on
$`[1,2]`$ by the first 16 terms of
$`2\sum_{j\ge0}v^{2j+1}/(2j+1)`$, where $`v=(x-1)/(x+1)`$, with
error at most $`2v^{33}/(33(1-v^2))`$. Reduce general arguments by
powers of two. Strict comparisons of powers with nonrational
exponents can then be made after taking logarithms.

## 9. Checks and attribution

The [optional checker](check_matching.py) verifies the finite
comparisons using only rational arithmetic. The
[independent stress test](stress_exchange.cpp) enumerates all
choices of $`E`$ modulo $`3,5,6,7,10,15,21,22`$ and finds the optimal
deficiency by bipartite matching.

```sh
python3 -IB check_matching.py
g++ -O3 -std=c++20 stress_exchange.cpp -o ./stress_exchange
./stress_exchange
```

The stress test uses floating point only for the final comparison against the analytic bound and plays no role in the proof. The checker uses the Python standard library. Run with assertions enabled.

This work arose in testing coprime pairs for the Lonely Runner problem. OpenAI Codex and collaborating AI agents generated the proof and code under human direction. [Eberhard and Mellon](https://arxiv.org/pdf/2410.06999#page=13) introduced the related finite extremal problem and proved the $`2/3`$ bound. We use classical matching and sumset theorems. The accompanying stability paper gives the analytic details of the prime product estimate it uses.
