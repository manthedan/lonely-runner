# A reciprocal-height bound after rational dilations

[Main results and proof index](README.md)

Fix an integer $`k\ge3`$ and put

```math
q=\frac{k}{k-1},\qquad
\delta=\frac{1}{100k^2}.
```

All sums and sequence norms below use counting measure on $`G_+=\mathbb Q_{>0}`$ or its powers. For $`x=(x_1,\ldots,x_k)\in G_+^k`$ let $`H(x)`$ be the maximum entry of the unique primitive positive integer tuple proportional to $`x`$. For $`s=a/b\in G_+`$ in lowest terms put $`D(s)=ab`$. Fix $`C\ge1`$ and set

```math
A(s)=C^{\omega(D(s))}D(s)^{-1+\delta},\qquad
(\mathcal A h)(x)=\sum_{s\in G_+} A(s)h(sx),
```

where $`\omega(n)`$ is the number of distinct prime factors of $`n`$.

**Lemma.** For nonnegative $`h_i`$ on $`G_+`$,

```math
\sum_{x\in G_+^k} \frac{\prod_i(\mathcal A h_i)(x_i)}{H(x)}
  \ll_{k,C}\prod_i\|h_i\|_q. \tag{6}
```

The coefficients $`A(s)`$ need not be summable. The height condition will let us use their stronger decay away from $`D(s)=1`$.

## 1. Counting rows

Take a finite nonempty set $`S\subset G_+`$ of size $`n`$ and $`M\ge1`$ real. Write

```math
R_S(t)=\#\{1\le j\le M:tj\in S,\ j\in\mathbb Z\}.
```

By [the incidence estimate](../gcd-triples/README.md#2-an-incidence-estimate),

```math
\|R_S\|_{9/4}\ll(nM)^{1/2}.
```

Indeed by scaling $`S`$ by a positive integer we can make all finitely many nonempty row parameters $`t`$ integral as well as the set itself. The trivial bound $`\|R_S\|_\infty\le\min(n,M)`$ therefore gives

```math
\|R_S\|_{5/2}\ll (nM)^{9/20}\min(n,M)^{1/10}.
\tag{7}
```

For a nonnegative coefficient sequence $`a(s)`$ let $`\mathcal A_a`$ use $`a`$ in place of $`A`$. The row sums of $`\mathcal A_a1_S`$ satisfy

```math
\left\|\sum_{j\le M}(\mathcal A_a1_S)(jt)\right\|_{\ell^k_t}
  =\|\mathcal A_a R_S\|_k
  \le\|\mathcal A_a R_S\|_3
  \le\|a\|_{15/14}\|R_S\|_{5/2}. \tag{8}
```

The sums over $`j`$ here and below start at one. The last step is Young's inequality on the multiplicative group, since $`14/15+2/5=1+1/3`$.

In particular $`\|A\|_{15/14}\ll_{k,C}1`$. More precisely for $`D_0\ge1`$,

```math
\|A1_{\{D>D_0\}}\|_{15/14}\ll_{k,C}D_0^{-1/30},\qquad
\|A1_{\{D\le D_0\}}\|_1\ll_{k,C}D_0^{2\delta}. \tag{9}
```

Indeed $`D^{1/30}A`$ is in $`\ell^{15/14}`$ and $`D^{-2\delta}A`$ in $`\ell^1`$, using $`(1-\delta-1/30)15/14>1`$.
 In each resulting sum over coprime numerator and denominator the Euler factor at $`p`$ is $`1+O_{k,C}(p^{-1-\epsilon_k})`$ for some $`\epsilon_k>0`$.

## 2. Height cutoffs on sets of unequal sizes

Use sets $`S_i`$ of sizes $`n_i>0`$ and put

```math
m=(\prod_i n_i)^{1/k},\qquad n_*=\max_i n_i,\qquad R=M/m.
```

For $`0\le a_i\le A`$ define

```math
Q_M(a_1,\ldots,a_k)=
  \sum_{H(x)\le M}\prod_i (\mathcal A_{a_i}1_{S_i})(x_i).
```

Every tuple in this sum has a representation $`x_i=t j_i`$ with $`t\in G_+`$ and $`1\le j_i\le M`$ integral. Count all representations, sum first over the $`j_i`$ and use Hölder in $`t`$ followed by (7) and (8). This gives

```math
\frac{Q_M(a_1,\ldots,a_k)}{M m^{k-1}}
  \ll_k R^{9k/20-1}
\prod_i\left(\|a_i\|_{15/14}\min(1,M/n_i)^{1/10}\right).
\tag{10}
```

For $`R\le1`$ the right side is $`O_{k,C}(R^{7/20}(m/n_*)^{1/10})`$.

Suppose next $`R>1`$. Put $`D_0=R^{20k}`$ and take $`a_i=A`$ throughout. The terms with some dilation satisfying $`D>D_0`$ are bounded using (10) and (9), after restriction in that position. In the normalization of (10) their cost is

```math
\ll_{k,C} R^{9k/20-1-20k/30}\le R^{-1}
```

up to the indicated constant. For the others drop the height restriction in $`Q_M`$. For each fixed choice of dilations the unrestricted count is $`m^k`$, by the bijection on $`G_+`$ in each coordinate. Hence in the same normalization their cost is

```math
\ll_{k,C} R^{-1}D_0^{2k\delta}=R^{-3/5}.
```

Meanwhile (10) also gives $`O_{k,C}(R^{9k/20-1+1/10}(m/n_*)^{1/10})`$ for the full normalized count. Give this last bound weight $`1/(2k)`$ in a geometric mean with the $`R^{-3/5}`$ bound. We get

```math
\frac{Q_M(A,\ldots,A)}{M m^{k-1}}
  \ll_{k,C} R^{-3/8}(m/n_*)^{1/(20k)}
  \qquad (R>1).
```

Summation on dyadic upper cutoffs $`M=1,2,4,\ldots`$, using $`1/H\le2/M`$ for $`M/2<H\le M`$, now gives

```math
\sum_{x\in G_+^k}\frac{\prod_i(\mathcal A1_{S_i})(x_i)}{H(x)}
  \ll_{k,C} m^{k-1}(m/n_*)^{1/(20k)}. \tag{11}
```

## 3. Passing to arbitrary functions

We recall [the rank block argument](../gcd-triples/README.md#4-passing-to-weights). It suffices to take finite supports by monotone convergence. Order the entries $`h_i^*`$ by decreasing size, padded by zero, and split the inputs into blocks of ranks $`2^j`$ through $`2^{j+1}-1`$, $`j\ge0`$. Write $`b_{i,j}=2^{j/q}h_i^*(2^j)`$. The $`\ell^q`$ norm of $`b_i`$ is at most $`3^{1/q}\|h_i\|_q`$ by using the block preceding each rank $`2^j`$ for $`j\ge1`$.

Expanding the blocks and using (11), we bound the left side of (6) up to constants by

```math
\sum_{j_1,\ldots,j_k\ge0}
2^{-(\max_i j_i-\min_i j_i)/(20k^2)}\prod_i b_{i,j_i}.
```

Indeed $`m^{k-1}=\prod_i n_i^{1/q}`$ and $`m/n_*\le2^{-(\max_i j_i-\min_i j_i)/k}`$. Fix the differences from the smallest block index. Hölder in this smallest index bounds the sum of products by $`\prod_i\|b_i\|_k\le\prod_i\|b_i\|_q`$. There are at most $`(h+1)^k`$ choices of differences with maximum $`h`$, so the exponential factor suffices. This proves (6).
