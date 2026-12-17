# Short relations on three speeds in an almost cover

**AI-assisted preprint for independent review, 17 December 2026.** If bad intervals almost cover the circle, many speed triples satisfy exact linear equations. All coefficients are $`O(N)`$. For a positive fraction of the speeds, fixing that speed still leaves a matching of linear size among the other two positions.

The proof uses two displacements of the observation time. It bounds a third factorial moment even after capping the charge per active pair. A further inequality restores the contribution of intervals that have been merged at identical centers. This step lets us compare with the unmodified Fourier windows. The covering radius throughout is the conjectured one.

[Moment estimates](moments.md) · [Discrete and continuous phases](phases.md) · [Finite checks](check.py)

## 1. Result

For at most $`N`$ distinct positive integer speeds $`V`$ set

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}(\|vt\|>1/N\text{ for every }v\in V)
```

with uniform time. A relation on $`x,y,z`$ means

```math
a x+b y+c z=0,\qquad a,b,c\in\mathbb Z\setminus\{0\},\quad
\gcd(a,b,c)=1,\quad h=\max(|a|,|b|,|c|).
```

**Theorem 1.** There are absolute constants $`\delta>0`$, $`K`$ and $`N_0`$ such that if $`N\ge N_0`$ and $`p_N(V)<\delta`$, one can find disjoint $`X_0,Y_0,Z_0\subseteq V`$ and a collection of triples in $`X_0\times Y_0\times Z_0`$, with one relation of height $`h\le K N`$ per triple and positive weights $`w=w(x,y,z)`$, satisfying

```math
\sum w\ge\delta N^2,\qquad w\le1/h,\qquad
\sum_z w(x,y,z)\le1,\qquad \sum_y w(x,y,z)\le1. \tag{1}
```

A missing triple has weight zero. The last two bounds hold for each fixed pair of the indicated labels. The role of $`x`$ is distinguished. We do not assert the remaining bound $`\sum_x w\le1`$.

In particular for at least $`\delta N/2`$ choices of $`x`$, there are at least $`\delta N/4`$ disjoint pairs $`(y,z)`$ giving relations with this $`x`$. Indeed each $`x`$ supports weight at most $`N`$. For each $`x`$ supporting at least $`\delta N/2`$, repeatedly take an edge and delete all incident edges, losing at most two units at a time. The result holds after any deletion of $`\delta N/4`$ speeds if we start with $`p_N(V)<\delta/2`$, by applying the theorem anew and the union bound.

There is no size restriction on the speeds. The constants are ineffective. The result does not show that the equations have bounded coefficients independently of $`N`$, or settle the Lonely Runner Conjecture.

## 2. The contribution of a triple

For each $`v`$ take the raw intervals $`|vt-m|\le 1/N`$ with $`m\in\mathbb Z`$. They have centers $`m/v`$ taken modulo one. Write $`J(x,y,z)`$ for the probability that all three labels hit at **three different centers**. Assume $`N`$ large enough that the numerator for each individual hit is unique at a fixed real lift of $`t`$. For $`\mathbf v=(x,y,z)`$ let $`\lambda(\mathbf v)`$ be the minimum sup norm of a nonzero integral vector orthogonal to $`\mathbf v`$. Here zero coordinates are allowed.

**Short relations.** If $`\lambda\le N/4`$ and $`J>0`$, a shortest vector has no zero coordinate, is unique up to sign, and

```math
J(x,y,z)\le\frac{8}{N^2\lambda}. \tag{2}
```

Indeed, let $`\mathbf m`$ be the three numerators. For any such shortest vector $`\mathbf a`$ we have

```math
|\mathbf a\cdot\mathbf m|=|\mathbf a\cdot(\mathbf m-t\mathbf v)|\le 3/4,
```

so the integer on the left is zero. Since the three centers are distinct, all entries of $`\mathbf v\times\mathbf m`$ are nonzero. This proves the assertions on the direction, using primitivity of a shortest vector.

Put $`B=\max(x,y,z)`$ and $`g=\gcd(x,y,z)`$. The cross product $`(\mathbf v/g)\times\mathbf m=k\mathbf a`$ with $`k`$ a nonzero integer has sup norm at most $`2B/(Ng)`$. Thus there are at most $`4B/(Ng\lambda)`$ choices for $`k`$. For each, solutions for $`\mathbf m`$ differ by integer multiples of $`\mathbf v/g`$, giving at most $`g`$ possibilities modulo $`\mathbf v`$. Each class costs at most $`2/(NB)`$ in probability, using the interval at the largest speed and identifying lifts differing by an integer. Multiplying proves (2).

**Other relations.** There is an absolute $`L\ge1`$ such that for $`\lambda>N/4`$,

```math
J(x,y,z)\le
\begin{cases}
  (8+1/320)/N^3&\lambda>L N,\\
  C/N^3& N/4<\lambda\le L N
