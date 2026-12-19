# A restriction on the mass of short pair relations

[Main results and proof index](README.md)

## 1. The alternative

Let $`V`$ be at most $`N`$ distinct positive integers of polynomial height. Suppose

```math
p_N(V)=\Pr_t(\|vt\|>1/N\text{ for every }v\in V)\longrightarrow0
```

for uniform time modulo one. Continue to use $`H(v,w)=\max(v,w)/\gcd(v,w)`$. The statements also apply when polynomial height holds after dividing by a common factor, since this preserves both the measure and the pair heights, and a grid lifts to one of the same length.

**Theorem.** Suppose every grid $`g[1,N^{1+o(1)}]`$ contains $`o(N)`$ labels. Then

```math
\limsup_{N\to\infty}\frac1{N^2}
\#\{(v,w)\in V^2:H(v,w)\le N^{1+o(1)}\}
\ \le\ t_*^2/2 < 0.295, \tag{1}
```

for any choice of the threshold, where $`t_*\in(2/3,1)`$ solves

```math
2(1-t_*)=\exp(-t_*).
```

Moreover on a further subsequence of every subsequence there are sublists $`W\subset V`$ with $`|W|\ge .079N`$ eventually and

```math
\#\{(v,w)\in W^2:H(v,w)\le N^{1+o(1)}\}=o(N^2) \tag{2}
```

for every such threshold, with the same $`W`$. These conclusions impose an upper bound on clustering when there is no single short grid capturing a positive fraction. They do not show that every almost cover has such a grid.

## 2. A bound keeping track of each part

Use [the extraction](close.md#3-extracting-the-parts-with-short-relations) on $`V`$, writing $`A_i`$ for the parts, $`R_k`$ for the remainder after $`k`$ steps and $`s_i=\lim |A_i|/N`$. Put $`s=\sum_i s_i`$. For each part elect the smallest speed at every center within that part, writing $`m_i`$ for the limiting mean of the number of winning hits, passing to subsequences. Thus $`0\le m_i\le2s_i`$. Put $`m=\sum_i m_i`$.

The [joint Poisson law](shifts.md#4-several-rational-scales) applies to any fixed number of these parts, since (3) of [the extraction](close.md#3-extracting-the-parts-with-short-relations) and the grid hypothesis give both denominator conditions. In particular the probability that all the first $`k`$ parts miss tends to $`\exp(-\sum_{j\le k}m_j)`$. With the empty family use probability one.

Let $`Y_k`$ be the count elected within $`R_k`$, and $`F_i`$ the indicator of missing part $`A_i`$. For every fixed $`i\le k`$ the [outside first moment](close.md#5-an-outside-first-moment) gives

```math
\mathbb E F_i Y_k=e^{-m_i}\mathbb E Y_k+o(1). \tag{3}
```

Indeed use (4) of [the extraction](close.md#3-extracting-the-parts-with-short-relations) and $`R_k\subseteq R_i`$ to discard at most an arbitrarily small fraction of $`N`$ labels from $`R_k`$ at a time. Apply the first moment estimate at the resulting fixed positive exponent. Each omitted label costs at most $`2/N`$ in either expectation.

When all the first $`k`$ parts miss, $`Y_k\ge1`$ except on a set of measure $`o(1)`$. Bounding $`\mathbb E Y_k`$ by $`2|R_k|/N`$ and letting $`k`$ increase, or using the final step for a finite extraction, gives

```math
2(1-s)\ge e^{-m}\ge e^{-2s},\qquad
2(1-s)\ge e^{-(m-m_i)}\ge e^{-2(s-s_i)}
  \quad\text{for every }i. \tag{4}
```

The first inequality also holds with $`2\lim |V|/N-2s`$ on the left whenever the limit exists, and likewise for the second. All the bounds remain valid when some means vanish.

## 3. Optimizing the inequalities

The function $`2(1-s)-e^{-2s}`$ decreases strictly for $`s>0`$ and is negative at $`s=.921`$. Therefore $`s<.921`$ and the final remainder has limiting size relative to $`N`$ at least $`e^{-2s}/2>.079`$. For infinitely many parts take $`W=R_{k_N}`$ with $`k_N\to\infty`$ so slowly that its normalized size tends to $`\lim |V|/N-s`$. For each fixed $`j`$ it is eventually contained in $`R_j`$, so (2) follows from the last bound of [the extraction](close.md#3-extracting-the-parts-with-short-relations). This argument first takes a subsequence with $`|V|/N`$ convergent.

It remains to bound $`\sum_i s_i^2`$. For $`s\le1/2`$ this is at most $`1/4`$. Otherwise put

```math
f(s)=-\tfrac12\log(2-2s),\qquad a(s)=s-f(s).
```

Every $`s_i`$ is at most $`a(s)`$ by (4). On $`[1/2,t_*]`$, $`a(s)\ge s/2`$, so

```math
\sum_i s_i^2\le a(s)^2+f(s)^2.
```

Indeed if the largest summand before squaring exceeds $`s/2`$, bound the other squares by the square of the remaining mass. Otherwise use $`s^2/2`$. The derivative of the displayed upper bound is

```math
\frac{s}{1-s}\big(1-2s-\log(2-2s)\big)\ge0.
```

For $`s\ge t_*`$ use $`\sum_i s_i^2\le s a(s)`$, whose derivative is at most $`s(3/2-1/(2-2s))<0`$ since $`a(s)\le s/2`$ and $`t_*>2/3`$. The bounds agree at $`t_*`$. This proves (1) by extracting from any proposed failure. For the numerical statements, $`2(1-x)-e^{-x}`$ is strictly decreasing on $`[0,1]`$ and changes sign between $`2/3`$ and $`.7681`$. One may verify all exponential comparisons by the alternating Taylor bounds through orders 15 and 16.
