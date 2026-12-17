# Weighted cancellation in a line and a plane

[Main results and proof index](README.md)

For $`p`$ prime and $`y_i`$ vectors over $`\mathbb F_p`$ use $`y(I)=\sum_{i\in I}y_i`$, with the same notation for other labels. A zero set is any subset $`I`$ with $`y(I)=0`$. We use [Boolean coefficients and two-digit labels](labels.md) and [bounded modular lifting](lifting.md). Degrees are over $`\mathbb F_p`$ on the Boolean cube of subsets. A bound of negative degree means the polynomial vanishes.

**Proposition.** Fix $`A\ge1`$, $`M>0`$. Let $`d\in\{0,1,2\}`$, $`y_i\in\mathbb F_p^d\setminus\{0\}`$, $`1\le i\le n\le Ap`$. Suppose $`p\mid e`$ and for every zero set $`I`$, including the empty set, there is an integer $`f_I`$ satisfying

```math
|f_I|\le M,\qquad f_I\equiv c(I)\pmod e
```

for fixed $`c_i\in C_e`$. For $`e\ge C_A M`$ with an effective constant depending only on $`A`$, we have

```math
\sum_{y(I)=0}(-1)^{|I|} R(I)\binom{f_I}j=0\quad\text{in }\mathbb F_p,
  \qquad j+\deg R<n-d(p-1). \tag{1}
```

Here $`R`$ is any Boolean polynomial, $`j\ge0`$, and binomials with negative top are interpreted by the formal binomial series.

The sum in (1) includes the empty set. Necessarily $`f_\varnothing=0`$ for the stated range of $`e`$. In dimension zero the conclusion is vacuous since $`n=0`$. For either positive dimension and $`j<p`$, replace $`f_I`$ in the binomial by the sum of integer representatives of $`c_i`$. The product of the binomial, $`R`$ and the zero-set indicator has degree at most $`j+\deg R+d(p-1)<n`$. The alternating sum over all subsets vanishes. The same argument works for every $`j`$ if $`f_I=x(I)`$ on zero sets with $`x_i\in\mathbb Z_{(p)}`$, by using $`(1+z)^{x_i}`$ as in §1 of [Linear labels](labels.md).

## 1. One dimension

If $`n\le2p-1`$ then $`j<p`$ suffices. If $`n\ge2p-1`$, every signed relation among at most $`p`$ positions has a common completion to a pair of zero sets, since the remaining $`p-1`$ or more positions have all residues as subset sums. Thus (1) of [the lifting lemma](lifting.md) holds with bound $`2M`$. Lift all equations $`x(I)=f_I`$ on zero sets over the rationals. The labels $`(x_i-c_i)/p\bmod\mathbb Z`$ vanish on all zero sets, so are the values of a homomorphism from $`\mathbb F_p`$ by the elementary two-block argument in §2 of [Linear labels](labels.md). Therefore all $`x_i`$ are integers. This proves (1).

## 2. The plane without a large line

We may take $`n\ge3p-1`$ since smaller $`n`$ only requires $`j<p`$. First assume that every line through zero has at most $`2p-2`$ positions and at least $`2p-1`$ outside positions.

Here every signed relation on at most $`p`$ positions has a common completion to zero sets. Indeed there remain at least $`2p-1`$ vectors with at least $`p-1`$ outside every line, which suffice to cover the plane. For clarity, if any remaining line has at least $`p-1`$ terms, cover the quotient with outside terms and then the line with its own terms. Otherwise select $`2p-1`$ of the remaining positions, writing $`y_i=(a_i,b_i)`$. Some selection of $`2p-2`$ among them has

```math
[Z^{p-1}W^{p-1}]\prod_i(a_iZ+b_iW)\ne0.
```

If all such coefficients vanished, put $`F(X)=\prod_{a_i\ne0}(X-b_i/a_i)=X^pG(X)+H(X)`$ on the $`2p-1`$ terms, with $`\deg G,\deg H<p`$. Omitting each nonvertical slope $`c`$ gives $`G(c)=[X^{p-1}]F(X)/(X-c)=0`$. Then $`F`$ divides $`GF'-G'F=GH'-G'H`$ of smaller degree, so $`H/G`$ has derivative zero. Since both degrees are below $`p`$, the ratio is constant, forcing a slope of multiplicity at least $`p`$. This is impossible. The nonzero product coefficient gives a nonzero top Boolean coefficient for every target indicator $`(1-(a(I)-s)^{p-1})(1-(b(I)-t)^{p-1})`$, proving coverage.

