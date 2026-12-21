# A torus inequality with an arbitrary horizontal event

[Main results and proof index](README.md)

Let $`\theta\in\mathbb T^d`$ and $`\psi\in\mathbb T^r`$ be independent uniform points, where $`\mathbb T=\mathbb R/\mathbb Z`$. Let $`F\subseteq\mathbb T^d`$ be measurable with measure $`x`$. Consider finitely many tests

```math
j_i\cdot\theta+k_i\cdot\psi\in I_i \tag{1}
```

with $`(j_i,k_i)`$ integral, $`k_i\ne0`$ and $`I_i\subseteq\mathbb T`$ measurable. Combine all proportional forms into one test on their primitive direction. Namely, for nonzero integer multiples $`m_i`$ of a primitive form use the set $`\bigcup_i\{y:m_i y\in I_i\}`$. Write $`w_L`$ for the measures of the resulting sets, indexed by the distinct directions $`L`$.

**Proposition.** Put $`S=\sum_L w_L`$, $`s=1-x+S`$ and $`b=\max(1-x,\max_L w_L,s/2)`$, taking an empty maximum of widths as zero. Then

```math
\Pr(\theta\in F,\ \text{none of (1)})\ \ge\ (1-b)_+(1-s+b)_+. \tag{2}
```

Here $`t_+=\max(t,0)`$. Neither the dimensions nor the coefficients require any bound.

## 1. Two circles

Take $`d=r=1`$. It suffices to prove the estimate when $`F`$ and the sets for the primitive directions are finite unions of intervals, by approximation in measure. Each nonzero integral form is uniform, so the error on the left is bounded by the sum of the errors for the sets. The right side is continuous in the widths.

Include the horizontal test $`\theta\in F^c`$. For each large prime $`p`$ use the grid $`(\frac1p\mathbb Z/\mathbb Z)^2`$ and restrict all tests to it. The forms become nonproportional over $`\mathbb F_p`$, since their finitely many nonzero determinants stay nonzero. The fraction of excluded values at each form tends to its width. The missed fraction on the grid tends to the probability in (2), since interval boundaries give a null set.

If the largest width is at least $`s/2`$, use the first [prime-plane estimate](../line-blocking/finite.md). In this case $`b`$ is that width. If every width is at most $`s/2`$, the second estimate tends to $`(1-s/2)_+^2`$ after normalization. The number of forms is fixed before sending $`p\to\infty`$. This proves (2).

## 2. Arbitrary dimensions

We can add unused coordinates to make $`d,r`$ positive. Approximate $`F`$ by finite unions of boxes and each primitive set by finite unions of intervals, in the original measures as above. For a positive integer $`T`$ put

```math
a=(1,T,\ldots,T^{d-1}),\qquad
c=(T^d,\ldots,T^{d+r-1}),\qquad
e=(T^{d+r},T^{2(d+r)},\ldots,T^{r(d+r)}).
```

For independent uniform $`u,v\in\mathbb T`$ use the substitution

```math
\theta=a u,\qquad \psi=c u+e v.
```

The joint law tends to independent uniform coordinates as $`T\to\infty`$. Indeed each fixed nonconstant character has a nonzero polynomial frequency in $`u`$, eventually nonzero.

At every sufficiently large $`T`$ the resulting two-variable forms have nonzero $`v`$-coefficient and are still pairwise nonproportional. For two original vectors $`(j,k),(j',k')`$ the determinant is

```math
((j,k)\cdot(a,c))(k'\cdot e)-((j',k')\cdot(a,c))(k\cdot e).
```

Every power of $`T`$ here corresponds to a unique pair of positions from $`(a,c)`$ and $`e`$. An identical zero would imply $`(j,k) k'_i=(j',k') k_i`$ for every $`i`$, contradicting nonproportionality since $`k\ne0`$. The set $`\{u:a u\in F\}`$ for our finite unions of boxes is a finite union of intervals and has measure tending to $`x`$. Apply §1 and pass to the limit at the null boundaries of the approximations. Then remove the approximations. This proves (2).

## 3. Small transverse widths

Define

```math
\Psi(x,S)=
\begin{cases}
  x(1-S),&S\le1-x,\\
  (1+x-S)_+^2/4,&S\ge1-x.
\end{cases}
```

This continuous function is nondecreasing in $`x\in[0,1]`$ and nonincreasing in $`S\ge0`$. With $`D=\max_L w_L`$, the right side of (2) is at least

```math
\Psi(x,S)-D^2/4. \tag{3}
```

Indeed for $`S\le1-x`$ the largest width is $`1-x`$ and we get exactly $`\Psi`$. Otherwise it suffices to consider $`s<2`$ and $`D>s/2`$, since the other cases are immediate. The difference from $`(1-s/2)^2`$ is then $`(D-s/2)^2\le D^2/4`$, as $`s\ge D`$. This error term is exact for $`x=1`$ and a single transverse test.

In particular one may use the upper bounds $`\sum_i |I_i|`$ for $`S`$ and $`\sum_k |\bigcup_{i:k_i=k} I_i|`$ for $`D`$. The latter bound holds because on a fixed direction no two distinct forms have the same nonzero $`k_i`$. Repeated identical forms are merged before using this observation. For $`|I_i|=2/N`$ it is often enough to bound the number of rows on each transverse direction.