\end{cases} \tag{3}
```

for an absolute $`C`$.

Here are details with a positive trigonometric majorant. Fix $`\eta=10^{-5}`$. Convolve the indicator of $`\|s\|\le(1+\eta)/N`$ on the circle with

```math
K_D(s)=\frac1D\left|\sum_{j=0}^{D-1}e^{2\pi i js}\right|^2,\qquad
D=\lfloor L N\rfloor.
```

The kernel has integral one, with $`K_D(s)\le1/(4D\|s\|^2)`$ away from zero. Its mass outside $`\|s\|\le\eta/N`$ is at most $`N/(2D\eta)\le\eta`$ for $`L=2\eta^{-2}`$. Divide the convolution by $`1-\eta`$. The result dominates the raw indicator at radius $`1/N`$, has degree below $`LN`$, and its mean $`b=2(1+\eta)/(N(1-\eta))`$ bounds all Fourier coefficients in absolute value.

Multiply the three majorants evaluated at $`xt,yt,zt`$ and integrate. Only frequency vectors orthogonal to $`\mathbf v`$ contribute. If $`\lambda>LN`$ this leaves $`b^3\le(8+1/320)/N^3`$. Otherwise the contributing vectors are more than $`N/4`$ apart in sup norm, giving at most $`(8L+1)^3`$ by volume comparison. This proves (3). No center selection masks are used in this argument.

## 3. Restoring the discarded hits

Suppose $`N\to\infty`$, $`p_N(U)\to0`$ and $`|U|\le N`$, with

```math
\#\{(v,w)\in U^2:\max(v,w)/\gcd(v,w)\le R N\}=o_R(N^2)
  \qquad\text{for every fixed }R. \tag{4}
```

Retain the longest interval at each center, belonging to the least speed present. At a random time write $`X`$ for the number of retained hits and $`Y`$ for the number of hits discarded. Write $`M=\mathbb E X`$ and $`W=\mathbb E(X+Y)=2|U|/N`$. The union of intervals does not change on making the selection. Each discarded hit has its center represented by a retained hit.

Give an ordered triple of hits at different centers the following score.

* With three retained hits use $`\min(1,8/(X-2))`$.
* With one discarded and two retained use $`\min(1,2/(X-2))`$.
* In all other cases use zero.

Both positive scores require $`X\ge3`$. The sum on all ordered triples is

```math
T_8(X)+3Y(X-1)\min((X-2)_+,2),\qquad
T_k(n)=n(n-1)\min((n-2)_+,k).
```

Let $`d(x,y,z)`$ be the expected score on a triple of labels. The [two-displacement estimate](moments.md#4-two-displacements) gives

```math
\sum_{x,y,z}d(x,y,z)\ge W^3+1/80-o(1). \tag{5}
```

In fact $`\mathbb E T_8(X)`$ alone is bounded below by $`6M^2-18M+20+1/80-o(1)`$. The extra term restores at least $`6(M-1)(W-M)-o(1)`$. Working with the cap on that extra term matters for the pair bounds.

Here is how we orient the scores **after** using (2)–(3). Retain the order on the three-retained part. Move a discarded label to first place in the mixed part, keeping the order of the other two. This preserves the total and gives the following bounds for the resulting array $`d'`$.

```math
d'(x,y,z)\le 4J(x,y,z),\qquad
\sum_z d'(x,y,z),\ \sum_y d'(x,y,z)\le 56/N^2. \tag{6}
```

