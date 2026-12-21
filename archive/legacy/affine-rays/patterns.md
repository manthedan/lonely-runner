# Simultaneous supplied linear forms

[Main results and proof index](README.md)

Fix the class in [the theorem](README.md#1-the-result). Let $`m,r`$ be positive integers and $`0<\eta<1/m`$. Choose $`\alpha,T`$ from the theorem. Let $`L_1,\ldots,L_m`$ be nonzero integer rows of length $`r`$ acting on $`r`$ horizontal indices, with each coefficient multiplying the whole index. Let $`a_{i,N}\in\mathbb Z^d`$ be translations satisfying $`|P a_{i,N}|\le\alpha/2`$.

Take any bounded Jordan measurable set $`U\subset(\mathbb R^d)^r`$ of positive volume on which $`|L_i x|<\alpha/2`$ for every $`i`$. Take any fixed residue class $`c\bmod q`$ of the $`r`$ indices. Then at least

```math
(1-m\eta-o(1))\, |U| N^r/q^{dr}
```

tuples $`\mathbf j=(j_1,\ldots,j_r)`$ in that class with $`(Pj_1,\ldots,Pj_r)\in U`$ have all the properties

```math
A_N(L_i\mathbf j+a_{i,N})=1,\qquad 1\le i\le m.
```

For fixed rows, $`U,q`$, the error is uniform over the translations. The choice of $`\alpha,T`$ depends on $`\eta`$ and the original sequence. In particular one can choose integer rows or fixed congruences after seeing $`T`$.

To verify the count, pass to a subsequence so the translations converge in real and finite coordinates. Fix one row and give each tuple mass $`N^{-r}`$. The ordinary data of the tuples converge to product real and integral Haar measure restricted by $`U`$ and the residue class, by the shrinking fundamental cells on every fixed residue level. Push this measure forward by the row and the translation. Its limit has a density with respect to real and integral Haar measure on a single index, supported in the ball of radius $`\alpha`$ up to its null boundary. We detail why the failure fraction applies to these moving images, since weak convergence of their unweighted measures alone would not suffice.

Choose a nonzero row entry $`a`$, and partition the region into products of boxes in the $`r`$ variables, with arbitrarily small total volume in the boxes meeting its boundary. On an interior product, fix all indices except the one with coefficient $`a`$. The remaining single-index box is sent bijectively onto the integral indices in a moving real box, with one residue class modulo $`|a|q`$. Along any further subsequence these translations of the box have a convergent subsequence and the residue class can be fixed. The count changes by $`o(N)`$ on replacing the moving box by its limit, by the shrinking mesh and the null boundary. On that limiting box the fraction of failures is at most $`\eta`$ in upper limit by the density assertion of the theorem. It makes no difference if the box meets the boundary sphere. This bound is uniform in the fixed indices and admissible translations by the subsequence argument. Sum, discard the boundary boxes at arbitrarily small total cost and use the union bound over the $`m`$ rows. This proves the assertion.

Pigeonholing over the $`(2T)^m`$ possible choices gives one fixed vector of signed multipliers for at least

```math
(1-m\eta-o(1))\,|U| N^r/\big(q^{dr}(2T)^m\big)
```

tuples at each $`N`$. If the rows have rank $`r`$, these yield that many distinct ordered tuples of speeds. Indeed equality of the speeds at a fixed multiplier vector gives equality of the corresponding indices, by injectivity on each fixed enlargement, and the row map is then injective. If each pair of rows is linearly independent, the tuples with any repeated speed number $`O(N^{r-1})`$. For each pair and fixed multipliers an equality forces a nonzero integer linear equation on the indices by the same injectivity, leaving at most one choice of one index given the others.

For example, one can prescribe primes $`p_i>T`$ and take $`L_i=p_i L`$ for one nonzero row $`L`$, with zero translations. Use a small enough $`U`$ for these rows. For each successful tuple put $`z=bL\mathbf j`$, which is nonzero by success. The supplied speeds $`v_i`$ satisfy

```math
\nu_{p_i}(v_i)=\nu_{p_i}(z)+1,\qquad
\nu_{p_i}(v_j)=\nu_{p_i}(z)\quad(j\ne i)
```

when the primes are distinct. This conclusion is unaffected by $`N`$-dependent common prime divisors.
