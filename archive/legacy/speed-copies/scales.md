# Finding the prescribed copies

[Main results and proof index](README.md)

## 1. A common set of speeds

Use the notation for the system $`L`$, the pattern $`P`$ and the dimension $`d`$ in [the theorem with several scales](README.md#2-several-scales-satisfying-a-linear-system). We first work with the polynomial-height sequence of [the profile theorem](../schur/profile.md#1-profile-theorem), continuing to its subsequence. The shrinking basis from that result will be denoted by $`B`$, its horizontal dimension by $`l`$, its integral speed form by $`\Phi`$ and its column lengths by $`1/L_i`$. Write

```math
\mathcal B(c)=\{j\in\mathbb Z^l:|j_i|\le c L_i\},
  \qquad L_i\to\infty,\quad\prod_i L_i\asymp N.
```

For every fixed $`c>0`$ the box has size comparable to $`N`$ and $`\Phi`$ is injective on it for large $`N`$. Also $`\|Bj\|\asymp\max_i |j_i|/L_i`$.

Fix $`\rho>0`$ less than the profile theorem's radius $`\alpha`$ and put

```math
A=\{\Phi(j)\in S:\|Bj\|<\rho\}
```

using the structural list $`S`$ there. We have $`|A|\gg N`$. In fact, use a nonnegative continuous bump of positive integral supported in $`\|Bj\|<\rho/T`$, where $`T`$ is the multiplier bound there. Its total weight is comparable to $`N`$ by the shrinking mesh. The profile inequality counts $`\gg N`$ successes $`n\Phi(j)`$ with $`1\le|n|\le T`$, and they belong to $`A`$ with multiplicity at most $`2T`$ by injectivity. For a fixed $`c_0`$,

```math
A\subseteq\Phi(\mathcal B(c_0)),\qquad
A\pm A\subseteq\Phi(\mathcal B(2c_0)).
\tag{1}
```

In particular $`|A+A|=O(N)`$.

We prove the lower bound whenever there are a vector $`z\in\mathbb Q^d`$ and a set $`\mathcal F\subseteq\mathcal B(2c_0)^d`$ such that

```math
|\mathcal F|\gg N^d,\qquad z+\Phi(\mathcal F)\subseteq E.
\tag{2}
```

Here $`\Phi`$ acts on each of the $`d`$ columns. The set $`A`$ was fixed before choosing the coloring and $`E`$.

## 2. A finite family of possible scales

For any sequence of colorings take the [types and indicators](../rado-speeds/multiples.md#2-a-finite-family-of-indicators) for the given $`q,h,K,\eta`$. A type $`\tau`$ fixes a nonzero signed multiplier $`c_\tau`$ divisible by $`h`$, an exponent $`e_\tau`$ and a color. Its indicator $`f_{\tau,N}(j)`$ tests membership in $`S`$, color and the upper bound on the winning fraction for the speeds

```math
b^{e_\tau} c_\tau\Phi(j),\qquad 1\le b\le K.
```

We can keep extra tests at $`b=2`$ when $`K=1`$. Membership in $`A`$ follows too whenever $`j\in\mathcal B(c)`$ and $`c>0`$ is sufficiently small. Indeed the finite list bounds all these multipliers, so the positions after multiplication have norm less than $`\rho`$.

On such a box with $`c`$ sufficiently small use the [approximation by structured functions](../rado-speeds/counting.md#1-the-structured-functions-cover-a-box). After further extraction write

```math
f_{\tau,N}=g_{\tau,N}+r_{\tau,N},
  \qquad 0\le g_{\tau,N}\le1.
```

For some fixed $`\beta>0`$, at all but $`o(N)`$ indices in the box at least one type has $`g_{\tau,N}\ge\beta`$. The residuals have the cancellation property used in §4 below.

Use the [finite list of coefficient vectors](../rado-speeds/coloring.md#1-the-required-rank) for the number of types as colors. Thus $`\mathcal V\subset\mathbb Z^R\setminus\{0\}`$ is fixed, and any coloring by types gives a matrix $`W`$ with $`s`$ rows $`w_i`$ in $`\mathcal V`$ of a single type and

```math
LW=0,\qquad \operatorname{rank}W=r.
```

Any two distinct rows of such a matrix are linearly independent.

Choose $`D\ge1`$ clearing every denominator in $`P`$. Take a matrix $`J=(j_1,\ldots,j_R)`$ of $`R`$ horizontal columns in $`\mathcal B(c_1)`$, taking $`c_1>0`$ small enough that $`D J w\in\mathcal B(c)`$ for all $`w\in\mathcal V`$, regarding $`w`$ as a column. The scale vector corresponding to $`J,W,\tau`$ will be

```math
y_i=c_\tau\Phi(D J w_i). \tag{3}
```

For $`M\in P`$, the shift $`My`$ then equals the columnwise image under $`\Phi`$ of

```math
\sum_{a=1}^R p_a j_a,\qquad
p_a=D c_\tau (M W)_{\cdot,a}\in\mathbb Z^d.
```

Here $`p j`$ for $`p\in\mathbb Z^d`$ means the $`d`$ columns $`p_i j`$. Choose a single finite set $`Q\subset\mathbb Z^d`$ containing $`0`$ and **all** the vectors $`p_a`$ for every allowed matrix, type, pattern entry and column. We will require simultaneous success of the shifts even when each $`p_a`$ is chosen independently from $`Q`$.

## 3. A fixed grid inside a dense set of tuples

Consider any $`\mathcal H\subseteq\mathcal B(2c_0)^d`$ of size at least $`aN^d`$ for a fixed $`a>0`$. We claim that for $`\gg N`$ choices of $`j\in\mathcal B(c_1)`$,

```math
\left|\bigcap_{p\in Q}(\mathcal H-pj)\right|
  \gg N^d. \tag{4}
```

The implicit constants can depend on $`a`$ and the fixed parameters.

Enlarge $`Q`$ if necessary to include the coordinate vectors. Let $`m`$ be a large integer, fixed independently of $`N`$. Choose $`g`$ uniformly in $`\mathcal B(c_1/m)`$ and $`X`$ independently uniformly in $`\mathcal B(2c_0+c_1)^d`$. For any $`v\in\{1,\ldots,m\}^d`$ the chance that $`X+vg\in\mathcal H`$ is bounded below by a fixed positive constant independent of $`m`$, since every point of $`\mathcal H-vg`$ lies in the sampling box. Therefore with probability bounded below, a fixed positive fraction of the grid of $`v`$ works.

Take $`m`$ large enough for this density and $`Q`$ in [the multidimensional Szemerédi theorem, Gowers, Theorem 10.3](https://arxiv.org/pdf/0710.3032#page=51). The successful grid points contain $`v_0+kQ`$ for some integer $`k\ge1`$. We have $`v_0`$ in the grid and $`k\le m`$, by the choices of $`Q`$. Then $`j=kg`$ and $`X'=X+v_0g`$ satisfy $`X'+pj\in\mathcal H`$ for every $`p\in Q`$. The output $`(j,X')`$ has bounded multiplicity since fixing $`v_0,k`$ recovers the inputs. This yields $`\gg N^{d+1}`$ such pairs and proves (4) by averaging.

Start with $`\mathcal H=\mathcal F`$. At each stage choose a column $`j_a`$ as in (4) and replace $`\mathcal H`$ by that intersection. It stays inside the original set since $`0\in Q`$. At each of the fixed $`R`$ stages at least a constant times $`N`$ choices are possible, and at the end there are still $`\gg N^d`$ points $`X`$ available. Hence $`\gg N^{d+R}`$ pairs $`(X,J)`$ satisfy

```math
H(X,J):=\prod_{(p_1,\ldots,p_R)\in Q^R}
1_{\mathcal F}\left(X+\sum_{a=1}^R p_a j_a\right)=1. \tag{5}
```

## 4. Transfer without any regularity on the set of tuples

For fixed $`w\ne0`$ each value of $`D J w`$ has $`O(N^{R-1})`$ preimages, by solving for a column with nonzero coefficient. Thus except for $`o(N^{d+R})`$ pairs in (5) we may color each $`w\in\mathcal V`$ by a type for which $`g_{\tau,N}(D J w)\ge\beta`$. Choose $`W,\tau`$ as in §2 for this coloring. By pigeonholing and extraction, one choice gives

```math
\sum_{X,J} H(X,J)
\prod_{w\in\mathcal W}g_{\tau,N}(D J w)
  \gg N^{d+R}, \tag{6}
```

where $`\mathcal W`$ contains the distinct rows of $`W`$ once each. Sum over $`X\in\mathcal B(2c_0)^d`$ and $`J\in\mathcal B(c_1)^R`$.

We may replace $`g`$ by $`f`$ in (6). Telescope the product. Each error term has a distinguished residual at a form $`D J w`$. Use the [mixed-radix encoding and inverse theorem](../ray-colors/colors.md#3-cancellation-on-a-line) on all $`d+R`$ horizontal columns. More explicitly take radices of size comparable to $`L_i`$ and a prime modulus comparable to $`N`$, large enough for injectivity on a fixed enlargement containing all column boxes and all linear expressions in (5) and (6). Every column becomes a scalar of the prime field. Each indicator of $`\mathcal F`$ becomes an arbitrary bounded function on a $`d`$-tuple of field elements by extension by zero. The individual column cutoffs and injectivity ensure agreement with the finite sums. The normalizing factor for passage to field averages is comparable to $`N^{d+R}`$.

If a column cutoff is proportional to the distinguished form we include it in that residual. It is a fixed congruence and subbox restriction on the value of $`D J w`$, since only one column then occurs with nonzero coefficient. In the field the condition can be specified exactly by requiring the distinguished value to be the encoded image of the allowed column multiplied by that fixed nonzero coefficient. As in the cited proof, the resulting residual on the field has every fixed Gowers norm of order at least two tending to zero. Indeed a correlation given by the prime cyclic inverse theorem pulls back to a bounded-complexity nilmanifold test on the box, contradicting residual orthogonality with these restrictions.

For each other row or remaining column cutoff, there is a direction in the field variables leaving its argument fixed and changing the distinguished form by one, by nonproportionality. The same holds for each whole tuple in (5). Choose a change of $`J`$ giving increment one to $`D J w`$, and change the $`d`$ coordinates of $`X`$ to cancel the resulting increments in that tuple.

Average over a uniform translation along the first such direction. The associated factor stays fixed. Apply Cauchy–Schwarz in the outer variables to discard this factor, then expand the square. The residual acquires a multiplicative difference at a uniform increment. At each further step all translates of the next factor stay fixed under its direction. Repeating bounds the field average in absolute value by a fixed Gowers norm of the residual, using dummy constant factors if needed to reach order two. This proves the replacement in (6), with $`o(N^{d+R})`$ error.

## 5. Counting outputs

Now (6) gives $`\gg N^{d+R}`$ pairs with all the indicators equal to one. Set

```math
x=z+\Phi(X),\qquad y_i=c_\tau\Phi(D J w_i).
```

We have $`Ly=0`$ and all the color, power, divisibility and winning properties of §2. Enlarging the competing color from $`S`$ to $`V`$ can only lower the winning fractions. Equations (2), (3) and (5) give $`x+My\in E`$ for every $`M\in P`$.

The output determines $`X`$ by injectivity, and determines every $`D J w_i`$ as well. By the rank $`r`$ of $`W`$, fixing the $`R-r`$ columns outside a nonsingular minor then determines all remaining columns. The multiplicity is $`O(N^{R-r})`$, so there are $`\gg N^{d+r}`$ distinct copies, with one color and one exponent.

## 6. One color and exponent before choosing the points

Fix the sequence of colorings and the resulting finite list of types. Fix a density $`a>0`$ and a finite list of dimensions and patterns $`(d_i,P_i)`$, all using the same $`L`$. For each $`N`$ we can choose one pair of a color and exponent from the list of types so that the lower bound in §5 holds uniformly for **every** $`i`$ and every set

```math
\mathcal F\subseteq\mathcal B(2c_0)^{d_i},
  \qquad |\mathcal F|\ge a N^{d_i}.
```

Here the point set for counting is exactly $`z+\Phi(\mathcal F)`$, with arbitrary $`z\in\mathbb Q^{d_i}`$. Translations leave the count unchanged. This statement concerns the conditions on scales. The height and distinctness exclusions are imposed afterwards.

Otherwise on a subsequence each candidate pair has some offending pattern and set giving $`o(N^{d_i+r})`$ copies with that pair. Fix these assignments of patterns on a further subsequence, allowing repetitions. Take the Cartesian product of all the offending index sets, and the product pattern consisting of all vertical stacks of one matrix from each corresponding pattern. The product has dimension $`d'`$ equal to the sum of the dimensions, and its density relative to $`N^{d'}`$ is bounded below by a fixed power of $`a`$. Use §§2–5 with this single product and zero translation. The finite list of types is unchanged, since it depends only on the profile and the scale requirements.

This gives $`\gg N^{d'+r}`$ outputs with one candidate pair. Project onto the offending factor for that pair, keeping the whole scale vector. Each projected output has $`O(N^{d'-d_i})`$ preimages since the remaining anchor coordinates lie in their fixed boxes. The projected count is therefore $`\gg N^{d_i+r}`$, a contradiction. The argument permits any fixed finite list of dimensions and patterns simultaneously, even those with zero displacement on $`U`$.
