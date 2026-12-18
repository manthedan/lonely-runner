# Sampling the speeds

[Main results and proof index](README.md)

## 1. The cutoff

Use the [notation of the theorem](README.md#1-the-set-of-speeds-and-the-two-scales). Three earlier inputs will be useful.

First, the [polynomial normalization](../fixed-height/README.md) gives an almost covering sublist with maximum divided by gcd at most $`N^{C_0}`$ for an absolute $`C_0`$. In the general setting it has at least $`m`$ speeds eventually by the [one-dimensional measure bound](../torus-lines/README.md#the-direction-that-almost-covers). In the second setting this follows from [the retained mass bound](../scale-mass/README.md), since the progression hypothesis passes to sublists. In particular $`B,G`$ exist and

```math
2m-N\le B/G\le N^{C_0}. \tag{1}
```

For the lower bound, at least $`2m-N`$ of the first $`m`$ speeds are positive multiples of $`G`$.

Second, the lcm of all divisors occurring at least $`m`$ times is a bounded integer multiple of $`G`$. This follows from [divisor tightness](../tight-divisor/README.md#2-a-bounded-ratio) in the first setting and [the stronger quantile comparison](../near-half/simultaneous.md#3-bounded-ratios) in the second.

Third, take the [return theorem](../period-grid/README.md#1-the-two-integers-and-the-grid) with failure allowance $`(\beta-\epsilon/2)N`$, using its second case when $`\beta=0.50023`$. In that case its actual allowance is at least this large. Let $`\eta>0`$ be its required bound on avoidance, decreased if necessary. The additional progression hypothesis in its second case holds eventually on every sublist of $`V`$.

There exists a fixed integer $`D`$ for which

```math
W=\{v\in V:q\mid v,\ v\le DB\},\qquad q=G/\gcd(G,D)
```

has $`p_N(W)\le\eta`$ and $`|W|\ge m`$ eventually. This is the cutoff argument of [the return theorem](../period-grid/grid.md). Indeed otherwise we could take a sequence of failures with $`D=i!`$ and $`i\to\infty`$. The simultaneous cutoff with size multiplier $`i!`$ and divisor loss $`i!`$ makes $`W`$ an almost cover. Use [the general cutoff](../tight-divisor/README.md#1-any-divergent-bound-on-the-loss) or [the progression-free cutoff](../near-half/simultaneous.md#2-all-divisors), since at most $`N-m`$ speeds exceed $`B`$ and at most $`N-m`$ fail divisibility by $`G`$. The preceding lower bounds on cardinality give $`|W|\ge m`$, a contradiction. These choices are uniform over sequences by the same argument, imposing the additional progression condition up to any fixed length factor along a diagonal sequence in the second case.

Apply the return theorem to $`W`$, with its own $`m`$th smallest speed and largest divisor of at least $`m`$ speeds. That speed is at least $`B`$, and that divisor divides a bounded fixed integer times $`G`$, by the second input. Thus for a fixed sufficiently divisible integer $`K`$ and $`X=\lceil N(\log N)^K\rceil`$ we have, simultaneously for $`0\le\rho\le1/X`$,

```math
\begin{aligned}
  \#\{v\in W:\|v\theta\|>\rho\}\le(\beta-\epsilon/2)N
    \quad\Longrightarrow\quad
    B\operatorname{dist}\big(\theta,(KG)^{-1}\mathbb Z\big)\le K\rho.
\end{aligned} \tag{2}
```

Indeed the earlier grid is contained in this grid by taking $`K`$ divisible by its fixed multiplier times the factorial of a bound for the divisor ratio.

## 2. A sample for all small tolerances

Take $`U`$ as in the theorem, deleting at most $`(\beta-\epsilon)N`$ speeds from $`W`$. We have $`|U|\gg N`$. For $`r\ge A\log N`$ with $`A`$ large enough and $`r\le|U|`$, we will choose $`S\subseteq U`$ of size $`r`$ with $`\gcd S=\gcd U`$ and

```math
\begin{aligned}
  \#\{v\in S:\|v\theta\|>\rho\}\le\gamma r
    \quad\Longrightarrow\quad
    B\operatorname{dist}\big(\theta,(KG)^{-1}\mathbb Z\big)\le K\rho
\end{aligned} \tag{3}
```

for all real $`\theta`$ and $`0\le\rho\le1/X`$, with $`\gamma=\epsilon/16`$.

Consider the subsets of $`U`$ of the form $`\{v\in U:\|v\theta\|>\rho\}`$. There are only polynomially many such subsets. In fact $`v/q\le D^2 B/G\ll N^{C_0}`$ by (1), and the tests only use $`t=q\theta\bmod1`$. In $`0\le t\le1`$, $`0\le\rho\le1/X`$ their boundaries lie on $`O(N^{C_0+1})`$ lines of the form $`(v/q)t=j\pm\rho`$ with $`j`$ integral. The number of cells, edges and vertices in an arrangement of $`k`$ lines is $`O((k+1)^2)`$ by inserting them sequentially. Include the boundary of the rectangle.

Reserve $`l_0=\lceil\log_2(KD)\rceil`$ places, and choose $`s=r-l_0\ge r/2`$ distinct speeds uniformly from $`U`$. For a fixed subset of size at least $`\epsilon N/2`$, let $`Y`$ be its intersection size with this sample. Then

```math
\mathbb E 2^{-Y}\le(1-\epsilon/4)^s.
```

Indeed expand $`2^{-s}`$ times the product of one plus the indicator of avoiding the subset in each position. The probability of avoidance in any $`j`$ prescribed positions is at most $`(1-\epsilon/2)^j`$ by sampling without replacement. Markov's inequality gives

```math
\Pr(Y\le\epsilon s/8)\le e^{-\epsilon s/8}.
```

This is small enough to take the union bound over all the subsets above, choosing $`A`$ sufficiently large.

Fix a successful sample $`S_0`$. If at most $`\gamma r\le\epsilon s/8`$ of it fail a return test, fewer than $`\epsilon N/2`$ labels of $`U`$ fail it. Thus (2) applies, even after restoring all deleted labels of $`W`$. Take $`\rho=0`$ and $`\theta=1/\gcd S_0`$ to get

```math
q\mid\gcd S_0,\qquad \gcd S_0\mid K G.
```

As long as the current gcd exceeds $`d=\gcd U`$, add a label of $`U`$ which decreases it. Each decrease is by a factor at least two, so at most $`l_0`$ additions suffice since $`K G/q\le KD`$. Fill any unused places arbitrarily from $`U`$ without repetition. The resulting $`S`$ has gcd $`d`$ and satisfies (3), since its failures include those of $`S_0`$.

Finally use $`\rho=1/X`$, $`\theta=2K/(XB)`$. By (1), the nearest grid point in (3) is zero. Hence more than $`\gamma r`$ speeds in $`S`$ have $`\|v\theta\|>\rho`$, which requires $`v>B/(2K)`$. Since every speed in $`S`$ is at most $`D B`$, we obtain

```math
\sum_{v\in S} v\asymp r B,\qquad
\sum_{v\in S} v^2\asymp r B^2. \tag{4}
```