The lifting lemma now gives rational $`x_i`$ with $`x(I)=f_I`$ for every zero set. If some denominator were divisible by $`p`$, take $`k\ge1`$ minimal with all $`p^kx_i\in\mathbb Z_{(p)}`$. Then $`g_i=p^k(x_i-c_i)\bmod p^2`$ vanish on zero sets but have nonzero reduction as a tuple modulo $`p`$. The linear-label claim and the degree-$`(3p-2)`$ calculation in §§2–3 of [Linear labels](labels.md) imply there is a line with at most $`2p-2`$ outside terms. Those calculations use only $`n\ge3p-1`$, nonzero vectors, the upper bound $`2p-2`$ on every line size and the indicated properties of the $`g_i`$. This contradicts our assumptions. Thus all $`x_i\in\mathbb Z_{(p)}`$ and (1) follows.

## 3. Splitting off a line

All remaining cases have a line $`L`$ with $`h\ge p+1`$ positions, for which either $`h\ge2p-1`$ or $`N=n-h\le2p-2`$. Write $`y_i=(a_i,0)`$ on the line and $`y_i=(a_i,b_i)`$ outside, with $`b_i\ne0`$ outside. Use $`U`$ for subsets on the line, $`B`$ for outside subsets. The target set for $`L`$ is

```math
T=\{-a(B): b(B)=0\}.
```

For $`t\in T`$ choose one $`U_t`$ with $`a(U_t)=t`$, taking $`U_0=\varnothing`$. For any $`U`$ in the fiber of $`t`$ define

```math
d(U)=f_{U\cup B}-f_{U_t\cup B}
```

using any $`B`$ with $`b(B)=0`$ and $`-a(B)=t`$. This is independent of the choice, since it is congruent to $`c(U)-c(U_t)`$ modulo $`e`$ and has absolute value at most $`2M<e/2`$.

We seek $`\mu(U),\nu(B)\in\mathbb Z_{(p)}`$ with

```math
f_{U\cup B}=\mu(U)+\nu(B)
  \qquad (a(U)=-a(B),\ b(B)=0).
```

The two required properties are as follows.

1. For each Boolean monomial $`R_1`$ on the line, of degree $`k_1`$, the function on $`T`$ given by

```math
F_l(t)=\sum_{a(U)=t}(-1)^{|U|}R_1(U)\binom{\mu(U)}l
```

is represented by a polynomial of degree at most $`l+k_1-D`$ where $`D=h-p+1`$. A negative degree means the function vanishes.
2. For $`\nu(B)`$ the assertion (1) holds on the outside positions with the quotient labels $`b_i`$ in dimension one.

These suffice by linearity. Take $`R=R_1R_2`$ with $`R_2`$ an outside monomial of degree $`k_2`$. Expand the binomial in (1) by convolution of $`(1+z)^{\mu(U)}`$ and $`(1+z)^{\nu(B)}`$. The term indexed by $`l`$ alternates

```math
R_2(B)F_l(-a(B))\binom{\nu(B)}{j-l}
```

over $`b(B)=0`$. Its degree budget is at most

```math
k_2+(l+k_1-D)+(j-l)< n-2(p-1)-D=N-(p-1),
```

so property 2 makes it vanish.

### A line with at least $`2p-1`$ positions

The lifting lemma in dimension one on $`L`$ applies to the equations $`x(U)-x(U_t)=d(U)`$ for all relevant fibers, cancelling common positions from the two sides. Indeed all signed relations of support at most $`p`$ on the line admit common completions to line zero sets as in §1, and the right sides are bounded by $`2M`$. It gives rational labels with **all** $`|x(U)|\ll_A M`$. These are integers by the same homomorphism argument as in §1, using the equations of the zero fiber.

Set $`\mu(U)=x(U)`$ and $`\nu(B)=f_{U_t\cup B}-x(U_t)`$ for $`t=-a(B)`$. Property 1 holds by alternating

```math
(1-(a(U)-t)^{p-1})R_1(U)\binom{x(U)}l
```

over the $`h`$ positions. The total degree in Boolean variables and $`t`$ is at most $`p-1+k_1+l`$, and summation requires all $`h`$ Boolean variables. For property 2, the residues $`x_i-c_i\in C_e`$ on $`L`$ vanish in sum on zero sets and so are a homomorphism $`\chi(a_i)`$ by the two-block argument again. Thus

```math
\nu(B)\equiv c(B)+\chi(a(B))\pmod e,
  \qquad |\nu(B)|\ll_A M.
```

