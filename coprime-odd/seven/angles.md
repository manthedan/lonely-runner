# The angular bound at powers of seven

[Main results and proof index](../README.md)

We use the synthetic lift on the repeated seven direction. The argument needs the real lifts on regular triangles, including the bound on triangles of three rows with a hole. It uses no additional finite search.

## 1. Input and row counts

Keep the projections $`G\to G_0\to H`$, where $`G=\mathbf Z/n`$, $`G_0`$ contains the visible power $`7^a`$ with $`a\ge2`$, and $`H`$ is the quotient of $`G_0`$ by its subgroup of order seven. Write $`f(g)`$ for the density of $`A`$ in the fiber over $`g\in G_0`$. The support above a label $`x\in H`$ consists of the points there with $`f(g)>0`$. The rows at threshold $`t`$ consist of the points with $`f(g)>t`$. All prime tests for primitiveness factor through $`H`$.

For a label $`x\in H`$, write $`\gamma'_x`$ for the sum of reciprocals of the primes other than seven dividing $`\gcd(x,|H|)`$. A label is admissible when this sum is at most $`.145`$ for $`7\nmid x`$ and at most $`.087`$ otherwise. Inadmissibility costs less than $`.0032`$ in probability. On admissible labels the whole support lies in an interval of span at most two in the chosen vertical step. The probability that a uniform second label is not a partner of an admissible one is at most

```math
B=.218,
```

since the product of the primitive fractions is at least $`\min(.855,(6/7)\cdot.913)>.782`$.

Let $`C`$ be the added cyclic group, of sufficiently large prime order greater than all primes of the original tests. The synthetic row at $`(x,\theta)\in H\times C`$ uses threshold

```math
T(\theta)=1-(13/7)\|\theta\|
```

with $`C`$ viewed in $`\mathbf R/\mathbf Z`$. Test primitivity on $`H`$ only. Write $`S`$ for the active labels, with $`x`$ admissible and synthetic row of size at least two. The three active shapes up to translation are

```math
\mathcal D=\{0,1\},\qquad \mathcal H=\{0,2\},\qquad
\mathcal P=\{0,1,2\}.
```

The first has span one, the other two span two. Use the following probabilities in the synthetic distribution

```math
\delta=\Pr(S^c),\qquad y=\Pr(\mathcal P),\qquad h=\Pr(\mathcal H),
```

counting only active labels in the last two. With $`D`$ the mean deficit from two under the original uniform threshold, put $`d=14D/13`$. Then

```math
D<.0513,\qquad \delta<d+.0033,\qquad y>.2787+d. \tag{1}
```

Indeed the first two bounds are the inputs to the lift. The event of a row having at least three entries under the original uniform threshold has probability at least $`1/3+D-.00002`$. In the synthetic distribution the limiting threshold law is uniform on $`[1/14,1]`$, so the lower bound on $`y`$ follows from

```math
(1/3+D-.00002-1/14)\cdot14/13-.0033>.2787+d.
```

This charges even all inadmissible labels. The threshold discrepancy for the finite grid $`C`$ is at most $`2/|C|`$ on an interval, uniformly in the row. All strict estimates may be used for sufficiently large $`|C|`$. For a sequential argument we work after removal, taking $`|C|`$ to infinity. The displayed inequalities with slack hold eventually, or follow by taking subsequential limits of the indicated densities.

The key additional restriction is

```math
h\le .577-\tfrac32 y. \tag{2}
```

In $`H\times C`$ take $`X`$ to be the active labels of shapes $`\mathcal H,\mathcal P`$, and $`Y`$ those of shape $`\mathcal P`$. They are symmetric. No primitive difference of two elements of $`X`$ lies in $`Y`$. Otherwise the vertical sum of the three rows covers the entire seven-element group, since

```math
\{0,2\}+\{0,2\}+\{0,1,2\}=\mathbf F_7.
```

