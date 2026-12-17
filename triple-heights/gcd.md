# Removing triples with different pair gcds at the independent baseline

[Main results and proof index](README.md)

Let $`V\subset[1,N^C]`$ consist of at most $`N`$ distinct positive integers, with $`C`$ fixed. Write $`G=\gcd(x,y,z)`$ and

```math
u=\frac{\gcd(x,y)}G,\qquad v=\frac{\gcd(x,z)}G,\qquad
w=\frac{\gcd(y,z)}G.
```

Use the scores in [the raw surplus, §2](central.md#2-the-capped-mixed-term), **before** moving any labels, with mixed scores suppressed whenever the discarded hit has numerator gcd $`>K`$, where $`K=N^{o(1)}`$. Denote the pointwise score by $`S(x,y,z;t)`$.

**Proposition.** Fix $`\epsilon>0`$. Among ordered triples of distinct labels let $`\mathcal A`$ consist of those with $`\max(u,v,w)\ge N^\epsilon`$. Then

```math
\sum_{\mathcal A}\int S(x,y,z;t)\,dt
  \le \frac8{N^3}|\mathcal A|+O(N^{-c})
\tag{1}
```

for some $`c=c(\epsilon)>0`$. The same holds after restricting to any union of products $`X\times Y\times Z`$ obtained by partitioning each label position into $`N^{o(1)}`$ classes. Thus an earlier deletion by dyadic speed ranges, for instance, is compatible with this bound. An additional exact cutoff $`\max(x,y,z)/G>P_N`$ is allowed on both sides for any $`P_N`$. No coverage or energy hypothesis is used in (1).

## 1. Conditional raw counts

Fix $`g\in[1,N^C]`$, choose $`\theta=gt\bmod1`$, and average over the $`g`$ possible lifts $`t=(\theta+j)/g`$. For any speed $`z`$ set $`d=g/\gcd(g,z)`$, $`a=z/\gcd(g,z)`$. The conditional probability of a raw hit is

```math
P_z(\theta)=\frac1d\sum_{n\in\mathbb Z}
\mathbf1_{\{|a\theta-n|\le d/N\}},
```

since the $`d`$ residues of $`a j\bmod d`$ are equidistributed. Its integral in $`\theta`$ is $`2/N`$. For **any** subset $`Z`$ all of whose speeds have $`d\ge N^\epsilon`$, we have

```math
\left\|\sum_{z\in Z}(P_z-2/N)\right\|_2
  \le N^{-\epsilon/2+o(1)}. \tag{2}
```

In fact for $`z,z'`$ use the overlap of two real intervals of lengths $`2d/(Na),2d'/(Na')`$ at the signed center displacements. These displacements are the lattice of mesh $`1/\operatorname{lcm}(a,a')`$ with multiplicity $`\gcd(a,a')`$ per period. This identity counts the full periodic sums even when a window is longer than one period, by unfolding the common translates on the line. Each half of the lattice away from zero is bounded by the corresponding integral times the reciprocal mesh, since overlap is even and nonincreasing for positive displacement. Dividing by $`dd'`$ gives a nonzero-displacement contribution $`\le4/N^2`$ to $`\int P_z P_{z'}`$. The zero displacement adds exactly

```math
\frac{2\gcd(a,a')}{N\max(d'a,d a')}
  \le \frac{2}{N^{1+\epsilon}}
  \frac{\gcd(a,a')}{\max(a,a')}.
```

At fixed $`d,d'`$ each $`a`$ or $`a'`$ comes from at most one speed on the corresponding side. Ordering the two numerators by size and using

```math
\sum_{b\le a}\gcd(a,b)/a\le\sum_{s\mid a} s\lfloor a/s\rfloor/a=\tau(a)
```

bounds the sum of the last gcd ratios by $`N^{1+o(1)}`$. There are at most $`\tau(g)^2=N^{o(1)}`$ denominator pairs. This proves (2), including the diagonal.

## 2. A conditional majorant for the two labels divisible by $`g`$

At $`\theta`$ test all labels $`b`$ divisible by $`g`$ at the projected speeds $`b/g`$. Count the distinct active centers among these as $`U=U_g(\theta)`$. The projected hits correspond exactly to the raw hits of these labels for each lift. Distinct centers and coincidence are preserved. Indeed with any fixed real lift of $`\theta`$ the projected numerators are unique, and the actual centers at $`t=(\theta+j)/g`$ are the projected centers translated by $`j`$ and divided by $`g`$. All projected centers lie within $`1/N`$ of the given lift of $`\theta`$, so there is no ambiguity modulo one. Every active center has a retained hit for the full list. Thus $`U\le X(t)`$ for the retained count $`X`$. Also

```math
\mathbb E_\theta U^2\le 2+4=6
```

from the first moment of all projected hits and the distinct-center pair estimate at projected speeds.

At a projected active center admit as candidates its least speed and all projected speeds whose projected numerator has gcd at most $`K`$ with that projected speed. There are at most $`K+1`$ candidates there, by reducing the center fraction. For every lift these include any label of this core that appears in a positive score. Indeed a retained hit must be least at its projected center among core labels. For a discarded hit with actual numerator $`m=n+j b/g`$, the projected gcd $`\gcd(n,b/g)`$ divides $`\gcd(m,b)`$.

For $`g\mid x,y`$ define

```math
Q_{xy}(\theta)=
  \mathbf1_{\{x,y\text{ candidates at different active centers}\}}\,
\min(1,24/\max(1,U)).
```

This $`Q_{xy}`$ depends only on $`\theta`$ and dominates either positive score of any triple on these two labels, since each score is at most $`\min(1,8/(X-2))`$ and $`X\ge U`$. Hence with $`I_z(t)`$ the raw hit indicator,

```math
S(x,y,z;t)\le Q_{xy}(\theta)I_z(t),\qquad
\int Q_{xy}\le\frac4{N^2},\qquad
\sum_{x,y:\,g\mid x,y}Q_{xy}\le24(K+1)^2 U. \tag{3}
```

The order of the positions of the core pair is immaterial. In particular **any** subsum in the last bound has $`L^2`$ norm $`N^{o(1)}`$. The same holds if the terms are signed with coefficients bounded by $`N^{o(1)}`$.

## 3. Partition and truncated divisibility tests

Set $`\rho=\min(\epsilon,1)/20`$. Call a positive divisor $`d`$ frequent if at least $`N^{1-\rho}`$ labels are multiples of $`d`$. The number of frequent divisors is at most $`N^{\rho+o(1)}`$, by summing $`\tau(b)`$ over the list. The number of pairs with gcd that is not frequent is at most $`N^{2-\rho+o(1)}`$, by fixing the first label and going through its divisors. By the $`O(K/N^2)`$ pair loads from [the capped score](central.md#2-the-capped-mixed-term), all scores on triples involving one such pair cost at most $`N^{-\rho+o(1)}`$.

Order the three pair positions once and assign each triple of $`\mathcal A`$ to the first pair for which the defect is at least $`N^\epsilon`$. For a given position rename the two labels $`x,y`$ and the third $`z`$. Fix

```math
g=\gcd(x,y)\ \text{frequent},\qquad
b=G=\gcd(g,z),\qquad g/b\ge N^\epsilon.
```

This fixes the two-label condition $`\gcd(x,y)=g`$ and the one-label condition $`\gcd(g,z)=b`$. The earlier pair positions impose a subset of the two further tests

```math
\gcd(x,z)<bN^\epsilon,\qquad \gcd(y,z)<bN^\epsilon.
```

Put $`f(n)=\mathbf1_{n<bN^\epsilon}`$ and $`a_d=\sum_{e\mid d}\mu(d/e) f(e)`$. For each required test, say on $`x,z`$, replace its indicator by

```math
F(x,z)=
  \left(\sum_{\substack{d\mid x,\ d\mid z\\d\ \text{frequent}}}a_d\right)^2.
```

This is exact whenever $`\gcd(x,z)`$ is frequent, since all its divisors are then frequent, and $`f^2=f`$. It is nonnegative and bounded by $`N^{o(1)}`$ everywhere, since $`|a_d|\le\tau(d)`$ and all contributing $`d`$ divide $`x`$. Let $`F_*`$ be the product of the required replacements, using one if neither test is required. It has an expansion with at most $`N^{4\rho+o(1)}`$ terms of the form

```math
A(x,y)\,\mathbf1_{z\in Z'}
```

where $`|A(x,y)|\le N^{o(1)}`$. This follows by expanding the two squares and putting the divisibility tests on $`z`$ into $`Z'`$.

For the version involving extra classes, fix one allowed product of classes in this calculation. The first two classes restrict the pair condition and the third restricts the one-label condition. One may also intersect the desired family with the exact cutoff

```math
D=\max(x,y,z)/G > P_N
```

for **any** real threshold $`P_N`$. Since $`G=b`$ is fixed, multiply the expansion by

```math
1-\mathbf1_{x,y\le bP_N}\mathbf1_{z\le bP_N}.
```

This at most doubles the expansion length. In particular one may impose $`D>NP`$ after accounting for all $`D\le NP`$ by a separate argument. Complements and boundedly many such cuts work as well.

## 4. Comparing with the product count

For each fixed group use the majorant $`Q_{xy} I_z`$ in (3) and multiply by $`F_*`$ and any exact cutoff. This bounds the desired scores after removal of the rare pairs. Extend to all pairs with the specified frequent gcd $`g`$ and all $`z`$ with $`\gcd(g,z)=b`$, since the additional terms are nonnegative. These triples are distinct automatically in the third position since $`b<g`$. Retain $`x\ne y`$ in the pair summation.

After conditioning on $`\theta`$, an expansion term as above has integral

```math
\int \left(\sum_{x,y} A(x,y)Q_{xy}(\theta)\right)
  \left(\sum_{z\in Z'}P_z(\theta)\right)d\theta,
```

with the fixed group restrictions included in the sums. By (2), (3) and Cauchy this changes by at most $`N^{-\epsilon/2+o(1)}`$ upon replacing every $`P_z`$ by $`2/N`$. The choices of pair position, classes, $`g`$ and $`b`$ number at most $`N^{\rho+o(1)}`$, using $`b\mid g`$. Summing the errors over the groups and their expansions costs $`N^{5\rho-\epsilon/2+o(1)}`$.

Recombine the expansion **before** using $`\int Q_{xy}\le4/N^2`$, so the coefficients of the individual ordered triples are nonnegative again. Thus each triple costs at most $`8F_*/N^3`$ within its group. On triples with every pair gcd frequent, $`F_*`$ implements exactly the earlier-position tests, so that precisely one group contributes for each selected triple. Triples with any rare pair gcd number at most $`N^{3-\rho+o(1)}`$, occur in at most three groups each, and have $`F_*\le N^{o(1)}`$. They add at most $`N^{-\rho+o(1)}`$. Together with the original deletion this proves (1), for example with $`c=\rho/2`$.

The same proof gives (1) with the additional cutoff $`D>P_N`$ on both sides, including the restriction by speed classes. One may take $`\epsilon\downarrow0`$ sufficiently slowly for an $`o(1)`$ error by diagonalization. The argument requires polynomial height both for the frequency count and for uniform control of the diagonal contribution to the conditional variance.
