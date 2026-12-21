# Common neighbors and short relations on pairs

[Main results and proof index](README.md)

We prove Theorems 1 and 2. All estimates denoted by $`N^{o(1)}`$ below are uniform when the small parameters in the divisor estimates are bounded by a fixed power of $`N`$. The original speeds themselves can be arbitrarily large.

## 1. Two counting estimates

Let $`Y\ge1`$ be at most a fixed power of $`N`$. For $`r=p/q>0`$ in lowest terms put $`H(r)=\max(p,q)`$, so $`H(v,w)=H(v/w)`$. We use the elementary bound $`\tau(n)=N^{o(1)}`$ for $`1\le n\le N^{O(1)}`$, where $`\tau`$ counts positive divisors. Indeed for fixed $`\epsilon>0`$ the factor $`e+1`$ at a prime power $`\ell^e`$ is at most $`\ell^{\epsilon e}`$ for $`\ell\ge2^{1/\epsilon}`$, and at each smaller prime a fixed multiplicative constant suffices. The same estimate holds for ordered factorizations into a fixed number of factors.

For a set $`W`$ of positive integers with $`|W|\le N`$ and a positive integer $`L\le N^{O(1)}`$, we have

```math
\sum_n \#\{(a,w):1\le a\le L,\ w\in W,\ aw=n\}^2
  \le L |W| N^{o(1)}. \tag{1}
```

