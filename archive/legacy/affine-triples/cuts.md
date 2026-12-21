# Bounding the height by separating the labels

[Statement and proof index](README.md)

We prove [Theorem 1](README.md#1-a-weighted-relation-on-the-rational-line). Multiplying all the labels by a common nonzero integer leaves the relation unchanged, so we take them integral.

## 1. A part where every cut is crossed

Use only the triples in a band $`H\le h_E<H^2`$. Write

```math
L=\sqrt{\log H},\qquad \delta=e^{-L/1000},\qquad
\kappa=\delta/2,\qquad \tau=e^{-L/100},\qquad P_0=e^{2L}.
```

Take $`H`$ sufficiently large in all the estimates. Suppose the weight in the band is at least $`\delta n^2`$.

Start with $`V`$. Whenever a current part has a partition into two nonempty sets $`A,B`$ for which the weight of its internal triples meeting both sets is less than $`\kappa |A||B|`$, divide that part and discard those triples. Any unordered pair contributes to $`|A||B|`$ at most once, so we lose at most $`\kappa n^2/2`$. Since the squares of the final sizes sum to at most $`n^2`$, there is a final part $`U`$ of size $`m`$ with internal weight at least $`\delta m^2/2`$.

Retain only this part and its internal triples. Let $`\mu`$ give mass $`1/m`$ to each label of $`U`$. Write $`\sigma`$ for the measure on unordered triples in the band giving each triple mass $`w(E)/m^2`$. Its total mass is at least $`\delta/2`$. By construction, for every $`A\subset U`$ the mass of triples meeting both $`A`$ and its complement is at least

```math
\kappa\mu(A)(1-\mu(A)). \tag{4}
```

The mass of triples with a vertex in $`A`$ is at most $`\mu(A)`$, by the pair bound. We will frequently sum over choices of one vertex $`x`$ in a triple, leaving the two others $`y,z`$ unordered. For any condition on $`\{y,z\}`$ the mass with that condition and $`d\mid b_x`$, summed in this convention, is at most the number of qualifying pairs divided by $`d m^2`$. These estimates also bound the corresponding events of existence of such a choice.

## 2. A count of congruences

Fix a prime $`p`$. Balls here mean residue classes in $`U`$ modulo nonnegative powers of $`p`$, including $`U`$ itself. Call a ball heavy when its $`\mu`$-mass is at least $`\tau`$. Let $`J_p`$ be the $`\sigma`$-mass of triples crossing at least one heavy ball, that is, having some but not all vertices in it. For $`P_0\le P\le H^2`$ we claim

```math
\sum_{P\le p<2P} J_p \ll 1+ L\sqrt{P/\tau}+P/\sqrt{H\tau}. \tag{5}
```

By (1) the cost of $`p`$ dividing at least one coefficient is at most $`1/p`$, already sufficient. On the other triples all three pair differences have the same $`p`$-valuation $`r`$. Indeed

```math
(b_x,b_y,b_z)=\pm\frac{(y-z,z-x,x-y)}
{\gcd(y-z,z-x,x-y)}. \tag{6}
```

The three labels lie in a common ball at depth $`r`$ and different children at depth $`r+1`$. Crossing a heavy ball requires that one of these children be heavy. Designate such a child by its label $`x`$, allowing all the choices for an upper bound.

For fixed $`y,z`$, ordered by numerical size, the depth $`r`$ is known. Given the child containing $`x`$, the relation gives

```math
-\frac{b_y}{b_z}=\frac{z-x}{y-x}.
```

Reducing the fraction on the right modulo $`p`$ after dividing both differences by $`p^r`$ uses only that child. Thus the ratio on the left must have one of at most $`1/\tau`$ prescribed residues modulo $`p`$.

Give the distinct ratios from the possible $`x`$ their weights $`w(E)`$, without the factor $`m^{-2}`$. Distinct $`x`$ do give distinct ratios by the displayed identity. Write $`\nu_p(a)`$ for the total weight reducing to the residue $`a`$, omitting fractions whose reduced denominator is divisible by $`p`$. The full ratio measure has mass at most one with atoms at most $`1/H`$. In the sum

```math
\sum_{P\le p<2P}\sum_{a\bmod p}\nu_p(a)^2
```

the diagonal contributes at most $`2P/H`$.
Each off-diagonal pair contributes at only $`O(L^2)`$ primes, since coincidence forces $`p`$ to divide a nonzero cross determinant of absolute value at most $`2H^4`$. Thus by Cauchy on at most $`2P/\tau`$ prescribed pairs $`(p,a)`$ the sum of the qualifying weights over primes is

```math
\ll \sqrt{(P/\tau)(P/H+L^2)}.
```

Summing over $`y,z`$, restoring $`m^{-2}`$ and allowing the triples with $`p`$ dividing a coefficient proves (5).

## 3. The largest balls of near-full mass

Call $`p`$ exceptional if there is any ball of mass in $`[\tau,1-\tau]`$. By (4) it has $`J_p\ge\kappa\tau/2`$. The mass lost by discarding triples for which any exceptional $`p\ge P_0`$ divides a coefficient is at most

```math
\sum_{\substack{P_0\le p\le H^2\\p\text{ exceptional}}}\frac1p
  \ll \frac{1}{\kappa\tau}
  \left(\frac1{P_0}+\frac{L}{\sqrt{P_0\tau}}
  +\frac{L^2}{\sqrt{H\tau}}\right)
  =o(\delta). \tag{7}
```

Indeed use (5) on intervals with $`P=2^j P_0`$, summing the last term over $`O(L^2)`$ intervals.

At a nonexceptional prime every heavy ball has mass greater than $`1-\tau`$. There is a deepest heavy ball $`B_p`$, contained in all the others. This follows from nesting or disjointness and from $`m\ge3`$, so sufficiently deep balls are not heavy. Put $`a_p=1-\mu(B_p)<\tau`$. A triple crossing $`B_p`$ with exactly one outside vertex $`x`$ has $`p\mid b_x`$ by (6). A triple with two outside vertices costs at most the mass bound from their pair. Applying (4) gives

```math
\kappa a_p(1-a_p)\le 1/p+a_p^2,
  \qquad a_p\le 2/(\kappa p), \tag{8}
```

since $`\tau=o(\kappa)`$. This uses the original measure of §1 before the discards in (7).

For a nonexceptional $`p`$, if $`p\mid b_x`$ yet $`x\in B_p`$, the pair $`y,z`$ must lie together in a ball of mass less than $`\tau`$. Indeed they agree to at least one more digit than either agrees with $`x`$, by (6). If both lie in $`B_p`$ they therefore share a child of it, and each child is light. Otherwise the first ball of the pair disjoint from $`B_p`$ is light as well. The number of ordered pairs lying together in some light ball is at most $`\tau m^2`$, by taking for each $`y`$ the first light ball along its chain. Discard this case for all nonexceptional $`p`$ between $`P_0`$ and $`H^2`$. By (1) the total loss is at most

```math
\sum_{P_0\le p\le H^2}\tau/p
  \ll \tau L^2=o(\delta).
```

Consequently on the surviving triples every prime factor of $`b_x`$ at least $`P_0`$ is in

```math
\mathcal J_x=\{P_0\le p\le H^2:\ p\text{ nonexceptional},
\ x\notin B_p\}.
```

By (8) the $`\mu`$-mean of $`|\mathcal J_x|`$ is $`O(L^2/\kappa)`$. Discard all triples with some vertex having $`|\mathcal J_x|>e^{L/20}`$. The vertex bound in §1 makes this a loss of $`o(\delta)`$.

## 4. Counting coefficients

For a nonzero integer $`b`$ write $`b_{\mathrm{sm}}`$ for the positive part of $`|b|`$ supported on primes $`p<P_0`$, retaining their full exponents. By (1), summing over possible smooth divisors, the mass of triples with some $`(b_x)_{\mathrm{sm}}>H^{1/8}`$ is at most

```math
\sum_{\substack{d>H^{1/8}\\p\mid d\Rightarrow p<P_0}}\frac1d
  \le H^{-s/8}\prod_{p<P_0}(1-p^{s-1})^{-1},
  \qquad s=1/(2L).
```

The product is at most $`L^{O(1)}`$. In fact $`p^s\le e`$, and the logarithm of the product is $`O(\sum_{p<P_0}1/p)=O(\log L)`$. For the last estimate the product of primes in $`(M,2M]`$ for integral $`M\ge2`$ divides $`\binom{2M}M\le4^M`$, giving $`O(1/\log M)`$ for their reciprocal sum. Sum at the powers of two. Thus the discard costs $`e^{-L/16}L^{O(1)}=o(\delta)`$.

At each remaining vertex $`x`$ the choices for $`b_x`$ number at most

```math
2 H^{1/8} (1+\lfloor L\rfloor)e^{L^2/20}< H^{1/4}.
```

Indeed there are at most $`L`$ prime factors at least $`P_0`$, counted with multiplicity, as $`|b_x|<H^2`$. Take their list from $`\mathcal J_x`$, and choose the sign and smooth divisor.

For fixed $`x,y`$, their two coefficients determine $`b_z`$ by the zero sum and then $`z`$ by the relation. Thus there remain at most $`H^{1/2}`$ completions per pair, each of weight at most $`1/H`$. This contradicts the surviving $`\sigma`$-mass $`\delta/2-o(\delta)`$ as $`H\to\infty`$. We have proved a bound of $`\delta n^2`$ on the band for all sufficiently large $`H`$. Sum over bands starting at $`H,H^2,H^4,\ldots`$ to get (2), for example with $`c=1/1000`$. The pair bound covers the remaining bounded values of $`H`$ after increasing the implied constant.
