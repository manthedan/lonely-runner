# Elementary reductions

[Main results and proof index](README.md)

Let $`p`$ be an odd prime, and suppose $`4p-2`$ indexed terms $`(x_i,c_i)\in\mathbb F_p^3\oplus C_2`$ have no nonempty zero sum. A projected zero is a nonempty subset whose $`x_i`$ sum to zero. We use the following observations throughout.

## 1. Length, lines and planes

An indicator that vanishes on all nonempty subsets of $`n`$ positions and has value one at the empty set has Boolean degree $`n`$ over any field. Indeed summing with signs $`(-1)^{|I|}`$ kills every monomial omitting an indicator variable. In $`\mathbb F_p^r`$ the indicator of a vanishing projection with coordinates $`z_j`$ is $`\prod_j(1-z_j^{p-1})`$ of degree at most $`r(p-1)`$. In particular $`r(p-1)+1`$ terms suffice for a nonempty projected zero.

Every projected zero has odd mark. Two cannot be disjoint, so every projected zero is minimal and has length at most $`3p-2`$. Its complement is zero-sum-free in projection and has at most $`3p-3`$ positions. This gives the interval $`[p+1,3p-2]`$. After adjoining minus the total including its mark, these conclusions on mark and length still hold for all nonempty proper projected zeros by taking complements.

In the original list, a line through zero contains at most $`p-1`$ positions, since $`p`$ terms there would have a projected zero. In a plane through zero every projected zero has length at most $`2p-1`$ by minimality. Hence **the plane contains at most $`3p-3`$ positions**. Otherwise applying the indicator bound to its two coordinates and the length gives a projected zero whose length is divisible by $`p`$, impossible in $`[p+1,2p-1]`$.

## 2. Cancellation along mixed rows

Here is the special case of the [mixed-order flag lemma](../fixed-cofactor/sparse-marks.md) used here. Its proof uses the padding method of [Gao, Geroldinger, Wang and Zeng, §5.1](https://arxiv.org/pdf/2611.24775v5#page=18). Allow the group to be written as $`K\oplus\mathbb F_p^r`$, where $`K`$ has independent cyclic generators $`g_1,\ldots,g_j`$ of orders $`n_i\in\{p,2p\}`$. Suppose the list length is

```math
1+\sum_i(n_i-1)+r(p-1).
```

Use the positions in $`K`$ lying in $`g_i+\langle g_1,\ldots,g_{i-1}\rangle`$ for row $`i`$. Cap each row size at $`n_i-1`$, writing its deficit as $`d_i\ge0`$. If $`D=\sum_i d_i<p`$ there is a nonempty zero sum.

Indeed on the first $`i`$ cyclic factors construct a polynomial $`P_i(z)`$ in the coordinates of the state $`z`$ reduced modulo $`p`$, of degree at most $`\sum_{\ell\le i}d_\ell`$, with $`P_i(0)=1`$. Whenever its value is nonzero, some subset of the retained rows sums to $`-z`$. Start with $`P_0=1`$. Add $`d_i`$ artificial copies of $`g_i`$ to row $`i`$. Write $`y_s`$ for each slot's lower coordinates and $`A`$ for the artificial slots. Let $`k\in[0,n_i-1]`$ be the representative of $`-z_i`$ modulo $`n_i`$. Average

```math
\prod_{s\in A}(1-X_s)\,
P_{i-1}\left(z_{<i}+\sum_s X_s y_s\right)
```

over all Boolean vectors $`X`$ of weight $`k`$ on the padded row.

This average exists in the field, since all binomial coefficients of orders $`p-1,2p-1`$ are units by

```math
(1+z)^{p-1}=\sum_{j=0}^{p-1}(-z)^j,\qquad
(1+z)^{2p-1}=(1+z^p)(1+z)^{p-1}\quad\text{in }\mathbb F_p[z].
```

A squarefree monomial in $`t`$ slot variables averages to $`\binom{k}{t}/\binom{n_i-1}{t}`$. Here $`t\le D<p`$, so this is a polynomial of degree at most $`t`$ in $`-z_i\bmod p`$. Thus the average gives the required degree bound. At zero only the empty choice occurs. A nonzero average supplies a choice avoiding the artificial slots with nonzero lower polynomial, and induction finishes the correction.

Evaluate $`P_j`$ on the $`K`$ component of each subset sum of the $`1+D+r(p-1)`$ remaining positions. Multiply by the indicator of a vanishing $`\mathbb F_p^r`$ component. The resulting degree is strictly below the number of variables, and the value at the empty set is one. Some nonempty subset has nonzero value. Correct it using the retained stocks.

## 3. Cyclic concentration

For nonempty $`A,B\subseteq\mathbb F_p`$, the Cauchy–Davenport inequality gives $`|A+B|\ge\min(p,|A|+|B|-1)`$. If $`|A|+|B|>p`$, every translate of $`-B`$ meets $`A`$. Otherwise, if $`S`$ of size $`|A|+|B|-2`$ contains $`A+B`$, the polynomial $`\prod_{s\in S}(X+Y-s)`$ vanishes on $`A\times B`$. Its coefficient at $`X^{|A|-1}Y^{|B|-1}`$ is a nonzero binomial. Reducing modulo the two monic vanishing polynomials of $`A`$ and $`B`$ leaves this coefficient unchanged by the total degree bound, yet gives zero by interpolation, a contradiction.

A zero-sum-free list of $`n=p-o(p)`$ residues has one value occurring $`p-o(p)`$ times. Omit one term and take a maximal disjoint matching of unequal pairs among the rest. Each such pair has four subset sums, since neither entry is zero and the entries cannot be opposites. Each unpaired singleton gives two. If there are $`q`$ pairs, repeated Cauchy–Davenport gives at least $`\min(p,n+q)`$ subset sums. They miss the negative of the omitted term. Hence $`q=o(p)`$ and the unmatched terms all agree.
