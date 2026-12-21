# Selecting a denominator profile

[Main results and proof index](README.md)

Continue with [the notation of the projection estimates](projection.md). We start with the comparable list $`V`$ from [the order reduction](../slope-orders/README.md#1-the-reduction) and use also the uniform conclusion of its proof that

```math
\frac{d_v}{(d_v,d_w)}\le N^{o(1)}
  \qquad(v,w\in V). \tag{1}
```

Fix a centered compact lattice test as in [that proof](../slope-orders/README.md#2-a-bound-for-one-linear-factor), with norm at most one, so the discrepancy $`\mathcal C(V,V)`$ at radius $`1/N`$ has absolute value bounded below. All selections below preserve the original election. We pass to subsequences as needed.

We recall two consequences used throughout.

* For any sequence of sublists $`U`$, if for each fixed $`R`$ we have

```math
\limsup_{q\to\infty}\limsup_{N\to\infty}
q^2\mathbb E\left[J\sum_{v,w\in U,\ v\ne w}I_v I_w\right]=0, \tag{2}
```

then $`\mathcal C(U,T)=o(1)`$ for every sequence of sublists $`T`$. Indeed the [prime argument for one rectangle](../slope-orders/README.md#2-a-bound-for-one-linear-factor) gives the conclusion for $`T=U`$ for **every** centered compact test. The same positivity and primitive incidence argument as in [the divisor deletion](../slope-orders/divisors.md#1-a-varying-prime-power) then gives the mixed conclusion, including intersections.
* Any deletion of $`o(N)`$ labels is harmless by the elementary estimate $`|\mathcal C(U,T)|\le 4|U||T|/N^2`$. In general the change from removing $`U\subseteq V`$ is $`\mathcal C(U,V)+\mathcal C(V\setminus U,U)`$.

## 1. Bounding the number of primes

Call $`p>L^5`$ rare if $`\delta_p=N^{-1}\#\{v\in V:p\mid d_v\}\le L^{-2}`$. Include primes of $`\gamma`$ not occurring in any denominator. Take $`s`$ to be the full part of $`\gamma`$ supported at these rare primes. Thus $`r_v`$ is the rare part of $`d_v`$.

We have $`\sum_p\delta_p\ll L`$ by $`d_v\le N^{D_0}`$. Hence the number of pairs with $`(r_v,r_w)>1`$ is at most $`N^2\sum_{p\text{ rare}}\delta_p^2=o(N^2)`$. The other primes of $`\gamma`$ are at most $`L^5`$ or belong to a set of size $`O(L^3)`$ above that threshold. Consequently

```math
\sigma(\gamma/s)\ll l,\qquad \sigma(a_v)\ll l.
```

For the first estimate use $`\sum_{p\le x}(\log p)/(p-1)\ll\log(2x)`$ and monotonicity of $`(\log x)/(x-1)`$ beyond $`L^5`$. For the second use that same estimate through $`L^2`$ and bound the rest by $`O(L^{-2}\log a_v)`$. In general

```math
c_v=a_v\frac{\gamma/s}{(d_v,\gamma/s)},\qquad
r_v=\frac{d_v}{(d_v,\gamma/s)}. \tag{3}
```

If $`U`$ is any sublist with $`r_v\ge L^{K_N}`$ uniformly, $`K_N\to\infty`$, then [flatness (2)](projection.md#1-flatness-from-the-reduced-numerators) holds on $`U`$. The sum of $`1/p`$ over the primes of any $`r_v`$ is $`O(L^{-4})`$, so [the conditional product estimate](projection.md#3-use-on-rectangles) applies on $`U,U`$. It proves (2).

We may therefore retain just $`r_v\le L^K`$ for some **fixed** $`K`$, keeping absolute discrepancy bounded below. Otherwise take $`K_N\to\infty`$ sufficiently slowly that the retained discrepancy tends to zero, contradicting (2) on the deleted part. On the resulting list $`V'`$ the union of the prime supports of the $`d_v`$ has cardinality at most $`L^{O(1)}`$. In particular

```math
\sigma\left(\operatorname{lcm}_{v\in V'}d_v\right)
  \ll l. \tag{4}
```

Indeed split the prime sum at a sufficiently large fixed power of $`L`$.

## 2. A distance from cuts at prime powers

For $`p\le L^2`$ put $`w_p=(\log p)/((p-1)l)`$, so $`\sum w_p\ll1`$. For $`z\in V'`$ let $`f_{p,z}(v)`$ indicate that $`\nu_p(d_v)\ge\nu_p(d_z)`$. Use the pseudometric

```math
\Delta(v,w)=\sum_{p\le L^2} w_p\frac1N
\sum_{z\in V'}|f_{p,z}(v)-f_{p,z}(w)|. \tag{5}
```

For any fixed $`\eta>0`$,

```math
\limsup_{q\to\infty}\limsup_{N\to\infty}q^2
\mathbb E\left[J\sum_{\substack{v,w\in V'\\\Delta(v,w)\ge\eta}}
  I_v I_w\right]=0.
```

Indeed a nontrivial cut at $`a=\nu_p(d_z)>0`$ compares $`p^a\mid d_v`$ against $`p^a\nmid d_w`$. The latter says $`s\mid w`$ for $`s=p^{\nu_p(\gamma)-a+1}`$, and the former says $`p\mid r_v`$. By [the single-power bounds (4) and (5)](../slope-orders/orders.md#1-a-projection-and-a-new-election) this cut in either orientation costs

```math
O_{R,d}(q^{-3}+p^{-1/4})+o_q(1)
```

before multiplication by $`q^2`$, uniformly in the cut. Dominate the separated-pair indicator by $`\Delta/\eta`$. The total weight of the cuts is bounded, and $`\sum w_p p^{-1/4}=O(1/l)`$. This proves the assertion.

In particular both [rectangle conclusions (3) and (4)](../slope-orders/README.md#2-a-bound-for-one-linear-factor) hold with (5) in place of the original distance. In their proof the restrictions to separated pairs are imposed only after lifting the whole rectangle. Apply [the annulus selection](../slope-orders/README.md#3-selecting-a-group-with-small-distances) with this pseudometric. This uses just those two conclusions and the triangle inequality. It gives a sublist of diameter $`o(1)`$ in (5), retaining absolute discrepancy bounded below.

Further thin this sublist to ensure a small average prime sum on the numerator side. For fixed $`k`$ remove groups of size at least $`N/k`$ divisible on the numerator side by a prime $`p>m(k)`$ until none remain. The cost per removal tends to zero as $`N,m(k)\to\infty`$ by [the varying divisor estimate](../slope-orders/divisors.md#1-a-varying-prime-power). Thus we can choose $`m(k)`$ large enough that the total upper-limit cost over the at most $`k`$ removals is at most $`1/k`$. Let $`k`$ increase sufficiently slowly that $`\log m(k)=o(l)`$. Summing the prime weights up to $`L^2`$ gives $`N^{-1}\sum_v\sigma(a_v)=o(l)`$, since the terms above $`L^2`$ are $`O(1/L)`$ per label. After deleting $`o(N)`$ labels we have $`\sigma(a_v)=o(l)`$ uniformly.

## 3. A common part

Call the current list $`V_0`$. For $`\epsilon=\epsilon_N\downarrow0`$ sufficiently slowly define $`D\mid\gamma`$ by

```math
a_p^*=\nu_p(D)=
  \max\left(\{a\ge1:\#\{v\in V_0:p^a\mid d_v\}\ge\epsilon N\}
  \cup\{0\}\right).
```

For every $`v\in V_0`$ we claim

```math
\frac{D}{(D,d_v)}\le N^{o(1)},\qquad
\sigma\left(a_v\frac{D}{(D,d_v)}\right)=o(l). \tag{6}
```

For the first assertion, the logarithm of the left side times $`\epsilon N`$ is at most $`\sum_{w\in V_0}\log(d_w/(d_v,d_w))=o(NL)`$ by (1). For the second, whenever $`\nu_p(d_v)<a_p^*`$, take $`z,w`$ both having exponent at least $`a_p^*`$ with $`\nu_p(d_z)\le\nu_p(d_w)`$. There are at least $`\epsilon^2 N^2/2`$ such ordered pairs. They all give $`f_{p,z}(w)=1`$ and $`f_{p,z}(v)=0`$. Hence

```math
\frac{\epsilon^2}2\!
\sum_{\substack{p\le L^2\\\nu_p(d_v)<a_p^*}}w_p
  \le\frac1N\sum_{w\in V_0}\Delta(v,w)=o(1)
```

uniformly. Take $`\epsilon`$ slowly enough for both conclusions. We have $`D\le N^{D_0+o(1)}`$ by the first one, so the tail beyond $`L^2`$ costs $`O(1/L)`$ in $`\sigma`$. The bound for $`a_v`$ above gives (6). Finally the residual orders

```math
e_v=\frac{d_v}{(D,d_v)}
```

have $`\#\{v\in V_0:p\mid e_v\}<\epsilon N`$ for **every** prime $`p`$.
