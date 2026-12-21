# Removing actual scores with short normals

[Main results and proof index](README.md)

## 1. Individual record weights

Use the hypotheses of Theorem 5. Write $`w=v/G`$ for the primitive label triple, $`\|w\|_\infty=D_0`$. Choose the sign of the normal by $`m_1>0`$. It is unique since two independent normals of height $`\asymp_*H`$ would have cross product a nonzero integral multiple of $`w`$, whereas $`H^2=o(D_0)`$ by a power. Furthermore $`m\cdot n=0`$ since its absolute value is $`\lesssim H/N=o(1)`$. Thus

```math
w\times n=l m,\qquad
0<|l|\lesssim D_0/(N H). \tag{22}
```

Indeed this cross product is nonzero by the pair assumption and bounded in maximum norm by $`2 K D_0/N`$ by the simultaneous hits.

Give each record $`(v,m)`$ weight $`W(v,m)`$ equal to $`N^2`$ times its expected score. For any fixed $`l`$ the possible $`n`$ in (22) form at most one class modulo $`\mathbb Z w`$ because $`w`$ is primitive. The probability of a hit in that class is $`O_K(1/(N D_0))`$ by the largest coordinate at uniform time $`G t\bmod1`$. The cap bounds each score by $`K`$. Hence

```math
W(v,m)\lesssim 1/H. \tag{23}
```

The argument only used necessary conditions for hits, so the scores themselves need not descend under this change of time.

Suppose the assertion fails, giving a sequence of total weight $`\gtrsim N^2`$. By [Raw Normals (2)](../raw-normals/README.md#1-a-raw-count) there are $`\lesssim N^2 H`$ possible records. In view of (23) we can retain $`\gtrsim N^2 H`$ records each of weight $`\gtrsim1/H`$, by discarding weights below half the total divided by the count. Take dyadic ranges of the three coefficient sizes retaining this count up to subpowers and pass to limits of exponents. By [Lemma 4](unequal.md#1-the-count) all three exponents must equal $`\alpha`$ since $`2\alpha<1`$.

## 2. One capped pair

Use [Theorem 3](location.md) to put $`\gtrsim N^2 H`$ of the retained records on one progression (2). These records still have total weight $`\gtrsim N^2`$. Use the step gcd $`g=(a,b)`$, which divides every label of every captured record, and in particular divides its $`G`$.

Fix a pair $`x,y`$ among these records. Their vectors of coordinates in the progression are unique and independent, with nonzero determinant $`\Delta`$ of size $`\lesssim N`$. By Theorem 3 the primitive coefficient triple satisfies both coordinate equations. It is therefore, up to sign, the primitive part of the cross product of those two rows of coordinates, so

```math
m_3\mid \Delta.
```

Only subpower many $`m_3`$ are possible at this pair, all of magnitude $`\asymp_* H`$.

Put $`d=(x,y)/g`$ and

```math
r=\frac{x n_2-y n_1}{(x,y)}\ne0.
```

The third component of (22) gives $`m_3\mid ((x,y)/G)r`$. Since $`(x,y)/G`$ divides $`d`$, we get

```math
\frac{|m_3|}{(m_3,d)}\mid r. \tag{24}
```

This divisibility test involves only the pair and one of its subpower many choices of $`m_3`$.

For any positive integer $`s`$, the probability of pair hits with $`r\ne0`$ and $`s\mid r`$ is $`O_K(1/(sN^2))`$. Indeed put $`L=\max(x,y)/(x,y)`$. We have $`|r|\le 2 K L/N`$ and each fixed $`r`$ permits at most one numerator class up to translation by integer multiples of the vector with entries $`x/(x,y),y/(x,y)`$, with probability $`O_K(1/(N L))`$ as in §1.

Use the cap at $`x,y`$ and sum (24) over the possible $`m_3`$. All records in the progression together contribute weight

```math
\lesssim \min(1,d/H)
```

at this pair.

## 3. Counting the possible partners

For fixed $`x`$, the integer $`d`$ is a divisor of $`x/g`$, so has subpower many choices. For each such $`d`$ with any captured pair, consider the lattice

```math
d\mid (a/g)j+(b/g)k.
```

Its index is $`d`$ since the two coefficients are coprime. The coordinate box contains two independent points of this lattice by the captured pair. Thus the number of lattice points in the box is $`\lesssim N/d`$ by the triangulation bound of [Grids §2](grids.md#2-a-grid-in-any-one-role). This bounds the number of possible $`y`$ for the given $`x,d`$.

Summing over $`d`$ and $`x`$ gives total weight at most

```math
\lesssim N \max_d \frac N d\min(1,d/H)
  \le N^2/H
```

up to subpower factors. This contradicts the retained weight and proves Theorem 5. A single pair cap suffices throughout, including when the opposite coefficient was initially the smallest.