Apply §1 with the increased bound, increasing the original $`C_A`$ as necessary. There is no circularity, since the lifting lemma bounds $`|x(U)|`$ by a constant depending only on $`A`$ times $`M`$.

### A line with $`p+1\le h\le2p-2`$ and $`N\le2p-2`$

For property 2 only degrees below $`p`$ are needed, so it suffices that $`\nu(B)`$ agrees modulo $`p`$ with additive labels on the outside positions.

If $`|T|\le p-D`$, use ordinary integer representatives of $`c_i`$ and take

```math
\mu(U)=d(U)+c(U_t),\qquad \nu(B)=f_{U_t\cup B}-c(U_t).
```

These are congruent modulo $`p`$ to $`c(U),c(B)`$ respectively. Property 1 for $`l<p`$ follows by the same alternating sum as in the preceding case with $`c(U)`$ in the binomial. For $`l\ge p`$ interpolate on $`T`$ since $`|T|-1\le l+k_1-D`$.

Finally suppose $`|T|>p-D=2p-1-h`$. Any signed relation on at most $`p`$ line positions has a completion to two subsets of a common fiber of $`T`$. The remaining $`h-p`$ or more positions have at least $`h-p+1`$ subset sums. Their translate by the common sum meets $`T`$ since $`h-p+1+|T|>p`$. Complete further by an outside subset of the corresponding target to get (1) of the lifting lemma with $`2M`$. Hence we can again lift all the line equations $`x(U)-x(U_t)=d(U)`$ over the rationals.

All $`x_i`$ on the line belong to $`\mathbb Z_{(p)}`$. Otherwise take $`k\ge1`$ minimal with $`p^kx_i\in\mathbb Z_{(p)}`$ throughout the line. The $`g_i=p^k(x_i-c_i)\bmod p^2`$ then have constant sum modulo $`p^2`$ on every relevant fiber and vanish in sum on the zero fiber. Their reductions modulo $`p`$ form a nonzero tuple. The fiber polynomial in [Linear labels §4](labels.md) forces $`|T|\le p-D`$, a contradiction.

Take $`\mu(U)=x(U)`$ and $`\nu(B)=f_{U_t\cup B}-x(U_t)`$ as before. The same alternation proves property 1. The one-dimensional linear-label fact shows that $`x_i-c_i\equiv\lambda a_i\pmod p`$ on $`L`$, hence $`\nu(B)\equiv c(B)+\lambda a(B)\pmod p`$, which proves property 2. This finishes the proof. $`\square`$

## 4. A rational consequence with no size restriction

Let $`y_1,\ldots,y_n\in\mathbb F_p^2`$, now allowing zero vectors. Suppose $`x_i\in\mathbb Q`$ and $`c_i\in\mathbb Z`$ satisfy, on all zero sets,

```math
x(I)\in\mathbb Z,\qquad x(I)\equiv c(I)\pmod p.
```

Then (1) holds with $`d=2`$ and $`f_I=x(I)`$, with no bound on the tuple size or the heights of the $`x_i`$. In particular if $`x(I)>0`$ for all nonempty zero sets, then

```math
\max_{y(I)=0} x(I)\ge n-2p+2. \tag{2}
```

First take all $`y_i\ne0`$. Fix the data, so both $`A=\max(1,n/p)`$ and $`M=1+\max_{y(I)=0}|x(I)|`$ are fixed. Choose a prime $`\ell\ne p`$ arbitrarily large, avoiding the denominators of all $`x_i`$. Prescribe a label at position $`i`$ modulo $`p\ell`$ by its residues $`c_i`$ modulo $`p`$ and $`x_i`$ modulo $`\ell`$. Its sums on zero sets agree with $`x(I)`$ modulo $`p\ell`$. The proposition therefore gives (1) as soon as $`\ell`$ is large enough.

Each position with $`y_i=0`$ has integral $`x_i`$ by its singleton constraint. To include such positions it suffices to handle a monomial $`R`$, split between the two lists. Expand $`\binom{x(I)}j`$ by binomial convolution over the two lists. On the list of zero vectors, a term vanishes after alternation unless its share of the degree budget is at least the length of that list, by [Linear labels §1](labels.md). Otherwise the budget left on the other list is strictly below its length minus $`2(p-1)`$, so (1) applies there.

For the last assertion consider $`\sum_{y(I)=0}(-1)^{|I|}(1+z)^{x(I)}`$ over $`\mathbb F_p`$. It takes the value one at $`-1`$. If (2) failed, all of its coefficients would vanish by (1) with $`R=1`$.
