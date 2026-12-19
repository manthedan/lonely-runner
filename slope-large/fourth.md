# A fourth moment uniform in the length ratio

[Main results and proof index](README.md)

We strengthen [the unequal-length estimate](../slope-palm/unequal.md). We need to sum over divisors with a cost of exactly the reciprocal divisor, so a subpower loss in the longer length would be too large here.

## 1. The bound

Let $`1\le A\le D`$ and let $`\mathcal T`$ consist of reduced fractions $`a/b`$ with $`0<|a|\le A`$, $`1\le b\le D`$. Let $`d\ge2`$, $`L_1\ge\cdots\ge L_d\ge1`$, $`V=\prod_j L_j`$, and

```math
\mathcal X=\{x\in\mathbb Z^d:|x_j|\le L_j,\
(x_2,\ldots,x_d)\ne0\}.
```

For $`\eta=1/(2048d)`$ we claim

```math
\#\left\{(t_i,x_i)\in\mathcal T\times\mathcal X\ (1\le i\le4):
\sum_i t_i x_i=0\right\}
  \ll_d V^3 A^2 D^2A^{-\eta}(1+A/V)^{3\eta}. \tag{1}
```

Call an integral relation $`\sum_i z_i t_i=0`$ full if all $`z_i`$ are nonzero. Call it nondegenerate if no proper nonempty subsum vanishes.

