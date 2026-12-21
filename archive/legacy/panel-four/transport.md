# Moving the pair while retaining its two points

[Main theorem](README.md) · [Observation cells](windows.md) · [Comparing representatives](middle.md) · [Levels](levels.md)

**Finite-list lemma.** Suppose a measurable rule on the countable matroid $`W_0`$ assigns to each ordered pair $`x,y`$ of distinct points a finite list of points $`z`$ independent with that pair. Require the rule to respect matroid isomorphisms. In the law with the [random order](levels.md#2-averaging-the-order), almost surely every pair whose smaller level is frequent has an empty list.

Here and in [the comparison](middle.md) we use the convention that a cell with radius parameter $`R`$ and data $`b,d`$ tests

```math
|N v(t-z)|\le R,\qquad z=n/(dv)-b,\qquad n\in\mathbb Z.
```

This is a radius $`dR`$ in the notation of [Observation cells](windows.md). We can enlarge finitely many cells with the same $`b,d`$ to a common $`R`$. A point in a smaller cell then has the same elected label in the enlargement. We work throughout after taking limits in $`N`$ for fixed numerical parameters. All the changes of variables, congruences, elections and comparisons can equivalently be made before the limit. We give details below about their passage to countable records.

## 1. Two primes and a pair weight

Suppose the lemma fails. There are two fixed cells and a fixed $`r`$ such that the limiting expected number of pairs in these cells with nonempty list and smaller level among the first $`r`$ is positive. Indeed use the two cells of first occurrence of the points and then enlarge their radii if necessary. We can assume their radius parameter is the same $`R`$. Write $`\mathcal E`$ for the test that the list is nonempty. We will count ordered pairs of distinct points elected in the specified cells, with speeds $`v_1,v_2`$, numerators $`n_1,n_2`$ and cell data $`b_i,d_i`$. Write $`G_p`$ for the test

```math
\min(\nu_p(v_1),\nu_p(v_2))\in
\{e_{p,1},\ldots,e_{p,r}\}.
```

In particular along the prime averages of [Levels](levels.md), for some $`\delta>0`$ we have

```math
\mathbb E\sum_{\mathrm{pairs}}1_{\mathcal E}
\sum_p \pi_p 1_{G_p}\ge\delta,\qquad
\pi_p=1/(pH). \tag{T1}
```

All pair counts are integrable. The assertion follows first with a fixed truncation on the slots being read as explained there.

Choose $`p`$ with weights $`\pi_p`$. Choose $`k`$ independently in its dyadic block with probabilities proportional to $`1/k`$. The two-prime law is symmetric. Drop $`p=k`$, with vanishing loss in total weight since each block contributes at most the largest $`1/p`$ in that block divided by $`H`$. At all sufficiently late averages the two primes avoid every fixed prime under consideration. We require both $`G_p`$ and $`G_k`$. The unweighted expected pair count with $`\mathcal E`$ and these conditions stays bounded below by a positive constant. Indeed before dropping the diagonal the conditional probability is the squared block proportion. Use Jensen over blocks and then Cauchy–Schwarz with the integrable pair count in (T1).

For eligible pairs put $`e=\min_i\nu_p(v_i)`$ and $`f=\min_i\nu_k(v_i)`$. Use $`B_p,B_k`$ to denote the offsets [there](windows.md#1-the-observation-cells) at the two prescribed level indices, so $`p^eB_p`$ and $`k^fB_k`$ are integers. Require them to be units at $`p,k`$ respectively. Take independent uniform

```math
j\bmod p^2,\qquad l\bmod k^2
```

with representatives starting at zero. Require also

```math
n_i+j d_i v_i B_p\equiv0\pmod p
  \quad(i=1,2). \tag{T2}
```

The offset terms here are integers for all large $`N`$. Give the surviving experiment weight $`p^2`$.

On averaging $`j`$, and with the unit conditions, the weight is

```math
p\,1_{\{\Delta_p=0\}},\qquad
\Delta_p=(d_1 v_1/p^e)n_2-(d_2 v_2/p^e)n_1\bmod p. \tag{T3}
```

There is one solution modulo $`p`$ if and only if this vanishes. The same formula defines $`\Delta_p`$ even if $`G_p`$ fails, taking $`e`$ to be the actual minimum.

**Averaging fact.** In sums over the elected pairs we can replace (T3) by one after the prime average, at cost $`o(1)`$ in expected absolute error. This allows arbitrary coefficients bounded by one depending on $`p,k`$ and the two labels, fixed before the time and offset draws. The averaged difference at each pair can subsequently be tested against any bounded function of the pair and the whole record, independent of the two prime choices. The unit conditions may be ignored at this stage.

To prove this, first use a fixed finite set of primes. The distinct-center raw pair measure with its two numerators reduced modulo their product equals the uniform two-residue law with mass $`4d_1d_2R^2/N^2`$ per pair of labels, up to error $`o(1)`$ in total variation summed over labels. Here we use the large-pair reduction. Clear denominators as in [Observation cells §2](windows.md#2-distinct-centers-and-repeated-observations). For a fixed residue modulus $`m`$ and fixed residues of the two numerators, their grids of centers now have steps $`m/(d_1v_1),m/(d_2v_2)`$ in the rescaled time variable with integral $`d_i`$. The difference grid has step $`m/\operatorname{lcm}(d_1v_1,d_2v_2)`$ and the multiplicity in time of period $`m`$ is $`\gcd(d_1v_1,d_2v_2)`$. The overlap kernel has total variation at most twice the shorter interval length. Thus the error from replacing its grid sum by its integral, including omission of zero, is $`O(1/(N H(v_1,v_2)))`$ after normalization, uniformly in the offsets, where $`H(v,w)=\max(v,w)/\gcd(v,w)`$. The implicit constant can depend on the fixed data. For $`H(v_1,v_2)>JN`$ sum this error and then let $`J`$ increase. The remaining pairs cost $`o(1)`$ at fixed $`J`$ by the averaged distinct-center bound of §2. This gives the assertion, with $`d_i,R`$ in the original units for the stated mass.

Under the uniform model the tests $`\Delta_p=0`$ for different $`p`$ are independent with probabilities $`1/p`$. Average the label coefficients over $`k`$ first. The mean square of the weighted sum of the centered expressions in (T3) is at most $`\sum_p \pi_p^2 p=1/H`$. Use the raw calculation to bound this square on elected pairs in the limit, then Cauchy–Schwarz. Finally for each fixed choice of labels the two tested offsets do not appear in either cell. Their unit failures therefore cost at most $`1/p+1/k`$ against the nonnegative pair weight without these conditions, also when dropping other restrictions for the upper bound. This proves the fact.

Consequently the weighted experiment with $`\mathcal E`$ still has positive mass bounded away from zero. In addition its projection to the two starting occurrences and their whole record is dominated in the averaged limit by the original ordered pair measure. By this domination we mean that the mass on any fixed measurable event is at most its original pair mass plus $`o(1)`$.

## 2. Moving the record

Use $`Q=k/p`$ and set

```math
t'=Q(t+jB_p)+l B_k. \tag{T4}
```

Multiply all offsets at primes other than $`p,k`$ by $`Q`$ as in [Observation cells §1](windows.md#1-the-observation-cells), leaving the offsets at $`p,k`$ unchanged. This is a law-preserving change of the underlying experiment for each fixed choice of primes, level indices, $`j,l`$, before any selection. Conditional on the offsets, the time still has uniform residues on every required fixed period since $`Q N!`$ is a multiple of that period for all sufficiently large $`N`$. The inverse uses $`p/k,-l,-j`$ in place of $`k/p,j,l`$. Use these literal signed representatives, uniform on $`[-k^2+1,0]`$ and $`[-p^2+1,0]`$ in reverse. Reducing the parameters again can change a shift at a large exponent. All the counts of residues below hold equally for the signed ranges.

On the countable matroids this is an isomorphism, sending a center $`z`$ to

```math
z'=Q(z+j B_p)+lB_k.
```

Indeed for any input cell take as output offset the rational expression $`Q b-Qj B_p-lB_k`$ in the new offsets, replacing each old offset at other primes by its new one divided by $`Q`$. Take $`d'=d/Q`$ and radius parameter $`QR`$. These cells have identical labels and elections, and corresponding centers. Representative corrections divisible by all required fixed moduli only change the integer numerators by multiples of their speeds. The inverse cell change recovers all cells. Thus centers, identifications and ranks correspond under (T4). We can take joint limits for these experiments since all choices at each test are fixed and countably many are used. The equality of laws for fixed parameters is already an equality on all finite tests in the limit. The isomorphism follows simultaneously on a countable set of cell identities. This also permits using the prescribed invariant finite lists in the limiting experiments.

For the two chosen cells we also have occurrences of the very same labels in their **original** cell data $`b_i,d_i`$, now using the output offsets, with radii enlarged to $`2R`$. The new numerators are

```math
\frac{k}{p}(n_i+j d_i v_i B_p)+l d_i v_i B_k, \tag{T5}
```

up to the representative corrections. Here (T2) and the definition of $`f`$ ensure integrality. We next verify that a negligible mass suffices to keep both of these labels elected in those cells.

## 3. Erosion of the elections

Write $`r_v(n)`$ for the ordinary election and

```math
\Delta_{v,k}=\mathbb E_{n\bmod v}(r_v(n)-r_v(kn)),\qquad
\delta_k=\lim_N N^{-1}\sum_v\Delta_{v,k}.
```

Use further subsequences as necessary. The inequality

```math
\sum_k \pi_k\delta_k\le H^{-1/2} \tag{T6}
```

is [prime averaging](../divisibility-panels/transport.md#1-source-mass). Its proof works for any deterministic indicator depending on $`v,\gcd(n,v)`$ and nonincreasing in the gcd.

Fix for now the two indices at most $`r`$ specifying the offsets. We may sum upper bounds over these $`r^2`$ choices. At fixed $`j`$ consider the two extra cells with offsets $`b_i+j B_p`$, parameters $`d_i/p`$ and radii $`R`$. Condition (T2) places the two points there with numerators

```math
m_i=(n_i+j d_i v_i B_p)/p.
```

If some $`p\mid m_i`$ we may use $`d_i/p^2`$ instead for that point. The expected number of distinct-center pairs in the two extra cells is bounded by the product of the two mean bounds $`2d_iR/p`$, with another factor $`1/p`$ for the narrower cell. Indeed replace each raw representative by the election at that center in its new cell. Distinct pairs of centers from the two original cells map injectively to pairs of centers, and the rank law gives the product bound. Hence after weighting by $`p^2`$ the discarded mass for either divisibility is $`O_r(1/p)`$. Likewise we may assume $`j\not\equiv0\bmod p`$, using the same pair bound and its fraction $`1/p`$ among the values of $`j`$.

Now each $`m_i`$ is a unit at $`p`$, and its gcd with $`v_i`$ is unchanged from $`n_i`$ off $`p`$. Thus it is elected in the extra cell. If $`r_{v_i}(k m_i)=0`$, charge the pair using the mask

```math
r_{v_i}(m_i)-r_{v_i}(k m_i)
```

on that entry. It is bounded by the election and depends only on the numerator gcd. Such submasks are allowed for an outside count in [the rank identity](windows.md#3-ranks), by the same projection estimate. To see the resulting upper bound explicitly, start with the independent tuple consisting only of the other entry and append the submasked entry by (7) of the rank proof. We may record the corresponding tag, since dropping all panel primes from either gcd for inside testing costs $`o(1)`$ by the same raw counting, the fixed prime $`k`$ being outside them. Thus the weight charged here is $`O_r(\delta_k)`$ after the normalization. Finally adding $`l d_i v_i B_k`$ to $`k m_i`$ can increase the gcd only at $`k`$. For each fixed $`m_i,v_i`$ this requires cancellation of a unit digit at one residue of $`l`$ modulo $`k`$, or is impossible. The choice of $`l`$ is free, so the additional loss is $`O_r(1/k)`$. We may exclude $`l=0\bmod k`$ at the same cost. This proves the claimed negligible loss by (T6).

## 4. The reverse bound and conclusion

With both elections preserved, reverse the weighted experiment, reading the two occurrences in the cells of radius $`2R`$. The quantities $`e,f`$ are still determined by the same labels. By (T5), subtracting the last shift gives numerators divisible by $`k`$. The inverse experiment with $`k^2`$ in place of $`p^2`$ and parameters $`-l,-j`$ therefore includes these images. The two weights differ by at most four. For fixed parameters there is at most one preimage of the marked pair in the coupled records. Equivalently one can first reverse the underlying change of variables, then recover the starting pair from its two output labels. The [averaging fact](#1-two-primes-and-a-pair-weight) gives domination on the output by four times the ordinary pair measure for these larger cells, in the same sense as in §1.

Take a fixed finite collection of cells, all enlarged to a common radius parameter $`S\ge2R`$. At both ends require every point of the assigned finite list to have an occurrence in this collection. These restrictions cost arbitrarily little for a sufficiently large collection, by the two dominations, integrability of the pair counts, countability of the full family of cells and almost sure finiteness of the assigned list. Choose the collection first, so the growing prime blocks avoid all its fixed primes. Since the list is nonempty and is carried to the list for the image pair, we are left with positive mass on which **some third point independent of the two anchors is visible in the fixed collection at both ends**. This contradicts [the comparison of representatives](middle.md), proving the finite-list lemma.
