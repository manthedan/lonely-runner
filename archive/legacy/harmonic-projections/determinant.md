# Carrying the box to a large family

[Main results and proof index](README.md)

## 1. The number of pieces

Let $`A_0`$ be the subset of $`U`$ represented by the progression at (20). A maximal disjoint family of $`a-A_0`$, $`a\in A`$, has at most

```math
|A-A|/|A_0|\le X^{3i+1+o(1)}
```

members by (3). Hence $`A`$ is covered by at most $`X^{5i}`$ translates of $`A_0-A_0`$. Use twice the widths in the symmetric box of (20) for each difference. All the translated progressions here have the same generators. A factor depending only on $`r`$ is harmless in the volume bound.

Apply [propagation through the core](../strong-bands/sets.md#2-propagation-through-the-core) to this whole set $`A`$ of size at least $`N H^{-C_0}`$. This uses the original prepared family, with no restriction to $`A_0`$ when growing. We claim there results a large restriction on which all labels are each in one of at most

```math
X^{100i}\ \text{translated rational progressions per role},
  \quad\text{rank }r,\qquad
\text{volume }\le N^{1+40\beta i+20\kappa/i+o(1)}. \tag{21}
```

Here is how the referenced construction applies.

Starting with a represented set in one role, use a bounded number of rounds of extension from one old label and one fixed additional label. This grows the represented fraction by a fixed power of $`H`$ per such round. The stopping set has at least $`N H^{-o(1)}`$ labels in one role, using a two-equation solve from two old labels at most once, at the stop. The final selection takes another fixed extra label, then combines two represented labels to reach all three roles on a family of weight $`\ge N^2 H^{-o(1)}`$. These conclusions are exactly the degree and fixed-slope argument there. An extension is by an affine expression with rational coefficients of height at most $`H^{O(1)}`$, keeping the fixed extra label only in the translation.

To track the presentations, a one-label extension multiplies the number of pieces by at most $`H^{O(1)}`$. An operation with two old labels has at most the product of the two counts times $`H^{O(1)}`$ choices. Each piece uses a common scalar multiple of the initial generators, with scalar of rational height $`\le H^{O(1)}`$. In a combination of two pieces clear the denominators of the two resulting scalars for that combination alone. Keep the reciprocal of their common denominator as the new scalar and enlarge the initial digit widths by factors $`H^{O(1)}`$ to include the integer combinations of digits. This preserves the description. The number of pieces consequently grows to at most $`(X^{5i})^4 H^{O(1)}`$ up to a fixed factor, and the digit volume grows by $`N^{o(1)}`$ since $`r`$ is bounded at fixed parameters. This proves (21).

## 2. The second amplification

Use [setup §1](setup.md#1-a-fixed-preparation) at

```math
Y=N^\gamma,\qquad\gamma=200\beta i<1/2.
```

Fix one of the resulting starting pairs $`x,y`$ and one progression in (21) for the endpoint. We can keep at least $`Y^{1/2-o(1)}`$ distinct choices $`|c|`$ in (4), because the number of pieces is at most $`Y^{1/2}`$. Write $`z=L_0 j_z`$ on this piece with one fixed rational row $`L_0`$, and $`j_z`$ an integral column of length $`r+1`$ consisting of the digits and one. All square minors on the digit rows including this extra coordinate are bounded by

```math
N^{\theta+o(1)},\qquad
\theta=1+40\beta i+20\kappa/i
```

by expansion and the digit volumes. Use one row per retained equation, even when endpoints agree.

Use [the descending-degree test](../slope-path/arithmetic.md#1-common-divisors-from-a-determinant) on the matrix having rows

```math
(c^k j_z^\top)_{0\le k\le K},\qquad
(c^k b)_{0\le k<K}. \tag{22}
```

Select independent columns greedily, starting with highest $`k`$ and using the $`b`$ column first within each level where present. All entries of this matrix have polynomial height. If a $`b`$ column at level $`k`$ is skipped, clear its dependence on the higher levels by minors. The nonzero integer coefficient $`D`$ at this column is polynomial in $`N`$ in magnitude, since the number of columns is bounded at fixed parameters. Divide by $`c^k`$ on each row. This gives $`c\mid bD`$ on every row, so $`|c|/(b,c)`$ divides $`D`$. This is impossible given $`(b,c)\le N^{o(1)}`$, the divisor bound and the retained number of distinct $`|c|`$.

Otherwise form any nonzero maximal minor $`\Delta`$ of the selected columns. Replace each $`b`$ column $`c^k b`$ by $`c^k(yb+cz)`$, proceeding from low to high $`k`$. The added term $`c^{k+1}z`$ is in the rational span of higher selected columns, still unchanged, by the representation of $`z`$. Thus the determinant becomes $`y^K\Delta`$. Each new $`b`$ column has entries divisible by $`x`$ since these are integer values and $`ax+by+cz=0`$. This is why rational generators in (21) suffice. We conclude

```math
(x/(x,y))^K\mid\Delta,\qquad
|\Delta|\ge N^{K(1+\delta)-o(1)}. \tag{23}
```

## 3. Exponents

Expand the original determinant by groups of digit columns at equal $`k`$, taking the $`b`$ columns separately. Each group contributes a minor of digit rows after extracting powers of $`c`$. Bound all factors from $`b,c`$ by (4), allowing $`K+1`$ of these factors per column. The upper exponent for $`|\Delta|`$ is at most

```math
(K+1)\theta+
  (K+1)((r+1)(K+1)+K)\cdot 200\beta i+o(1).
```

By (8) and (18),

```math
\theta-1\le60\kappa,\qquad \beta i r\le400\kappa,\qquad
\kappa K^2<10^{-10}.
```

Thus the upper exponent is at most $`K+1+10^{-4}+o(1)`$, whereas $`K\delta\ge20`$ in (23). This contradiction proves [the arc lemma](arcs.md#1-statement).
