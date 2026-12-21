# A surface criterion for quadratic modular lifting

[Main results and proof index](README.md)

Use the hypotheses and notation of [Products on a row surface](surface-blocks.md), and the reductions in [Curve families](low-fibres.md). We show that the stated nonsplit surface case with $`D\ge8`$ is impossible. In particular the modular lifting conclusion follows if the contradiction sequence supplies such a model. [Low degrees](small-surface.md) treats the remaining surfaces.

## 1. Row selections and local divisibility

Set $`w=1-\rho>0`$. After fixing the common row families for the sequence of block choices, dyadically keep a full-exponent collection of original rows with a common multiplicity exponent per row point, then use one representative per such point. That multiplicity exponent is still $`\rho`$, since the initial bounds are $`N^{w+o(1)}`$ distinct points and at most $`N^{\rho+o(1)}`$ rows per point. There are $`N^{w+o(1)}`$ distinct points. Each represents $`N^{\rho+o(1)}`$ original labels retaining their original degrees for [the curve restrictions](low-fibres.md#1-which-curves-can-carry-groups). We have a power saving in every proper subvariety of bounded degree by nonconcentration of the original row list.

For each fixed large $`m`$ write

```math
h=2Dm^2,\qquad L=2mH+B
```

numerically. Use the independent integral columns from [Section 4](surface-blocks.md#4-quantitative-use-of-the-short-sections). Their rank is $`h-o(h)`$ and after the common row multiplier they belong to one section space of numerical class $`L`$. Errors in the fixed degrees tend to zero as $`m`$ grows, taking asymptotics in $`N`$ first for each fixed $`m`$. We find a nonsingular determinant on these columns with a divisor whose base-$`N`$ logarithm, divided by $`mh`$, exceeds the average cost from (4) of that section.

First suppose there is no rational fibration of fiber degree two against $`H`$ with $`P,Q`$ each of fiber degree one. Our selection step uses a group of $`N^{u+o(1)}`$ points still nonconcentrated on proper bounded-degree subvarieties of the surface. Choose a prime $`p\asymp N^\gamma`$, for a small fixed $`\gamma>0`$, and split by the point modulo $`p`$ in a fixed smooth affine chart. Use only points with integral coordinates and an invertible Jacobian minor modulo $`p`$ for the solved coordinates. Take regular function presentations of the columns with integral coefficients and unit denominators there. Require integrality of the common row multipliers as well. We impose these requirements for each fixed $`m`$ on the same selected list.

All such selections are possible after keeping a positive fraction. The presentations use coefficients in $`E`$, so their representatives have polynomial height for every fixed list of requirements. A nonzero Jacobian minor on a dense open and the finitely many nonzero denominator conditions exclude at most power-saving exceptional lists over characteristic zero. Every remaining point forbids only boundedly many primes in the interval by its height, so averaging works. For countably many fixed requirements take a sufficiently slow diagonal. One can also avoid all previous primes. There are $`O(p^2)`$ residue classes by prescribing the free coordinates and using the invertible Jacobian and Bézout in each solved fiber. Inside any class, Taylor expansion of the solved coordinates in the other two increments has integral coefficients by the unit minor. The expansion converges since each increment is divisible by $`p`$ and gives the unique solution in the residue class. Thus a minor on $`r=h-o(h)`$ rows in that class has prime valuation at least

```math
\sum_{a\ge0}\left(r-\binom{a+2}2\right)_+
  =\left(\frac{4\sqrt D}3-o(1)\right)mh.
```

The formula counts the least total degree of $`r`$ distinct monomials.

If a rational fibration of this kind exists, use [its base curve over $`E`$](low-fibres.md#2-a-rational-fibration) instead. Apply the same procedure to a smooth chart on that base, now with $`O(p)`$ classes. On the generic fiber the restrictions of the sections belong to a space of dimension at most

```math
l=L\cdot F+1=4m+O(1).
```

Thus in a rational trivialization they are linear combinations of at most $`l`$ fixed functions on the row surface with coefficients rational functions on the base. These representations may be taken over $`E`$. In particular the actual columns, after removing the common row multiplier, are rational functions on the chosen surface up to a common twist. Linear independence over the function field of the base is unchanged on geometric extension, by geometric integrality of the generic fiber. Choose a basis from the functions and clear denominators on the opens. Include integrality of these basis functions and all local presentations among the requirements on the prime. Now each base Taylor degree can occur at most $`l`$ times in a nonzero determinant term, so the gain in valuation is at least

```math
\sum_{a\ge0}(r-al)_+-O(r)
  =(D/4-o(1))mh.
```

In summary write $`c=2,\ k=2\sqrt D/3`$ without this rational fibration, and $`c=1,\ k=D/4`$ with it. There are $`O(p^c)`$ classes and the valuation gained inside one is at least $`(ck-o(1))mh`$.

## 2. The hierarchy

At each step if $`u>2\gamma`$ choose the prime just described. Dyadically keep classes with a common size exponent $`u'\ge u-c\gamma`$ and joint exponent $`u`$. Minimize the dimension in which we can keep joint exponent $`u`$ using one irreducible subvariety of uniformly bounded degree per class. Allow all fixed bounds and pass to subsequences as necessary. Point groups cannot suffice since $`u'>0`$.

If the minimum is two, take one class of exponent $`u'`$ still nonconcentrated on every bounded-degree proper subvariety. Indeed for each degree bound all but a power-saving proportion of classes must have a uniform power saving on such subvarieties, or minimizing dimension would give curves by diagonal selection. Use a further slow diagonal and continue in that class. At this step the gain in log divisor divided by $`mh`$ is at least $`k(u-u')-o(1)`$. If $`u\le2\gamma`$ or we have already continued this way $`\lceil w/\gamma\rceil+1`$ times, finish with any independent rows of our group. The divisor then gives gain at least $`kw-O_D(\gamma)-o(1)`$ using all previous primes, since all our final rows belong to one selected residue at each of those levels. The degrees for nonconcentration were unrestricted fixed degrees, so all columns chosen for each fixed $`m`$ retain their rank.

If the minimum is one, select curves of bounded degree, one per class in a collection of joint exponent $`u`$. Each may be taken to contain $`N^{u'+o(1)}`$ points by dyadic pigeonholing, with the same $`u'`$ as in the class sizes. We have $`u'<u`$ by parent nonconcentration. Write $`s=H\cdot C`$ for the common positive intersection on a selected family of curves. We may take it constant, and take one moving family, by the bounded-degree observations in [Curve families](low-fibres.md#1-which-curves-can-carry-groups). In particular $`s\ge2`$. For $`s=2`$ we have the appropriate smooth fiber family there.

Here the selection and calculations concerning any fixed number of the curves can be performed over the geometric ultrafield. Concretely, after a fixed finite set of earlier choices, pick another sequence of curves avoiding those choices, with the same degree and in the chosen family, using the full exponent of their union in the parent. The Hilbert parameter spaces and the conditions on restrictions and ranks for fixed degrees are finite type. The curves are defined over $`E`$ because they contain a Zariski dense set of $`E`$-points, and equations of fixed degree vanishing on them can also be recovered by minors on those points. Thus this step does not need coefficient-height estimates for Hilbert parameters unrelated to the labels.

## 3. Ranks and divisibility from curves

Keep the gains from all earlier levels. We do not count the prime at the level where the dimension drops. In each new curve group use, if $`u'>\gamma`$, an auxiliary prime of size $`N^{u'-\gamma+o(1)}`$ avoiding those earlier primes. The one-dimensional version of Section 1 gives a positive-exponent class there. Namely the equations of the curve and the chart presentations have polynomial heights, the singular points and exceptional denominators exclude only boundedly many points, and the remaining points forbid boundedly many primes each. We may avoid curves contained in exceptional loci, since the parent union has full exponent. Projection to one free coordinate gives $`O(p)`$ good classes. Any independent $`l`$ rows taken in one such class give divisibility by $`p^{l(l-1)/2}`$ in all their minors. When $`u'\le\gamma`$ simply use the whole group without this extra gain.

Our common column space has rank $`r=h-o(h)`$. Successively choose distinct curves, at each step taking as many independent new evaluations from that curve as possible modulo earlier rows. This uses only the selected positive-exponent class, since any nonzero restriction to the curve of a section of $`L`$ has boundedly many zeros for each fixed $`m`$. Let $`r_j`$ be the rank increment at step $`j`$. The divisor gains add even if some primes repeat, by expansion along the disjoint row blocks. The new gain divided by $`mh`$ is at least

```math
\frac{(u'-\gamma)_+}{2mh}
\sum_j r_j(r_j-1).
```

After $`j`$ curves all remaining independent residual sections vanish along each of those curves. Applying [the section bound](surface-blocks.md#4-quantitative-use-of-the-short-sections) after subtracting their divisors gives

```math
\sum_{l\le j}r_l
  \ge h-\frac{(2mD-js)_+^2}{2D}-o(m^2). \tag{1}
```

Use only $`O(m)`$ curves. The estimates are uniform over such choices as the remaining effective classes have degree $`O(m)`$ against a fixed ample class. A positive part is valid even at the cutoff by allowing the fixed reference contribution in the error. Complete with any remaining independent rows of the parent group.

The right side of (1), without error, supplies a decreasing sequence of rank increments $`b_j`$. Prefix domination gives

```math
\sum_j r_j^2\ge \sum_j b_j^2-o(m^3)
```

by using $`r_j^2\ge 2r_jb_j-b_j^2`$ followed by summation by parts, since $`b_1=O(m)`$. Integrating the square of the derivative $`s(2mD-js)_+/D`$ gives

```math
\sum_j r_j^2\ge \tfrac83 D s m^3-o(m^3).
```

The resulting gain per unit of the curve exponent is at least $`2s/3-o(1)`$, which suffices for $`s\ge3`$.

## 4. Fiber improvement at $`s=2`$

Here all chosen curves are numerically fibers $`F`$ with $`F^2=0`$. Take $`\tau=3/2`$ in the rational case and $`\tau=D/4`$ in the positive-genus case. By [Curve families](low-fibres.md) all $`H-tF`$ with $`0\le t\le \tau`$ are nef, of square $`D-4t`$. In applying the residual section bound replace $`H`$ by $`A=H-tF`$, choosing $`t=\min(j/(2m),\tau)`$. The resulting upper bound for the residual rank, up to $`o(m^2)`$, is

```math
\begin{cases}
  2m^2(D-4t), & j\le 2m\tau,\\
  (2m(D-2\tau)-2j)_+^2/(2(D-4\tau)), & j>2m\tau.
\end{cases} \tag{2}
```

Use the second expression only if $`4\tau<D`$. At $`4\tau=D`$ stop just short of the endpoint, then pass to the limit. To justify uniformity in $`t`$, first work up to any fixed positive distance from a zero square. Use a finite rational mesh approximating the indicated $`t`$ and apply the ample approximation argument in (3) of the section bound to those finitely many classes. All intersection quotients vary uniformly continuously on this compact range after division by $`m^2`$. Let the mesh error tend to zero and then remove the endpoint truncation.

Thus the reference increments are $`4m`$ for a fraction $`4\tau/D`$ of the rank. On the remaining fraction they decline linearly from $`4m`$ to zero. The same sum-of-squares comparison gives a gain per unit of the curve exponent at least

```math
c_*=\frac43+\frac{8\tau}{3D}
```

up to $`o(1)`$. This is two on positive-genus fibers.

## 5. Comparison

Combining earlier gains and curve gains, the total gain divided by $`mh`$ is at least

```math
k(w-u')+c_* u'-O(\gamma)-o(1)
```

using $`u'\ge u-c\gamma`$ at the split. Here take $`c_*=2`$ if $`s\ge3`$ or for positive-genus fibers. The losses may use constants depending on $`D`$. The bound $`k`$ suffices on its own when no split occurs.

Without a rational fibration as specified in Section 1 this gives at least

```math
w\min(2,2\sqrt D/3)-O_D(\gamma)-o(1).
```

With such a fibration the full-dimensional gain per unit is $`D/4\ge2`$. The only possible loss is a drop onto rational fibers, for which $`u'\le w/2`$ by (1) of [Curve families](low-fibres.md#1-which-curves-can-carry-groups). Thus even then the total is at least

```math
w\min\left(2,\frac12\frac D4
  +\frac12\left(\frac43+\frac4D\right)\right)
  -O_D(\gamma)-o(1).
```

The second expression inside the minimum is increasing for $`D\ge8`$. It equals $`23/12`$ at $`D=8`$ and exceeds two at $`D=9`$.

Both estimates strictly exceed [the average exponent cost](surface-blocks.md#4-quantitative-use-of-the-short-sections), taking $`\gamma`$ sufficiently small and then $`m`$ sufficiently large. The determinant is an ordinary nonzero integer, its absolute size bounded above by the product of the assigned column bounds times the factorial of its fixed order. The divisor just obtained contradicts this upper bound.