This would violate the synthetic triangle restriction, regardless of the carry. Apply the [folded difference bound (1)](../axis/small/geometry.md#1-difference-ranks) to get $`2(h+y)+y\le15/13`$. Its hypotheses on the two densities hold by (1). The added prime digit of $`C`$ is untested, so average it first by [the rank lemma without exceptions](../../coprime-sparse-seven/rank.md#1-stronger-rank-averaging-without-exceptions) at $`Q=13`$. The remaining folded inequalities are unchanged. This proves (2).

## 2. Endpoint comparison

Write $`\phi:G_0\to\mathbf R/7\mathbf Z`$ for the character from the synthetic lift, independent of the added coordinate. It takes value one on the chosen vertical step. For $`u\in S`$ its values on the synthetic row have lifts $`L_u+i`$ with $`i`$ in the indicated shape, and

```math
L_u+L_{-u}=7-w_u
```

where $`w_u`$ is the span. Put $`L_*=\min_{u\in S}L_u`$.

Fix an admissible label $`x`$ and a support point over it. Take a real lift $`s`$ of its $`\phi`$ value. Use one of two marker choices.

* At an initial endpoint of an active row attaining $`L_*`$, take $`s=L_*`$ and use its actual added coordinate $`\theta`$.
* At an arbitrary support point take $`\theta=(|C|-1)/(2|C|)`$.

Choose $`u`$ uniformly in $`H\times C`$, and put $`v=-(x,\theta)-u`$. A good sample has the original labels of $`x,u`$ partners. When both endpoints are active on a good sample,

```math
b=7-s-L_u-L_v
```

is an integer that cannot be a sum of the two occupied offsets. Indeed the three original labels sum to zero, and $`\phi`$ identifies their vertical subgroup with the integer residues modulo seven. For the first marker choice this exclusion is the synthetic triangle restriction. For the second, the two endpoint thresholds sum to at least

```math
2-(13/7)(1-\|\theta\|)>1
```

for $`|C|`$ sufficiently large. This follows from the bound of one on the sum of the three circular norms. Any actual lift in $`A`$ of the support marker would pair the other two fibers by a reflection and translation, so their two densities cannot sum to more than one. This gives the exclusion even if the marker is absent from the synthetic row.

Suppose for now that every such $`b`$ is at most two. On these two-active samples the score

```math
W=(w_u+w_v)/2-b
```

satisfies

```math
W\ge 2+\tfrac12(1_{\mathcal P}(u)+1_{\mathcal P}(v))
  -1_{\mathcal H}(u)1_{\mathcal H}(v). \tag{3}
```

All sums of two of the three shapes cover $`0,1,2`$ except $`\mathcal H+\mathcal H`$, which misses only one among those values. Thus ordinarily $`b\le-1`$, while $`b\le1`$ suffices in the exceptional case.

Let $`P_2,Q`$ be the probabilities of good samples with two and one active endpoints respectively. Use $`\mathbb E_2`$ for expectation with the indicator of the two-active good event included, without renormalizing. We have

```math
P_2\ge1-B-2\delta,\qquad Q\le2\delta,\qquad P_2-Q>0.
```

The good endpoints have the same negation-invariant marginal. Indeed the original partner condition excludes exactly the zero residue at each prime dividing both $`x`$ and $`|H|`$, and the added coordinate remains uniform. The quantity $`L_u-(7-w_u)/2`$ is odd on active labels. Its sum over all active endpoints in good samples consequently has zero expectation. On a two-active sample $`W`$ equals $`s`$ plus the sum of these quantities. On a one-active sample the sole such quantity is at least $`L_*-3`$. Hence

```math
P_2s-Q L_*\ge\mathbb E_2 W-3Q.
```

The expected number of $`\mathcal P`$ endpoints on two-active good samples, again without renormalizing, is at least $`2y-2B-Q`$. The probability of a double $`\mathcal H`$ there is at most $`h`$. Subtracting the target $`7/4`$ and using (3) gives

```math
\begin{aligned}
  P_2(s-7/4)-Q(L_*-7/4)
  &\ge P_2/4-5Q/4+y-B-Q/2-h\\
  &\ge 1/4-5B/4-4\delta+y-h\\
  &> 1/4-5\cdot.218/4-4(d+.0033)+2.5(.2787+d)-.577\\
  &>.001.
\end{aligned} \tag{4}
```

Here (1)–(2) give the penultimate line, and the last uses $`d<14\cdot.0513/13`$.

For the initial endpoint giving $`s=L_*`$, the regular triangle formula of [the center argument](../axis/center.md#3-an-actual-character) with error of magnitude at most $`1.5`$ gives

```math
b\le-7/2+3\cdot2/2+1.5=1.
```

Thus (4) proves $`L_*>7/4`$. In particular for every active label

```math
7/4<L_u<21/4-w_u.
```

Now take the second marker choice, negating the point if necessary to use $`s\in[0,7/2]`$. If $`s<1/2`$, take a good sample with $`u`$ of shape $`\mathcal P`$ and $`v`$ active. This is possible since $`y>B+\delta`$ by (1). Then $`w_u+w_v\ge3`$ and

```math
-1<w_u+w_v-7/2-s<b<7/2-s.
```

But $`\mathcal P`$ with any active shape covers all offsets $`0,1,2,3`$, impossible. Therefore $`s\ge1/2`$, and on every two-active good sample we have $`b<7/2-s\le3`$. The hypothesis for (4) holds once more. Since $`L_*>7/4`$, this proves

```math
\|\phi(g)/7\|>1/4
  \qquad
\text{for every support point }g\text{ over an admissible label}. \tag{5}
```

This is the input to the [common vacancy argument](../all-primes/vacancy.md).
