# Arbitrary second coordinates and unrestricted sizes

[Main results and proof index](README.md)

This result uses [primitive congruences](test.md), [random anchors](sample.md), and the [grouping argument for small relations](../rescaled-triples/README.md). In the notation of this note there is **no** hypothesis on speed sizes, normalized pair heights, the sizes of the marks, or the sizes of the primitive coefficients in the main theorem.

## 1. Statement

In each of three positions take at most $`N`$ distinct positive integer speeds. For a triple $`x_1,x_2,x_3`$ in use choose one primitive relation

```math
a_1 x_1+a_2 x_2+a_3 x_3=0,\qquad a_i\ne0,\qquad h=\max |a_i|.
```

Use nonnegative measurable periodic scores $`W`$ supported on simultaneous hits $`|x_i t-n_i|\le K/N`$ at three distinct centers, and on

```math
a_1 n_1+a_2 n_2+a_3 n_3=0.
```

Assume a fixed pointwise bound on the total score of all completions at any fixed pair in any two positions. All hits may be raw, without a winner requirement.

Suppose that each speed in each position has a mark $`z_i`$ in a vector space over $`\mathbb Q`$, that $`\sum_i a_i z_i=0`$ for every triple in use and that the three marked columns $`(x_i,z_i)`$ have rank two over $`\mathbb Q`$ on each such triple. Equivalently all three pairs of marked columns are independent, by the nonzero coefficients.

**Theorem.** If the least $`h`$ tends to infinity, the sum of the expected scores is $`o(1)`$. This also holds for arbitrary $`h`$ if any one list has additive energy $`o(N^3)`$.

There is an unmarked variant. Replace the entire mark assumption by

```math
H(x_i,x_j)=\max(x_i,x_j)/\gcd(x_i,x_j) >
  \exp\big((\log N)^{600}\big)\qquad(i\ne j)
```

on participating triples. Both conclusions still hold.

Consequently the freedom to choose any dependent system of complex marks, real marks, or rational directions of arbitrary rank has no effect as long as proportionality is broken. The same statements work with $`O(N)`$ labels by partitioning into boundedly many pieces. When the marks are fixed, rank two already ensures uniqueness up to sign of the admissible relation.

## 2. Two kinds of labels

Normalize the scores by a fixed factor so that, writing $`w=N^2\int W`$,

```math
w\le1/h,\qquad \sum_{x_i}w\le1.
```

