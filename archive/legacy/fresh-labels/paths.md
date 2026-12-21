# Choosing a band of repetitions

[Main results and proof index](README.md)

## 1. Two limits

Take sequences violating [Theorem 1](README.md#1-result) with $`\eta\downarrow0`$ and $`\epsilon`$ fixed. First work **within** each sequence. Take outer limits of exponents in these sequences, on subsequences. We use the same letters in the outer limit, specifying when we pass to it. The selection and comparison before and after this passage matter because the class exclusion for the original pairs need only hold with a power saving specific to each sequence.

Use [Rectangles, Theorem 1](../rectangles/README.md#1-main-result) to assume $`t`$ bounded away from zero. We may also impose

```math
1/4\le\beta\le .34,\quad k\le 3+.34-\beta,\qquad
t\le .13
```

by the hypotheses with $`\eta`$ small and [Path Sections (2)](../path-sections/README.md#2-the-high-degree-case). In the outer limit that result gives

```math
\beta=1/3,\quad k\le3,\quad 0<t\le1/8,\quad k\ge8/3+2t.
```

Put $`z=\beta-2t`$, positive throughout, and $`\alpha=R/Y`$.

Delete rows as in [Rectangles, Lemma 3](../rectangles/energy.md#1-a-majorant-by-images). Although stated for $`t\le1/8`$, the same proof works here for $`0<t\le .13`$. Indeed the positive-$`t`$ cover argument in [§1 there](../rectangles/covers.md#1-distinct-denominators-at-a-bin) uses only $`t>0`$ at its last comparison. In [the frequency argument](../rectangles/energy.md#2-large-coefficients-give-rational-approximations) we have $`4t+2z=2\beta<1`$, $`t+b\le\beta/2+o(1)`$ for the coefficient parameter $`b`$, and the hit exponent is at least $`1-2\beta-o(1)`$ using $`b\ge-t-o(1)`$.

Take the exponent slack of the deletion to zero sufficiently slowly. At any fixed positive slack the number removed is smaller than $`K`$ by a power, by the aggregate cost bound in [Energy §3](../rectangles/energy.md#3-deletion) and the cover bound. Thus the deleted rows lose a negligible fraction of the selected pairs $`\Omega`$ since the per-row count is $`\lesssim\ell^2`$. Remove pairs using a bin with too few remaining edges in either position, retaining $`\gtrsim K\ell^2`$ pairs and requiring $`\gtrsim P^{1+t}`$ remaining edges per bin used.

This follows by taking a sufficiently small subpower fraction as threshold since $`R P^{1+t}\ell\asymp_*K\ell^2`$. Thus sums of bumps on the bins used satisfy (3) of that lemma. Use a common subpower enlargement $`B`$ of them as in [Rectangles, Systems §2](../rectangles/systems.md#2-bounds-on-the-fibers).

## 2. Systems and degrees

Use [the paired systems](../active-lifts/systems.md#1-the-vertices), with the notation of [Rectangles, Systems §1](../rectangles/systems.md#1-fixed-exponents-before-the-final-limit). The first labels are $`r,p`$, and both pairs with second label $`q`$ are in $`\Omega`$. The lifted row $`u`$ represents two original rows, the first $`x=p u+O(P^{o(1)}/X)`$ modulo one. At the right vertex $`v`$ we have $`q u=v+O(P^{o(1)}/X)`$ modulo one and $`p v,r v\in B`$.

At every retained right vertex impose

```math
D(v),\quad N_p(pr v),\quad N_r(pr v)\lesssim P^z, \tag{2}
```

with $`D(v)`$ the number of primes in the label range carrying $`v`$ into $`B`$ and $`N_p(w)`$ the number of $`p`$-preimages of $`w`$ in $`B`$. Use these bounds throughout prescribed subpower enlargements of neighborhoods of radius $`1/X`$.

Indeed the [deletion in Path Sections](../path-sections/right.md#3-keeping-the-ordinary-sizes) permits removing any $`\lesssim RP^2`$ right vertices while retaining $`\gtrsim RP^3`$ paired edges. It gives the first bound directly. For the other two follow [Rectangles, Systems §2](../rectangles/systems.md#2-bounds-on-the-fibers) at threshold $`P^{z+\delta}`$ with $`\delta>0`$ fixed.

The smoothed counts have means $`\lesssim P^z`$ and the sum of the variances is $`\lesssim P^2 R/Y`$. Thus the bound there for the number of exceptional vertices becomes $`\lesssim X P^{-2}P^3 R/Y=RP^2`$. Take $`\delta`$ tending to zero sufficiently slowly. As in the cited proof, all slack needed for (2) comes from fixing a row and its digit modulo $`p`$ to specify a lift at scale $`1/T`$, then multiplying by a label to specify a right vertex at scale $`1/X`$. We require $`p v',r v'\in B`$ at all those points $`v'`$ as well, taking $`B`$ sufficiently large before testing (2).

Regularize as in [Path Repetitions (A1)](../path-repetitions/alternative.md#1-parameters), obtaining $`\asymp_*P^w`$ systems with common left count exponent $`s_0`$ and left and right degree exponents $`j,\rho`$. Write

```math
J=j+\rho,\qquad G=2J-s_0,\qquad g=3+\beta-k.
```

Use also [Path Sections (8)](../path-sections/right.md#3-keeping-the-ordinary-sizes). We have

```math
\begin{gathered}
w+s_0+j=k+3-2t,\quad w\le2,\quad s_0\le k,\quad
j\ge1-2t,\quad \rho\ge1-z,\quad G\le g.
\end{gathered}
```

For the equality in the total exponent, simply restrict the paired edges to that count up to subpowers before regularization. Only the lower bound is needed to make the choice.

Consequently in the **outer limit**

```math
w=2,\quad s_0=k,\quad j=1-2t,\quad \rho=1-z,\quad
J=5/3,\quad G=g. \tag{3}
```

In fact $`G\ge4-2\beta-k`$ and equality is forced in the limit.

## 3. A common repetition exponent

Take paths with four distinct labels. There are $`\asymp_*P^n`$, with

```math
n=w+s_0+2J.
```

Count from the middle row using both degrees, subpower left multiplicity at a fixed label and right multiplicity $`\lesssim P^t`$ at a fixed label. Perform the cuts in [Path Sections, Count §2](../path-sections/count.md#2-one-scale-of-records) before selecting any band of repetitions. In particular keep the path exponent, with $`\asymp_*P^a`$ records per indexed pair of endpoints, $`G\le a\le g`$, and at most one thousandth in any real linear plane. We impose the upper bound $`\lesssim P^m`$ there for original paths at the projected endpoints, where

```math
m=a+2\beta+\min(t,(3\beta-1)/4).
```

This follows since $`n\ge k+6-2\beta`$ by the total edge count and the bounds on degrees. The overlap estimate preceding the cuts applies to the original graph and hence also here.

Use the [equivalence classes of paths](../path-repetitions/README.md#2-the-graph), prescribing $`p`$, the projected path and the three digits of the first rows. Call each choice of $`r`$ in such a class a tag. Keep one path per tag, costing only subpowers as in the cited proof. Take a dyadic band of class sizes $`\asymp_* P^d`$ preserving the path exponent.

We have $`d\le z`$ by (2) at a right vertex of any one path in the class, since the lifts agree to within $`\lesssim1/T`$ and the edge labels agree exactly. We also have

```math
3-k\le d\le z \tag{4}
```

in the **outer limit**. Indeed repeat [Path Sections, Count §3](../path-sections/count.md#3-the-upper-bound-by-sublattices), with the distinguished sets from **before** the restriction to one band of class sizes. At fixed original endpoints there are $`\lesssim P^{2m+\max(1,g)-3a}`$ distinct sublattices. At each one there are $`\lesssim P^g`$ records by triangulation and subpower many equivalence classes per record as there. The last factor for choices of $`r`$ is now $`\lesssim P^d`$. Hence

```math
n\le 2k+2m+\max(1,g)-3a+g+d.
```

In the limit $`a=g=10/3-k`$, $`m=g+2/3`$ and $`g<1`$ since $`k\ge8/3+2t`$. Substitution gives (4).
