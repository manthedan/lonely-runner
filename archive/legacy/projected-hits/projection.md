# Projecting the intervals

[Main results and proof index](README.md)

Use the notation of [the main theorem](README.md). All interval indicators on a circle are periodized, counting multiplicities of lifts.

## 1. The projected numerator

Write $`b=\gcd(v,G)`$, $`v=ba`$, $`G=bd`$, so $`\gcd(a,d)=1`$. At $`t=(x+j)/G`$, let $`m=dn-aj`$. Then

```math
N(vt-n)=\frac{Na}{d}(x-m/a).
```

For fixed $`m`$ the congruence $`aj\equiv-m\bmod d`$ cuts out one residue class modulo $`d`$. There are $`b`$ choices modulo $`G`$. As $`j`$ runs over them, $`n=(m+aj)/d`$ runs once over a residue class modulo $`a`$ inside $`\mathbb Z/v\mathbb Z`$.

The distribution of the weight and interval in this class depends only on $`\gcd(m,a)`$. Two residues modulo $`a`$ with the same gcd differ by multiplication by a unit. Such a unit lifts to a unit modulo $`v`$ by choosing unit residues also at primes dividing $`v`$ but not $`a`$. Multiplication by the lift preserves $`\gcd(n,v)`$.

Thus this speed contributes to $`\overline X`$ a sum of terms

```math
\frac1d \sum_{m\in\mathbb Z} w_{v,h}(m)
1_{\{(x-m/a)/r_v\in I_{v,h}\}},\qquad
r_v=\frac d{Na},\quad h\mid v. \tag{5}
```

Here $`h=\gcd(n,v)`$ indexes the interval choices. The coefficients are the averages, over the $`b`$ lifts, of $`c_v(n)1_{\{\gcd(n,v)=h\}}`$. They depend only on $`\gcd(m,a)`$, are nonnegative and sum over $`h`$ to at most one.

At a reduced fraction $`z`$ of denominator $`q`$, all rows of the same $`d`$ that contribute have $`az=m\in\mathbb Z`$ and $`\gcd(q,d)=1`$. The congruence for their lifts is the **same** for every such row, namely

```math
qj\equiv-qz\bmod d.
```

Indeed $`a/q`$ is a unit modulo $`d`$. For a solution $`j`$, the original centers are all $`(z+j)/G`$. Their total weight is at most one by hypothesis. Averaging proves that the total weight of (5) at $`z`$ from the rows of this $`d`$ is at most $`1/d`$. It is here that we use the restriction at coincident centers.

The total mean when every test in (5) is enlarged to $`[-R,R]`$ is at most $`2R`$. This follows by summing over the original labels before projection. In particular, summing their weights times their scales $`r_v`$, with every center counted once per period, gives at most one.

## 2. Three ranges

First take $`d>N^{9/8}`$. Fix $`h`$. The condition $`\gcd(m,a)=l`$ with $`l\mid a`$ can be expanded as

```math
1_{\{\gcd(m,a)=l\}}
  =\sum_{e\mid a/l}\mu(e)1_{\{le\mid m\}},
```

where $`\mu`$ denotes the Möbius function. The count of multiples of $`le`$ in the interval for $`m`$ differs from its mean by at most one except possibly at endpoints. Indeed the interval translates by $`a`$ over a period of $`x`$, and $`le\mid a`$. Thus the centered contribution, summed over $`h`$ for this label, is $`O(\tau(v)\tau(a)^2/d)`$. Since $`a\mid v`$ and $`v\le N^C`$, the divisor bound gives $`N^{o(1)}/d`$ uniformly. The total centered contribution in this range tends to zero in essential supremum.

On $`\sqrt N\le d\le N^{9/8}`$ group the terms of (5) by reduced denominator $`q\mid a`$. The weights per center are at most $`\tau(G)/\sqrt N=N^{-1/2+o(1)}`$. Also $`N^{-C-1}\le r_v\le N^{1/8}`$ and $`q r_v\le N^{1/8}`$. Hence [the estimate for polynomial scales](intervals.md#2-polynomial-scales) proves (2) on this range.

Finally, for $`d<\sqrt N`$, we have $`q r_v\le N^{-1/2}`$ and the weight per center is $`o(1)`$ by (1). Apply [the estimate for short intervals](intervals.md#3-short-intervals). Combining the three ranges by the triangle inequality proves (2).