These follow from [the individual and pair bounds](test.md#2-a-fixed-slope-and-the-vector-bound). Use the normalization giving fixed-slope divisor and vector bounds $`1/m`$ there as well. Discard $`h>N^2`$ at cost $`O(N)`$ in $`w`$ by the individual bound. Each fixed relation admits $`o(N^2)`$ triples if one list is sparse, by Cauchy applied to the sum of two dilates including the sparse list and the mixed energy bound by the geometric mean. Hence it suffices to use least $`h\to\infty`$ and $`h\le N^2`$, by slowly increasing the cutoff on bounded relations.

For the marked theorem replace the marks by integers, by taking a rational linear functional on the finite-dimensional span avoiding the finitely many nonzero vectors $`x_i z_j-x_j z_i`$ up to scaling, then clearing denominators. Construct purely algebraic labels

```math
y_i=M x_i+z_i
```

for an arbitrarily large positive integer $`M`$. They are positive and distinct within each role, satisfy the same relations, and every participating pair has

```math
H(y_i,y_j)>\exp((\log N)^{600}). \tag{1}
```

Indeed their gcd divides the nonzero determinant of the original two marked columns, independent of $`M`$. In the unmarked version simply take $`y_i=x_i`$.

The grouping arguments that follow use these $`y_i`$ as integer labels with the original weights and relations. All congruence tests still use the original $`x_i`$ and the actual numerators.
At a fixed pair and slope, the weight with a given divisor $`m`$ of the opposite coefficient is at most $`1/m`$. For any assigned rational vectors $`V_i`$ satisfying the relation on a subfamily, the vector bound with the same constant holds for the normalized coefficients $`C_i`$ of [the congruence note](test.md#2-a-fixed-slope-and-the-vector-bound). These two conclusions apply regardless of which labels were used to assign the vectors.

## 3. Choosing groups and a scale

Suppose instead that $`\sum w\gg N^2`$. Use [Choosing a scale](../rescaled-triples/classes.md) with the following precise changes. Take $`H_*=N^2`$ in the grouping on $`y_i`$, retaining $`\theta=1-10^{-8}`$. Thus $`\lambda_i=u_{I_i}/y_i=b_i/d_i`$ for the positive rational center $`u_{I_i}`$ of group $`I_i`$, with $`\gcd(b_i,d_i)=1`$. Let $`m_i`$ be its size. The center relation is $`\sum_i \rho_i u_{I_i}=0`$ with $`\rho_i=a_i/\lambda_i`$. Let $`\beta_i=\rho_j/\rho_k`$ for the complementary pair in fixed order, and let $`L`$ be the maximum negative log of the three adjusted slope loads, in the full family as there. The estimate (2) there is unchanged since it uses only the pair bounds, the weight $`1/h`$, the equations on $`y`$ and $`h\le H_*`$.

The total with $`L`$ bounded is $`o(N^2)`$. Otherwise as in that argument keep a positive part with

```math
|\log m_1-\log h|+\log(h/|a_3|)=O(1).
```

At fixed $`y_1,y_2`$ there are boundedly many possible slopes $`a_1/a_2`$ of height $`\le h\le m_1^2`$. The labels specify the original pair. Apply [the divisor window](test.md#3-a-divisor-window-at-a-fixed-slope) for $`U=\log m_1\to\infty`$, uniformly outside $`o(N^2)`$ pairs.
Those exceptions are negligible by the pair bound.

Apply the remainder of §2 there, omitting only the assertion $`N\ge\exp(T^{1000})`$. We obtain

```math
T<L\le2T,\quad T\to\infty,\quad T\le40\log N,\quad
J=T^{1.1},\quad B=\log T,\quad 1\le m\le N
```

and a retained subfamily of weight at least $`N^2 B^{-7}`$ with

```math
|\log(m_i/m)|,\ |\log(h/m)|,\ |\log(b_i/m)|\le6J,\qquad
d_i\le e^J,\qquad H(\beta_i)\le e^J. \tag{2}
```

One index, say the first, attains the maximum in $`L`$ throughout this subfamily. In particular the weight per adjusted slope at fixed $`I_2,I_3`$ is at most $`e^{-T}m_2m_3`$. Put $`n=N/m`$.

## 4. When there are many groups

Suppose $`\log n>T^{130}`$ on a subsequence. Then [the construction of coordinates](../rescaled-triples/coordinates.md), [factor separation](../rescaled-triples/factors.md), [entropy](../rescaled-triples/entropy.md) and [regrouping](../rescaled-triples/regrouping.md) apply unchanged. We check the size interfaces.

* In the construction the estimate $`n=N^{1-o(1)}`$ is used only to give enough room in the volume bounds and obtain a long axis. The number of required centers is at least $`ne^{-6J}B^{-40}`$ in each role, exceeding $`\exp(T^{14})(3\exp(T^{100}))^{T^{10}}`$ by the current assumption. The growth and projection costs, using only the center equations with coefficients $`\exp(O(J))`$ and the group masses, are unchanged.
* With first coordinate nonzero at both ends, parallel rational coordinate vectors at a participating pair would give height at most $`n m\exp(T^{31})=N^{1+o(1)}`$ by the first coordinates, denominators and (2), contrary to (1). The product enumeration in factor separation has size at most $`n m\exp(T^{31})=N\exp(T^{31})`$. The estimate $`\exp(T^{81})<\exp(T^{100})`$ for the minor argument is unchanged.
* All uses of time in these chapters are covered by the two congruence bounds of §2. Entropy uses $`\log(h/m)\le T^2`$ and polynomial-in-$`T`$ bounds on the logarithms of the remaining factors. It places no upper bound on $`m`$. In regrouping $`D_i`$ divides $`a_i`$, so the optimizing group move is allowed at $`H_*=N^2`$.

This gives the contradiction of the last chapter. It remains to handle

```math
\log n\le T^{130}. \tag{3}
```

## 5. Coordinates in the remaining range

Give each group the mass $`\nu(I)=m_I/N`$, using the disjoint union of all three roles. Divide edge weights by $`N^2`$ and use an edge of the three corresponding groups for every original triple. Pair sums are at most the products of the two masses. Repeatedly discard vertices of incident weight less than $`\delta\nu(I)`$ for $`\delta=B^{-9}`$. This costs at most $`3\delta`$, leaving at least $`B^{-8}`$ weight. The surviving number of groups is at most $`3ne^{6J}`$, with individual mass at least $`e^{-6J}/n`$. The equations on them have nonzero integral coefficients bounded by $`\exp(O(J))`$ after dividing by one coefficient and clearing the two denominators using (2).

Apply the [random anchor lemma](sample.md) to the surviving groups. Its $`L`$ is at most $`T^{131}`$ by (3). Thus there are integral vectors $`X_I`$ and integers $`Q_I>0`$ and a rational linear functional $`f`$ with

```math
\begin{aligned}
  f(X_I/Q_I)&=u_I,&
  \dim X_I&\le T^{270},&
  \log(\|X_I\|_\infty+Q_I)&\le T^{550},\\
  V_i&=\frac{d_i X_{I_i}}{b_i Q_{I_i}},&
  f(V_i)&=y_i,&\sum_i a_i V_i&=0.
\end{aligned} \tag{4}
```

On each participating pair the two $`X_I`$ have a nonzero minor. Otherwise use any common nonzero coordinate in the ratio of the corresponding $`y_i`$. The logarithm of its height is $`O(T^{550}+\log N)`$ by (2),(4), below $`(\log N)^{600}`$, contradicting (1).

## 6. Prime supports in this range

Return to the original weights. For each participating label in a role put

```math
P_i=b_i d_i Q_{I_i} |(X_{I_i})_{j(i)}|,
```

where $`j(i)`$ is the first nonzero coordinate of the group vector. Thus $`P_i`$ includes all primes where the minimum valuation $`s_i(p)`$ of the coordinates of $`V_i`$ differs from zero.

Put $`Z=\exp(T^{600})`$. In one group, all pairs $`b_i,d_i`$ for its participating labels are different, and (2) bounds the product of their ranges by $`m_i e^{13J}`$. For any $`p`$ the fraction of the original group under consideration with $`p\mid b_i`$ is therefore at most $`e^{13J}/p`$. Above $`Z`$, only $`b_i`$ can contain such a prime in $`P_i`$. Discard pairs sharing one above $`Z`$, at cost $`O(N^2 e^{26J}/Z)`$ by the pair bound. We may require

```math
\log (b_i)_{\le Z}\le T^{610} \tag{5}
```

using the part on primes at most $`Z`$. Indeed with $`\sigma=T^{-600}`$, the mean $`\sigma`$th power of this part on an initial integer interval is at most

```math
\prod_{p\le Z}(1-p^{-1+\sigma})^{-1}=\exp(O(\log T))
```

by expansion and the reciprocal-prime estimate. Markov in each group, even with loss $`e^{13J}`$, gives a negligible fraction. A discarded label costs at most $`N`$.

Now take $`\mathcal P`$ to contain every prime through $`T^{600}`$ and all further primes through $`Z`$ dividing $`P_i`$ for at least $`N/T^{800}`$ labels in any one role. By (4),(5) and (2) each label has at most $`T^{611}`$ primes in range, so $`|\mathcal P|\le T^{2000}`$. Delete all pairs sharing a prime outside $`\mathcal P`$. For the primes through $`Z`$ the loss is $`O(N^2 T^{-189})`$, by first fixing one label, and the larger primes have been handled.

As in [factor separation, §2](../rescaled-triples/factors.md#2-the-three-factors), put

```math
D_i=\prod_{p\notin\mathcal P}p^{(-s_i(p))_+},\qquad
U_i=\prod_{p\in\mathcal P}p^{(\min_{j\ne i}s_j(p)-s_i(p))_+},
  \qquad |a_i|=D_i U_i C_i.
```

Here $`D_i`$ is known from the individual label and $`C_i`$ is the integer of the vector bound. Outside $`\mathcal P`$ at most one label of the triple has nonzero $`s_i(p)`$ at each prime, giving the displayed equality. Also $`D_i\mid b_i Q_{I_i}`$, and above $`Z`$ its prime powers are exactly those of $`b_i`$. Thus

```math
|\log(D_i/m)|\le T^{615},\qquad
\log(h/D_i)\le T^{620}. \tag{6}
```

## 7. Small minors and entropy

At any fixed opposite pair the prime factors of $`C_i`$ outside $`\mathcal P`$ divide one fixed nonzero minor of $`d_j X_{I_j},d_k X_{I_k}`$. Indeed write $`V_l=Y_l/e_l`$ with integral numerator vector and least positive denominator. The equation of (4), tested against $`Y_j`$ and $`Y_k`$ by the indicated determinant, gives

```math
|a_i|\mid e_i\det(Y_j,Y_k)
```

by primitivity. Outside $`\mathcal P`$ the denominator $`e_i`$ agrees with $`D_i`$ prime by prime. Passing from $`Y_j,Y_k`$ to the indicated integral multiples preserves divisibility. By (4) the minor has logarithmic size at most $`T^{560}`$.

We record a consequence of the divisor bound $`1/m`$. On a family with that bound for the multiples of an integer variable, for any at most $`2T^{2000}`$ specified primes, its part on those primes exceeds $`\exp(T^{.1})`$ only on mass at most

```math
\exp\big(-T^{.1}/(2001\log T)+O(\log\log T)\big).
```

This follows by summing over divisors with Rankin parameter $`1/(2001\log T)`$ as in [factor separation, §3](../rescaled-triples/factors.md#3-bounding-the-remaining-factor), bounding the product by taking the smallest primes or splitting at $`T^{2001}`$.

Thus we may take $`C_i\le\exp(T^{.1})`$ with negligible loss, by using (3) of the congruence note on the primes from the minor together with $`\mathcal P`$. Call an original slope light at a pair if its weight is at most $`T^{-10000}`$. For each nonlight slope also impose $`U_i\le\exp(T^{.1})`$ at the opposite label using $`U_i\mid a_i`$, the fixed-slope divisor bound, and only the primes of $`\mathcal P`$. There are at most $`T^{10000}`$ nonlight slopes per pair.

Keep one common pattern of light positions, with weight at least $`N^2B^{-10}`$ for large $`T`$. Apply [the entropy lemma](../rescaled-triples/entropy.md), using $`R_i=C_i`$ and (6), with the following changes in constants.

* In its hypotheses use $`2000`$ instead of $`201`$ for the prime count exponent, $`10000`$ instead of $`500`$ for the lightness exponent and $`620`$ instead of $`50`$ for the coarse logarithmic bounds. In its §2 take $`\eta=10^{-6}`$.
* The reference sum for the opposite $`D_i`$ is at most $`1+2T^{620}`$, still costing $`O(\log T)`$ in entropy. Discard primes above $`\exp(T^{620})`$ in the entropy lemma as all $`U_i`$ are smaller by (6).
* In §5 the equal-slope error is at most $`T^{2620} B^{600}T^{-10000}`$. In §§3 and 6 the sum of $`p^{-1+\eta}`$ is $`O_\eta(T^{2000\eta})=o(T^{.1})`$. In the remaining entropy comparisons the absorption uses only that $`\eta`$ is fixed and sufficiently small, specifically $`0<\eta\le10^{-4}`$.

Consequently we have at least $`N^2 B^{-11}`$ weight with

```math
0\le\log(h/D_i)\le T^{.15} \tag{7}
```

in all roles.

## 8. Regrouping

Apply [the regrouping proof](../rescaled-triples/regrouping.md), with the following modifications. The lower bound (5) there follows from (7), since $`D_i\le h\le H_*`$. Use for each group the prime set $`\mathcal S`$ consisting of $`\mathcal P`$ and the prime divisors of the first nonzero coordinate of $`X_I`$. It has size at most $`2T^{2000}`$ by (4). Then

```math
b_i/(b_i)_{\mathcal S}\mid D_i
```

by the valuation of that coordinate in $`V_i`$ and coprimality with $`d_i`$.

For the proof of (8) there take $`\sigma=1/20000`$ in place of $`1/1000`$ and use $`50000`$ instead of $`2000`$ in the second bound. The Euler product is $`\exp(O(T^{.1}))`$ by summing over the smallest $`2T^{2000}`$ integers, so the same Markov bound holds. With $`P=(\log(m_i/h))_+`$ and $`E=2\cdot10^{-8}(\lfloor P\rfloor+1)+2T^{.3}`$ we thus get

```math
P\le50003(E+T^{.3}).
```

The coefficient of $`P`$ on the right remains below $`1/2`$. Thus $`P=O(T^{.3})`$ and the rest of that proof yields only $`\exp(O(T^{.3}))`$ possible adjusted slopes. This contradicts the retained $`N^2B^{-11}`$ weight and the bound $`e^{-T}m_2m_3`$ per adjusted slope at every fixed group pair. The theorem follows.