For fixed labels in the first and either other position, the three-retained contribution at time $`t`$ sums to at most eight and requires both labels to hit at different centers. For the mixed contribution each of the three original placements of the discarded label costs at most two, again requiring both labels at different centers. For this last bound the retained labels available to complete the triple exclude the retained hit at the discarded center and the retained hit already fixed. Two different centers cost at most $`4/N^2`$ per label pair by the [elementary displacement bound](moments.md#1-two-nearby-times). This proves (6). Restricting the array to any subset of ordered triples before the change of order can only decrease these upper bounds.

## 4. Extraction

Before changing order, $`d\le J`$ for each ordered triple. All triples with $`\lambda>LN`$ together cost at most

```math
|U|^3(8+1/320)/N^3\le W^3+1/320.
```

Among triples with $`N/4<\lambda\le LN`$, omit those with a pair of reduced ratio height at most $`LN`$. There are $`o(N^3)`$ by (4), hence they cost $`o(1)`$ by (3). On the remaining triples with $`\lambda\le LN`$ and positive score, a shortest relation has all entries nonzero. For $`\lambda\le N/4`$ this follows from (2). Otherwise a zero coefficient would give one of the excluded pairs.

Keep just these remaining scores. By (5) their total exceeds $`1/160`$ for sufficiently large $`N`$. Change order as above. From (2)–(3) and (6),

```math
d'(x,y,z)\le \frac{C_1}{N^2\lambda},\qquad C_1=\max(56,4CL).
```

Indeed on the intermediate range $`1/N\le L/\lambda`$. Thus weights $`N^2d'/C_1`$ have both pair bounds at most one, and are at most the reciprocal of the relation height. Independently color each speed uniformly with one of three colors. Keep triples whose colors in order are $`1,2,3`$. Some coloring keeps at least $`1/27`$ of the weight. Its color classes are the three disjoint sets in the statement. This proves (1) along sequences with (4), with an absolute positive fraction of $`N^2`$.

To see the unrestricted claim, suppose it fails. Take counterexamples with $`\delta=1/j`$, $`K=j`$, $`N\ge j`$ along $`j\to\infty`$. If at least $`\epsilon N`$ speeds lie on some grid $`g\{1,\ldots,\lfloor R N\rfloor\}`$ along a subsequence with fixed $`R\ge1`$ and $`\epsilon>0`$, split those speeds into three parts of nearly equal size. Every triple from the parts admits coefficients

```math
(z/g,z/g,-(x+y)/g)
```

of height at most $`2RN`$ before common factors are removed. Giving each triple weight $`1/(2RN)`$ satisfies every pair bound and gives a positive fraction of $`N^2`$, a contradiction.

We can therefore use [the reduction to large reduced ratios](../scale-mass/#2-reduction-to-large-reduced-ratios) to obtain a sublist $`U`$ satisfying (4) with $`p_N(U)\to0`$. Indeed the proof bounds the mass of the deleted family on its own, by summing the largest interval lengths at its distinct centers. Alternatively, losing the originally assigned intervals of total length $`o(1)`$ already suffices since every other originally assigned interval remains. Apply the preceding extraction and take $`j`$ sufficiently large. This final contradiction proves Theorem 1.

## 5. Two consequences and a limitation

For any $`x\in V`$ and distinct $`y,z\in V\setminus\{x\}`$, write $`h(x,y,z)`$ for the least height of a relation having all coefficients nonzero. Put

```math
D_K(x,y)=\sum_{\substack{z\in V\setminus\{x,y\}\\h(x,y,z)\le KN}}\frac1{h(x,y,z)}.
```

If $`N\ge N_0`$ and $`p_N(V)<\delta`$, then

```math
\sum_{x\ne y}\min(1,D_K(x,y))\ge\delta N^2
```

by (1). In particular, at least $`\delta N^2/2`$ ordered pairs have $`D_K(x,y)\ge\delta/2`$.

Put $`E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\}`$. In the regime $`E(V)=o(N^3)`$ even after removing all triples with any relation of bounded height, the weights still sum to at least $`(\delta-o(1))N^2`$, for each fixed bound. Indeed, for fixed nonzero $`a,b,c`$, count coincidences of $`ax+by`$ by applying Cauchy–Schwarz to the difference counts of $`aV,bV`$. The number is at most $`E(V)`$. Cauchy–Schwarz over $`z`$ now gives at most $`\sqrt{N E(V)}=o(N^2)`$ solutions to $`ax+by+cz=0`$. Each triple costs at most one. Thus in this regime the relation weights require **superquadratically many triples**. For each fixed $`H`$ all but $`o(N^2)`$ of the weight is on triples of weight at most $`1/H`$, then $`H`$ can be arbitrarily large.

The [phase comparison](phases.md) gives a separate obstruction in this same regime. A low-energy near-cover would have a persistent difference between discrete and continuous thinning on the same list of returns. We do not exclude either the growing relation heights or this phase discrepancy.
