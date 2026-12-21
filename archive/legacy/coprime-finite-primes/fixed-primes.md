# Compactness with a prescribed finite list of primes

**AI-assisted preprint for independent review, 16 December 2026.** Written proof. There is no formal verification.

Let $`B`$ be any finite set of primes above five containing a prime $`\ell\equiv2\pmod3`$. Set

```math
r=\prod_{p\in B}p,\qquad
G=\prod_{p\in B}\mathbf Z_p,\qquad
T=\sup_{a\ge1}\frac{M(r^a)}{r^a}.
```

Here $`M(n)`$ is the largest size of a subset of $`\mathbf Z/n`$ containing no $`x,y,x+y`$ with $`\gcd(x,y,n)=1`$. We allow repeated positions. We call such a triple primitive. On $`G`$ we test primitivity at the primes in $`B`$, and use Haar probability $`\mu`$. The supremum defining $`T`$ is also the supremum over all orders with prime factors in $`B`$ by pullback. The ordinary middle third modulo $`\ell`$ gives $`3T-1\ge1/\ell`$.

**Theorem 1.** Pull sets of residues back to $`G`$. Every sequence of sets avoiding primitive triples, of orders with prime factors in $`B`$ and densities tending to $`T`$, has a subsequence converging in measure to an indicator of measure $`T`$ with almost no primitive triples. Moreover for some $`\rho<1`$,

```math
0\le T-M(r^a)/r^a=O_B(\rho^a).
```

**Theorem 2.** Suppose that for some $`L\subseteq B`$ of size at most two,

```math
\sum_{p\in B\setminus L}\frac1p<3T-1. \tag{1}
```

Then there are $`b\ge1`$ and $`\epsilon>0`$ such that $`T=M(r^b)/r^b`$, and every primitive-triple-free set of the indicated orders with density greater than $`T-\epsilon`$ is contained, after pullback, in a maximizer at order $`r^b`$. In particular every maximizer at every level $`a\ge b`$ is the complete lift of a maximizer at level $`b`$.

In (1) one can use the more restrictive numerical hypothesis with $`1/\ell`$ on the right. For example one can fix the primes 7 and 11 and append any finite list of further primes whose reciprocals sum to less than $`1/11`$. The result gives no explicit bound on $`b`$ and does not settle finite attainment for arbitrary prime lists.

