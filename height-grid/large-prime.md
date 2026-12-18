# Large-prime determinant errors at arbitrary scales

[Main results and proof index](README.md)

Extend [the ideal comparison](../period-grid/ideal.md) by deleting the hypothesis $`\log N=Z^{o(1)}`$. All other hypotheses remain, with $`Z\to\infty`$. We first prove a separate estimate for displacements.

## 1. A displaced pair with a large prime

Use at most $`N`$ distinct speeds $`v\le N^C`$, and write

```math
v=GA,\quad w=GB,\quad (A,B)=1,\qquad
\ell=\operatorname{lcm}(v,w),\quad h=\max(A,B).
```

Fix any real $`\vartheta`$ and an integer $`j`$ with $`1\le |j|\le N^{o(1)}`$. Given $`R\to\infty`$ and $`J=10^8(C+2)`$, call a pair exceptional if

```math
N/R\le h\le 2NR,\qquad
|n-j\ell\vartheta|\le4R,\qquad
p\mid AB,\quad p\mid n,\quad R^J<p\le N^{1/100}
```

for some integer $`n`$ and some prime $`p`$, and the two rows do not have the common rational $`n/(j\ell)`$ under the assignments of the ideal comparison. We claim there are $`O_C(N^2 R^{-5})`$ exceptional pairs, uniformly in the shift. If $`p`$ exists then $`R\le N^{1/(100J)}`$.