We first recall the counting device of [the box argument](../slope-palm/fourth.md#2-relations-between-four-fractions). For fixed $`t=(t_1,\ldots,t_4)`$ write $`\Gamma_t`$ for its lattice of integral relations and $`\lambda_1\le\lambda_2\le\lambda_3`$ for the successive minima in the maximum norm. They are $`O(D^2)`$ by the three separate relations between the first term and each other term. Put

```math
G=\prod_{j=1}^d\prod_{i=1}^3\min(L_j,\lambda_i).
```

The number of choices for the $`x_i`$ at fixed $`t`$ is $`O_d(V^3/G)`$ by counting each coordinate column.

For either condition, full or nondegenerate, let $`l`$ be the shortest length of a relation meeting it. We have $`l\ll\lambda_3`$ because the condition excludes at most fourteen proper hyperplanes in the space of relations. A combination of vectors realizing the minima with coefficients in $`\{0,\ldots,14\}`$ avoids them. Moreover there are

```math
\gg\prod_i\max(1,l/\lambda_i)
```

such relations of length $`O(l)`$. Start with a shortest one and add independent vectors realizing minima at most $`l`$, each with coefficients from zero through $`\lceil 30l/\lambda_i\rceil`$. On each forbidden hyperplane some coefficient is determined by the others, or the intersection is empty.

Suppose at any fixed $`z`$ of the required size $`O(D^2)`$ there are at most $`E`$ tuples $`t`$ satisfying the given condition. Group $`l,\lambda_i`$ into dyadic ranges, retaining the symbols for estimates up to constants. Summing over $`O(l^4)`$ choices of $`z`$ gives

```math
\#\{t\}\ll E l\prod_i\min(l,\lambda_i) \tag{2}
```

in a group. Whenever $`l\ll_d L_2`$, this bounds the sum of $`1/G`$ over those tuples by $`O_d(E)`$. Indeed charge the three factors on the right to the $`L_2`$ factors in $`G`$, then use $`l\ll_d\min(L_1,\lambda_3)`$. In applying this observation to full relations, $`l\ll_d L_2`$ always holds for tuples contributing to (1). The second through last columns jointly use all four entries, so a bounded integral combination is full.

## 2. The longer numerator range

First suppose $`A\ge D^{1/100}`$. Use full relations. The estimate [for reduced sums](../slope-palm/unequal.md#2-the-stronger-divisibility-bound) gives $`E\le A^2 D^{2+o(1)}`$. We spell out how to save the required power uniformly in $`V`$.

If $`V\le A^{1/2}`$ we may use (2) directly, since $`A^{-\eta}(1+A/V)^{3\eta}\ge A^{\eta/2}`$ absorbs all subpower losses and the logarithmic groups. Otherwise take $`\delta=1/(256d)`$, so $`L_1\ge A^{1/(2d)}`$.

* When $`\lambda_2\ge A^\delta`$, charging the factors in (2) leaves an extra $`\min(L_1,\lambda_2)`$ in $`G`$, saving $`A^\delta`$.
* When $`\lambda_3\le A^{10\delta}`$, the three independent relations have $`O(A^{120\delta})`$ choices and determine $`t`$ up to a scalar. Thus even without $`G`$ the bound is $`O(A^{120\delta}AD)`$.
* Otherwise, if $`\lambda_2<A^\delta`$ and the first two relations jointly use all four terms, then $`l\ll A^\delta`$. Charging $`l`$ to $`\min(L_1,\lambda_3)`$ saves at least $`A^{9\delta}`$ up to constants.
* In the remaining case the first two relations use a common set of three terms. They have $`O(A^{6\delta})`$ choices and fix those three fractions up to a scalar. This gives $`O(A^{6\delta}A^2D^2)`$ tuples and $`G\gg A^{10\delta}`$.

Summing the groups proves (1) in this range.

## 3. Short numerators without pair cancellation

Now $`A<D^{1/100}`$. At a fixed full $`z`$ of length $`O(D^2)`$ the number of nondegenerate relations is at most

```math
E\ll A^4 D^{2-1/20+o(1)}. \tag{3}
```

Fix the numerators. Rewrite $`z_i a_i/b_i=c_i/e_i`$ in lowest terms after choosing $`(z_i,b_i)`$, with $`D^{o(1)}`$ possibilities for these gcds. Here the $`c_i`$ are fixed by the choices and the $`e_i`$ determine all denominators.

The maximal valuation at every prime occurs on at least two of the $`e_i`$, by clearing the reduced denominators. Factor

```math
e_i=\prod_{I\ni i} d_I,\qquad |I|\ge2,
```

using one prime factor of $`d_I`$ per positive valuation level at which the set reaching that level is $`I`$. There are eleven variables, with $`\prod_I d_I^{|I|}\le D^4`$. Count their choices on dyadic ranges.

If some $`d_I\ge D^{1/10}`$ with $`|I|\ge3`$, the product of the variables is at most $`D^{2-1/20}`$. If a pair variable is at least $`D^{1/10}`$, there are at most $`O(D^{2-1/10})`$ choices in the ranges for the other variables. Holding these fixed, the equation determines the pair variable since the two subsums are both nonzero. When all variables are smaller, the count is $`O(D^{11/10})`$. This proves (3), allowing dyadic constants at the thresholds.

Write $`x_i'`$ for the vector of all but the first coordinate. First suppose the four vectors $`t_i x_i'`$ have no vanishing proper nonempty subsum. A bounded integral combination of the corresponding columns gives a nondegenerate relation of size $`O_d(L_2)`$, by the same avoidance argument as in §1. Use (2) for nondegenerate relations with (3). This proves (1) here, since the saving $`D^{1/20}`$ more than absorbs $`A^{2+\eta}`$ and the logarithmic and subpower losses.

## 4. Two cancelling pairs

In the remaining case there are two cancelling pairs among $`t_i x_i'`$, since none of these vectors is zero. Write $`V'=V/L_1`$. For an individual pair we have

```math
\#\{(t_1,x_1',t_2,x_2'): t_1 x_1'+t_2 x_2'=0\}
  \ll_d AD(V')^{3/2}. \tag{4}
```

Indeed split the nonzero vectors into primitive lines. Up to signs their integer coefficients on each line range from $`1`$ to some $`K`$. If the two coefficients reduce to coprime $`i,j`$ after removing their gcd, then $`t_2`$ is $`\pm (i/j)t_1`$. Write $`t_1=a/b`$. For $`u=(i,b)`$ and $`v=(j,a)`$ the reduced numerator and denominator of $`t_2`$ have absolute sizes $`i|a|/(uv)`$ and $`jb/(uv)`$. For fixed $`u,v`$ we have at most

```math
\frac{2AD}{uv}\min(1,uv/i)\min(1,uv/j)
  \le\frac{2AD}{\max(i,j)}
```

choices by divisibility. There are at most $`\tau(i)\tau(j)`$ choices of $`u,v`$, and at most $`K/\max(i,j)`$ choices for the removed gcd. Summing over $`i,j\le K`$ gives $`O(AD K^{3/2})`$ using $`\tau(i)\ll i^{1/8}`$ and summing by $`\max(i,j)`$. Now $`\sum K\ll_d V'`$ proves (4).

The two pairs therefore give $`O_d((AD)^2(V')^3)`$ choices. For each, the first coordinate column allows

```math
\ll L_1^3/\min(L_1,\lambda_3)
```

choices. This proves (1) if $`V\le A^{1/2}`$ or $`\lambda_3\ge A^\eta`$. Otherwise the count by three short independent relations from §2 applies, using the bound $`O_d(V^3)`$ on the number of coordinate choices at any fixed $`t`$. This proves (1) in all cases.

## 5. Weighted version

Use the height range $`\mathcal Q_h`$ and the weight $`\omega(t)=\min(1,h/(\gamma |a|))`$ of [the earlier estimate](../slope-palm/unequal.md), with $`\gamma\ge1`$. Put $`r=h/\gamma`$ and assume $`V\ge\max(1,r)`$.
Then

```math
\sum_{\substack{t_i\in\mathcal Q_h,\ x_i\in\mathcal X\\
\sum_i t_i x_i=0}}
\prod_i\omega(t_i)
  \ll_d V^3\frac{h^4}{\gamma^2}\min(r^2,r^{-\eta}). \tag{5}
```

To prove this, express the left side as a fourth norm raised to the fourth power. Clear all denominators by a common integer and use the Fourier sum on the $`d`$-torus with the resulting integral frequencies and the indicated weights. The weighted list is symmetric under negation, giving the asserted norm identity. Split into dyadic numerator ranges $`A/2<|a|\le A`$ with $`1\le A\le 4h`$. Use the triangle inequality and (1) with $`D=4h`$ to bound the fourth root by

```math
\ll_d V^{3/4}h^{1/2}\sum_A
\min(1,2r/A)A^{1/2-\eta/4}(1+A/V)^{3\eta/4}.
```

At $`r\ge1`$ the sum is $`O_d(r^{1/2-\eta/4})`$ by splitting at $`A=r`$ and using $`V\ge r`$. For $`r<1`$ it is $`O_d(r)`$. This proves (5). In particular the extra factor after taking fourth roots is summable on dyadic $`h`$ uniformly in $`\gamma`$.