We recall the [multiplicative argument](../polynomial-height/README.md#multiplicative-expansion). Give the finitely many relevant primes independent uniform phases on the complex unit circle and extend completely multiplicatively to $`\chi`$. Write $`F=\sum_{a\le L}\chi(a)`$, $`G=\sum_{w\in W}\chi(w)`$. By unique factorization the left side is $`\mathbb E|FG|^2`$. For each fixed integer $`j\ge2`$ the divisor bound on products at most $`L^j`$ gives $`\mathbb E|F|^{2j}\le L^j N^{o(1)}`$. Also $`\mathbb E|G|^2=|W|`$ and $`|G|\le |W|`$. Hölder gives a bound $`L|W|^{1+1/j}N^{o(1)}`$, proving (1) by taking $`j`$ arbitrarily large.

In particular the number of ordered pairs in $`W^2`$ with height at most $`Y`$ is at most $`Y |W| N^{o(1)}`$, since each provides an equality of products. More generally the number with reduced ratio $`p/q`$ satisfying $`pq\le Z`$, for $`1\le Z\le N^{O(1)}`$, is at most

```math
\sqrt Z |W| N^{o(1)}. \tag{2}
```

Split $`p,q`$ into dyadic intervals with upper endpoints $`P,Q`$. Apply Cauchy and (1) to equal products with one coefficient at most $`P`$ and one at most $`Q`$. In a nonempty pair of intervals $`PQ\le4Z`$, and there are only $`N^{o(1)}`$ intervals to consider.

## 2. A decomposition with two anchors

Fix positive integers $`x,y`$ with reduced ratio $`x/y=p/q`$. For any common neighbor $`z`$, meaning $`H(x,z),H(y,z)\le Y`$, write in lowest terms

```math
x/z=a/b,\qquad y/z=c/d,\qquad
u=\gcd(a,c),\quad v=\gcd(b,d).
```

Set $`a=u a_0`$, $`c=u c_0`$, $`b=v b_0`$, $`d=v d_0`$. Then

```math
p=a_0d_0,\qquad q=b_0c_0. \tag{3}
```

Indeed these two products are relatively prime by the four coprimalities. In particular $`p,q\le Y^2`$. For each of at most $`\tau(p)\tau(q)`$ choices in (3), these neighbors lie in the box

```math
z=\frac{x b_0}{a_0}\frac{v}{u},\qquad
v\le\frac{Y}{\max(b_0,d_0)},\qquad
u\le\frac{Y}{\max(a_0,c_0)}.
```

Its area is at most $`Y^2/H(x,y)`$, since the product of the two maxima dominates both $`p`$ and $`q`$. Thus even over all possible positive integers there are at most

```math
\tau(p)\tau(q)Y^2/H(x,y) \tag{4}
```

common neighbors. In any box with rational scale $`h=m/n`$ in lowest terms, an integer $`ha/b`$ requires $`n\mid a`$. If some such integer occurs we may replace the scale by $`m`$ and the numerator bound by its floor after division by $`n`$.

## 3. Descent in the height exponent

Suppose there are $`N^{2-o(1)}`$ pairs in $`V^2`$ of height at most $`Y`$, with $`Y\le N^{\theta+o(1)}`$. The sum over ordered $`x,y\in V`$ of the number of common neighbors in $`V`$ is at least $`N^{3-o(1)}`$, by Cauchy on the degrees. In particular there are $`N^{2-o(1)}`$ ordered anchor pairs each with at least $`N^{1-o(1)}`$ common neighbors. Quantitatively, if the pair count is at least $`\rho N^2`$, then at least $`\rho^2N^2/2`$ anchor pairs have at least $`\rho^2 N/2`$ common neighbors.

Fix $`\eta>0`$. If any such anchor pair has $`H(x,y)\ge N^{\theta-\eta}`$, the decomposition gives a box of area at most $`N^{\theta+\eta+o(1)}`$ containing at least $`N^{1-o(1)}`$ speeds. Otherwise we have $`N^{2-o(1)}`$ pairs of height at most $`N^{\theta-\eta}`$. Repeat the argument with the exponent decreased by $`\eta`$. Only boundedly many steps are possible by (1), since an exponent strictly below one is impossible. For each fixed $`\eta`$ this yields the asserted size of subset with area at most $`N^{\theta+\eta+o(1)}`$. Let $`\eta`$ tend to zero sufficiently slowly. Clearing denominators in a box proves the other direction of Theorem 1, and (1) excludes $`\theta<1`$.

## 4. Keeping a positive proportion at the minimum exponent

Suppose $`AB=N^{1+o(1)}`$ and $`Y=N^{1+o(1)}`$. If a positive integer $`w`$ has some integer neighbor in $`Q(h;A,B)`$ at height at most $`Y`$, write $`w/h=p/q`$ in lowest terms. Both $`p,q`$ are at most $`Y\max(A,B)`$ by using that neighbor. For a reduced fraction $`a/b`$ the ratio in question is $`pb/(qa)`$, with cancellation factor

```math
\gcd(pb,qa)=\gcd(p,a)\gcd(q,b).
```

Counting by reduced fractions and then dropping coprimality for an upper bound gives

```math
\begin{aligned}
  \#\{z\in Q(h;A,B)\cap\mathbb Z:H(w,z)\le Y\}
  &\le Y\sum_{a\le A,\ b\le B}\frac{\gcd(p,a)\gcd(q,b)}{\max(pb,qa)}\\
  &\le Y N^{o(1)}\min(A/p,B/q).
\end{aligned}
```

For the last inequality use $`\sum_{a\le A}\gcd(p,a)\le A\tau(p)`$ and $`\sum_{a\le A}\gcd(p,a)/a\le(1+\log A)\tau(p)`$ from summing over divisors, and the same estimates in $`b`$. Hence every $`w`$ with at least $`N^{1-o(1)}`$ such neighbors lies in the box at the same scale with dimensions enlarged by subpower factors. The enlargement is uniform for a common threshold.

Now suppose the pair count is at least $`(\delta-o(1))N^2`$. Choose $`\epsilon_N\to0`$ sufficiently slowly that at least $`N^{1-o(1)}`$ vertices have degree at least $`(\delta-\epsilon_N)N`$, by averaging. Call this set $`S`$. There are $`N^{2-o(1)}`$ incidences between $`V`$ and $`S`$. Use Section 3 with anchors in $`V`$ and common neighbors in $`S`$. By (1) we can choose two anchors of height at least $`N^{1-o(1)}`$ with at least $`N^{1-o(1)}`$ common neighbors in $`S`$. They give a box of area $`N^{1+o(1)}`$ containing a subset $`S'\subset S`$ of size at least $`N^{1-o(1)}`$.

The incidences from $`S'`$ to $`V`$ number at least $`(\delta-\epsilon_N)N|S'|`$. The vertices in $`V`$ with at most $`|S'|/\log N`$ neighbors in $`S'`$ account for at most $`N|S'|/\log N`$ of them. Thus at least $`(\delta-o(1))N`$ vertices each have at least $`N^{1-o(1)}`$ neighbors in the box. Enlarge the box as just proved, giving the preliminary bound $`(\delta-o(1))N`$.

## 5. Recovering the sharp coefficient

We partition almost all short pairs into boxes. Here a pair is short if its height is at most the given $`Y=N^{1+o(1)}`$. More precisely, there are disjoint sets $`V_i\subseteq V`$, each contained in a box of area at most $`N^{1+o(1)}`$, such that all but $`o(N^2)`$ short pairs lie within single sets $`V_i`$. The bound on area holds uniformly over the sets.

Fix $`0<\eta<1`$. While the remaining set $`W`$ has at least $`\eta N^2`$ short ordered pairs, the preliminary bound supplies a box of area at most $`N^{1+o(1)}`$ containing $`S\subset W`$ of size at least $`\eta N/2`$. Add to $`S`$ all vertices of $`W`$ with at least $`\eta^2 N`$ neighbors in $`S`$. The enlargement bound of Section 4 keeps this new set inside one box of area at most $`N^{1+o(1)}`$, by increasing each dimension if needed. Repeat until an addition would give at most $`\eta^2 N`$ new vertices, stopping just before that addition. This takes at most $`1+\eta^{-2}`$ steps. The resulting set $`V_i`$ has at most $`2\eta^2N^2`$ short ordered pairs from it to $`W\setminus V_i`$, counting separately the at most $`\eta^2 N`$ outside vertices with many neighbors and all other vertices. Remove $`V_i`$ from $`W`$ and continue.

There are at most $`2/\eta`$ removals. Thus at most $`9\eta N^2`$ ordered short pairs have been left out, including both orders of the crossing pairs. All bounds are uniform for this fixed number of applications to subsets, by the counting estimates above. Now decrease $`\eta`$ sufficiently slowly, proving the partition statement. The sets need not be maximal, and their containing boxes may overlap.

Put $`s_i=|V_i|/N`$, $`s=\max_i s_i`$. Under the hypothesis of Theorem 2 we have

```math
\delta-o(1)\le\sum_i s_i^2\le f(s),\qquad
f(s)=j s^2+(1-js)^2,\qquad j=\lfloor 1/s\rfloor.
```

Indeed we may first fill to total one with additional entries at most $`s`$. Moving mass between two intermediate entries toward the larger until one is zero or $`s`$ never decreases the sum of squares. The function $`f`$ is continuous and strictly increasing, taking $`1/j`$ to $`1/j`$. On $`[1/(j+1),1/j]`$ the quadratic formula gives exactly the inverse $`\Lambda`$ stated in Theorem 2. Hence $`s\ge\Lambda(\delta)-o(1)`$.

For sharpness take $`m=\lfloor1/\delta\rfloor`$ copies of $`\{1,\ldots,\lfloor \Lambda(\delta)N\rfloor\}`$ and one copy of length $`\lfloor(1-m\Lambda(\delta))N\rfloor`$, scaled by different nonnegative integer powers of $`N^4`$. All pairs within a copy have height at most $`N`$. Pairs between copies have height at least $`N^3`$, so a box of area $`N^{1+o(1)}`$ can meet at most one copy. The within-copy pairs have proportion $`\delta+o(1)`$ relative to $`N^2`$, as required.