Assume there are more, orienting so that $`p\mid A`$ on at least half of them. Take a witnessing $`n,p`$ on each. Use the [dyadic extraction and graph bound](../period-two/translated-pair.md#1-graph-estimates) with $`M=0`$. For clarity, the counts at $`|i-l|>40\log_2 R`$ in dyadic indices are bounded by

```math
\sum_{i,l} O\big((8R^2N^2 2^{-|i-l|})^{2/5}(n_i n_l)^{3/5}\big)
  \ll N^2 R^{-15}
```

with the restriction on the sum understood, by Cauchy at each difference. Among the remaining ranges those with either size less than $`N R^{-10}`$ contribute $`O(N^2 R^{-10}\log R)`$. Some pair therefore has both sizes at least $`N R^{-10}`$ and edge density at least $`R^{-6}`$. Thus the initial graph parameter $`Z_0`$ is at least $`N^2 R^{-35}`$.

By the graph bound and its structural part with $`B_0=4N^2R^2`$, at least $`N^2R^{-500}`$ edges take the form

```math
v=z_1 r/s,\quad w=z_2u/t,\quad s\mid z_1,\quad t\mid z_2,
  \quad L=\operatorname{lcm}(z_1,z_2),\quad
A=(L/z_2)rt,\quad B=(L/z_1)us,\quad\ell=Lru
```

where $`F=(L/z_2)(L/z_1)\le R^{400}`$. Remove endpoints with $`rs`$ or $`ut`$ below $`N R^{-600}`$ at cost $`O(N^2R^{-600})`$ edges by the dyadic box count. Then $`rs,ut\le N R^{610}`$ by $`Frsut=AB`$. The two fixed dyadic ranges give a box

```math
r\le L_1,\quad s\le S_1,\quad u\le L_2,\quad t\le S_2,\quad
L_1S_1,L_2S_2\le N R^{620}.
```

We can also assume $`s,t\le N^{1/100}`$. For instance $`z_2\le N^{C+2}`$ so $`t`$ has $`N^{o(1)}`$ possibilities and $`t>N^{1/100}`$ forces $`u\le N^{.99}R^{610}`$. This exclusion on both sides leaves at least $`N^2R^{-510}`$ edges, with $`S_i`$ reduced if necessary. In particular $`L_1,L_2\ge N^{.98}`$. Also

```math
\min(A,B)\ge N/(2R^{41})
```

by the dyadic restriction and the lower bound on $`h`$.

## 2. Counting the shifted multiples

We recall an elementary observation. For $`R^J<p\le N^{1/100}`$, $`U\ge N^{.95}`$ and real $`\alpha`$, suppose

```math
|\alpha u-n'|\le 4R/p
```

has solutions at at least $`U p^{-1/10}`$ distinct integers $`1\le u\le U`$. Then there are integers $`a,b`$ with $`1\le b\le p^{1/5}`$ such that every solution in this range satisfies $`b n'=au`$.

Indeed two solutions have gap $`b\le 2p^{1/10}`$, so $`\delta=|b\alpha-a|\le 8R/p`$ for some integer $`a`$. If $`\delta>0`$, all the solutions have $`\|u\delta\|\le 4bR/p`$, hence they number

```math
O((U\delta+1)(1+bR/(p\delta))).
```

Since $`U\delta+1+UbR/p=o(U p^{-1/10})`$, this forces $`U\delta\ll bR p^{-9/10}`$. The same bound holds for $`\delta=0`$. It follows that $`|bn'-au|\le 4bR/p+U\delta<1`$.

Now fix each possible $`p`$ and split according to $`p\mid r`$ or $`p\mid t`$. These cases cover all remaining edges since $`p\mid A`$ and $`L/z_2\le R^{400}`$. For fixed $`r,s,t`$ apply the observation with $`U=L_2`$, $`\alpha=L r j\vartheta/p`$ and $`n'=n/p`$. If there are too few solutions discard all at this fixed triple and prime. This costs at most

```math
2 L_1 S_1 L_2 S_2\sum_{p>R^J}p^{-1-1/10}
  \ll N^2R^{1240-J/10}
```

by the restriction on $`r`$ or $`t`$. For fixed $`u,s,t`$ similarly apply the observation varying $`r`$ if $`p\mid t`$, using $`\alpha=L u j\vartheta/p`$, or varying $`r'=r/p`$ if $`p\mid r`$, with $`U=L_1/p`$ and $`\alpha=L u j\vartheta`$. The same bound holds. As a result some edge has $`b n'=au`$ and either $`b'n'=a'r`$ or $`b'n'=a'r/p`$ with $`1\le b,b'\le p^{1/5}`$.

Put $`r_0=n/(j\ell)`$. The formulas give

```math
\operatorname{den}(v r_0)\le (L/z_1)s |j| b,\qquad
\operatorname{den}(w r_0)\le (L/z_2)t |j| b'
```

since $`\ell=Lru`$ and $`n=p n'`$. Both are at most $`N^{1/20}`$. The phase errors are bounded by $`4R/\min(A,B)\le N^{-1+1/20}`$. This is the excluded assignment, proving the claim.

## 3. Using the estimate

Apply [Ideal §§1–2](../period-grid/ideal.md) in the large regime with $`R\ge Z`$ or the generic middle regime with $`R=Z`$. Use the stronger graph weights $`\prod_{p\mid AB}(1-p^{-1/(100J)})^{-1}`$ as in [translated pairs §1](../period-two/translated-pair.md#1-graph-estimates) so at cost $`O(N^2 R^{-5})`$ pairs

```math
\#\{p\mid AB:p\le R^J\}\ll R^{1/100}\log R.
```

Primes above $`N^{1/100}`$ are bounded in number by $`200C`$. Thus the absolute error from all these primes larger than $`R^{1/10}`$ is still $`O(R^{-1/20})`$ in normalized units on these pairs. This uses the residue estimates for the subrange up to $`R^{20}`$ and property 2 thereafter. In the large regime property 1 is stated up to modulus $`R^{1/2}`$, but its same total variation proof applies at every modulus. In both regimes this gives $`O(1/p+1/R)`$ for the mass at multiples of $`p`$ through $`R^{20}`$. For intermediate primes $`R^J<p\le N^{1/100}`$ the coordinate which has conditionally uniform input costs $`O(1/p)`$ as before, summed by the original graph weights. The other coordinate requires $`p\mid n`$ and is negligible in summed cost over the pairs by §§1–2 after excluding equal bins, also for random $`j`$ by averaging. Indeed each normalized pair has raw cost $`O(R)`$ at most. The probability of $`j=0`$ is $`O(d/H)`$. At that shift the original raw cost per normalized pair is $`O(1)`$ for $`h>NZ`$ and $`O(Z)`$ in the middle range. Thus the summed cost after removing normalization is $`O(Zd/H)`$ over all these pairs together. This uses the large range just once, irrespective of the number of dyadic intervals.

In these uses first compare the full correlations with valuations above $`R^{1/10}`$ at reduced primes set to zero, as in [Power §2](../period-grid/power.md#2-a-conditional-determinant-estimate). The other terms of that comparison do not require monotonicity or a bound on the number of reduced primes. Remove the exact coincidences with the raw bounds of Ideal §2, valid for any masks bounded by one. Only then restore the original inputs using the preceding summed errors, which concern the remaining displacements. The same order of operations applies on the ideal side below.

For ideal shifts in a common group, write $`\ell r=a/Q`$ in lowest terms. We may use $`j'`$ uniform over multiples of $`d`$ on a period enlarged at will as in the original argument. The displacement label is $`b=Qn-a j'`$, excluding $`b=0`$. If $`p\nmid a`$ and $`p>R^J`$, conditional on $`b`$ the residue of $`n`$ modulo $`p`$ is uniform since increasing $`j'`$ by $`Qd`$ increases $`n`$ by $`ad`$ and $`p\nmid d`$. If $`p\mid a`$, then $`p\mid n`$ forces $`p\mid b`$. In the comparison the support is $`0<|b|\ll Q R Z^{10^5}`$ by the common-group definition. For each such $`b`$ the defining congruence on $`j'`$ costs at most $`d/Q`$, and a fixed shifted determinant costs $`O(R)`$ in normalized units. Thus a prime with $`p\mid a`$ costs $`O(R^3 Z^{10^5}/p)`$, summable by the stronger graph weights since $`p>R^J`$. The same upper bound for $`p\nmid a`$ follows by using all $`O(QR Z^{10^5})`$ displacements at cost $`O(dR/(Qp))`$ each. This works also when $`a=0`$, under the case $`p\mid a`$.

For the remaining small-$`Q`$ middle case of [Ideal §§3–4](../period-grid/ideal.md), apply the absolute estimate for the enlarged reduced primes $`p\le R_*^J`$ or $`p>N^{1/100}`$ with stronger graph weights at $`R_*=Z^{10^7}`$. The graph weights are small after the earlier deletion at $`R=Z`$, and $`W(T)=T^{o(1)}`$ is harmless. For $`R_*^J<p\le N^{1/100}`$, use the argument of §§1–2 at scale $`R=Z`$ on the original weighted sum, before summation by parts, to replace those reduced-prime valuations by zero. On the ideal side use the preceding estimate. Use the uniform progression estimate (I7) only for the modified masks, with the valuations at $`R_*^J<p\le N^{1/100}`$ dividing $`AB`$ set to zero on both sides. This makes their local inputs constant. The other primes meet the same absolute truncation estimate at scale $`R_*`$, now using the elementary residue count modulo any prime along the progression for the unforced primes. After summation by parts and summing over pairs, undo the modifications on both sides by the preceding bounds. The remaining inputs of Ideal impose no condition on $`\log N`$ in terms of $`Z`$.