The [earlier approximation argument](finite-prefix.md#61-a-profinite-approximation-lemma) uses an increasing supply of distinct primes congruent to two modulo three. For a fixed list we obtain a gain at each of many powers of a single such prime. They all contribute in the **same** random multiplier experiment.

## 1. A strict gain on the residual set

**Lemma.** Suppose $`R\subseteq G`$ is measurable, $`\mu(R)>0`$, and almost all the unit elements of $`R`$ lie in a compact ordinary sum-free set of units. Here a unit is nonzero modulo each prime of $`B`$. There is a subset of $`R`$ of measure strictly greater than $`\mu(R)/3`$ avoiding primitive triples.

Take $`m_0`$ divisible by $`r`$, with prime factors in $`B`$ and $`m_0\equiv1\bmod3`$, such that the projection of the specified compact unit set modulo $`m_0`$ is sum-free. Such an order exists by compactness along the levels $`r^{2j}`$. If the units in $`R`$ have measure zero, take the projection to $`m_0`$ with weights given by the measures of the cells in $`R`$. Discard null cells. The zero label is isolated from primitive triples of these labels, since the two other positions would have to be units. Adjoin it freely. The nonzero labels have a primitive-triple-free subset of strictly more than one third of their weight when that weight is positive, by [Section 4 of the finite-prime proof](finite-prefix.md#4-a-strict-gain-for-the-residual-labels). This is the finite weighted statement there with the prescribed modulus $`m_0`$. Pull back and intersect with $`R`$.

Now suppose $`u=\mu(R\cap G^\times)>0`$. For an integer $`a`$ to be chosen, take

```math
m=m_0\ell^{2a},\qquad d_i=m_0\ell^{2i}\quad(0\le i\le a).
```

Draw $`y\bmod m`$ by the [one-third multiplier law](multipliers.md), with probability

```math
\Pr(y)=\frac{1}{m Z}\prod_{p\mid\gcd(y,m)}(1-\chi(p)),\qquad
Z=\prod_{p\in B}(1-\chi(p)/p),
```

where $`\chi`$ is the nonprincipal character modulo three. Keep $`x\in R`$ for which $`yx/m`$ lies in the half-open middle third of the circle. The expected measure is at least $`\mu(R)/3-1/(3m)`$, since each nonzero residue of $`x`$ has probability $`1/3`$ and the zero cell has measure $`1/m`$.

For every $`i`$, consider the outcomes where the character has exact order $`d=d_i`$, so that $`y=(m/d)v`$ with $`v`$ a unit modulo $`d`$. Each such outcome has probability at least $`1/(m Z)`$ because the only possible common prime of $`y,m`$ is $`\ell`$. Write $`d=3k+1`$. In coordinates $`vx\bmod d`$ the selected residues are $`[k+1,2k]`$. Also keep those at $`k`$. In the residues modulo $`d`$ the only possible new ordinary triple is $`k+k=2k`$, and both residues are units. This is excluded by the sum-free projection at $`m_0`$ after discarding the null exceptional unit elements of $`R`$. Indeed $`m_0\mid d`$ and multiplication by $`v`$ preserves that property.

For each unit $`x\in R`$ there is exactly one multiplier of order $`d_i`$ with $`vx=k\bmod d_i`$, since $`k`$ is a unit. The orders are distinct. Thus the expected measure of the enlarged set is at least

```math
\frac{\mu(R)}3-\frac1{3m}
  +\frac{(a+1)u}{mZ}.
```

Choose $`a`$ with $`(a+1)u>Z/3`$. Some outcome proves the lemma.

## 2. A compact limit

Pull each member of the sequence back to a level $`r^{a_j}`$ with $`a_j\to\infty`$. Use the [Fourier compact limit](../coprime-middle/README.md#31-a-compact-limit), retaining the compatible residue coordinates modulo every $`r^s`$ and including the Fourier lists for restrictions to multiples of every divisor of $`r`$, as in [primitive removal](primitive-removal.md). Pass to a subsequence. On a compact metrizable abelian group $`K`$ we obtain a weak limiting density $`0\le f\le1`$ of integral $`T`$. Its positive support $`A=\{f>0\}`$ has almost no primitive triples. The triple integral passes to the limit by the Fourier lists and finite inclusion-exclusion over $`B`$. Almost no triples means that the input pairs giving triples have Haar product measure zero.

The quotient by the connected component of zero, $`K/K^0`$, is exactly $`G`$ in the retained coordinates. Indeed all the indicated finite cyclic coordinates are present and the projection is onto by their Haar laws. Any character of finite order $`d`$ on $`K`$ is a finite product of coordinate characters and satisfies its order relation eventually at the finite stages. Thus $`d`$ has prime support in $`B`$ and at those stages the character factors through reduction modulo $`d`$. Passing to a constant choice among finitely many characters modulo $`d`$ shows that it factors through the retained coordinates in the limit. These characters separate points of the profinite quotient.

Any measurable set in $`G`$ with almost no primitive triples has measure at most $`T`$. On finite quotients of order $`r^s`$, its cells of relative density greater than $`1/2`$ are independent, meaning that they avoid primitive triples. In fact on a projected primitive triple with all three cell densities positive any two of those densities sum to at most one, by translation or reflection at a typical point of the third cell. This counts repeated positions. The majority approximations converge in measure by martingale convergence.

Let $`h`$ be the relative density of $`A`$ on the fibers over $`G`$. For almost every primitive triple of $`G`$ with all three values positive their sum is at most one, by connected Kneser on $`K^0`$. The argument with translated fibers and removal of null sets is exactly that of [Section 6.1](finite-prefix.md#61-a-profinite-approximation-lemma) and includes the case of trivial $`K^0`$. In particular

```math
\int_G h\ge T.
```

## 3. Rounding and three translates

Apply the measurable ternary rounding with retention of [Section 6.1](finite-prefix.md#61-a-profinite-approximation-lemma) to $`h`$. At times $`0\le t<1`$ it gives disjoint measurable $`X,R\subseteq G`$ with almost no primitive triples in $`X\cup R`$ meeting $`X`$. The time mean of $`1_X+1_R/3`$ dominates $`h`$ pointwise up to null sets.

For every such pair write $`b=\mu(X)+\mu(R)/3`$. We have $`b\le T`$. Indeed intersect $`R`$ with the ordinary sum-free set sampled at level $`r^s`$ by the multiplier law. This retains expected measure at least $`\mu(R)/3-1/(3r^s)`$, and its union with $`X`$ has almost no primitive triples. Let $`s`$ tend to infinity. By the time mean bound we therefore have $`b=T`$ for almost every time.

Fix such a time. Let $`D`$ be the set of units $`u`$ for which both $`X+u`$ and $`X-u`$ have null intersection with $`X\cup R`$. This is compact by continuity of translations in measure. Almost every unit of $`R`$ lies in $`D`$ by Fubini, since a triple involving a unit is primitive. If $`u,v,u+v\in D`$, the four sets

```math
X,\quad X+u,\quad X-v,\quad R
```

would be pairwise disjoint up to null sets. The intersection of the middle two translates is null by the condition at $`u+v`$. Their four measures sum to $`3T>1`$, impossible. Hence $`D`$ is sum-free.

If $`\mu(R)>0`$, Section 1 now gives a subset of $`R`$ of measure greater than $`\mu(R)/3`$ which could be adjoined to $`X`$. This contradicts the bound $`T`$. Thus $`\mu(R)=0`$ for almost every time. In the rounding the time spent at $`1/3`$ is consequently zero at almost every point. With retention, every point with $`h>0`$ and zero such time has value one for almost all times. It follows that $`\mu(h>0)\le T`$, so $`h`$ is an indicator and all integral inequalities are equalities. Since $`f\le1_A`$, the original $`f`$ is the lift of this same indicator.

Approximate that indicator in measure by clopen sets on $`G`$. On any such fixed approximation the symmetric difference with the finite sets converges to its symmetric difference with the indicator, by weak convergence on the retained coordinates. This gives convergence in measure of the pulled-back subsequence. Apply [geometric convergence, Section 3](prime-powers.md#3-geometric-convergence) to a maximizing sequence. Its limiting set meets all the assumptions there, with the cofinal levels $`r^{2a}\equiv1\bmod3`$. This proves Theorem 1.

## 4. Exact containment

Under (1), [the two-prime criterion](prime-powers.md#7-a-two-prime-criterion-for-exact-descent) shows that every limiting set in Theorem 1 agrees almost everywhere with the pullback of a maximizer $`Y`$ at some fixed level $`d=r^s`$. We show that all sufficiently late sets of the convergent subsequence lie inside this pullback.

At level $`d`$, all cells of $`Y`$ eventually have relative density above one half in the finite sets, since $`d`$ is fixed. If these sets meet an additional cell $`w`$ in positive measure, then $`Y\cup\{w\}`$ contains a primitive triple by maximality. A triple with two positions in $`Y`$ contradicts the pair bound of Section 2. Any remaining possibility has $`w`$ occurring at least twice, hence $`w`$ is a unit and all three positions are units, except potentially the relation $`w+0=w`$. The latter is impossible since $`0\notin Y`$. Indeed $`Y`$ has a unit by the [unit gap](units/) and $`T>1/3`$.

For the all-unit case consider the support $`W`$ of the finite set at level $`d`$, meaning all cells of positive density. No three units $`u,v,u+v`$ in $`W`$ can form a triple. In fact $`Y,Y+u,Y-v`$ would be pairwise disjoint by the pair bound, whereas $`3\mu(Y)>1`$. This proves the claimed containment. All the sets compared here are clopen, so containment up to measure zero is exact.

If there were no uniform $`b,\epsilon`$, for each $`j`$ one could find a set of density greater than $`T-1/j`$ with no containing maximizer at level $`r^j`$. Take a convergent subsequence by Theorem 1. The preceding paragraph gives containment in a fixed maximizing pullback eventually, and this pullback is also a maximizer at every higher level. This is a contradiction, proving Theorem 2.
