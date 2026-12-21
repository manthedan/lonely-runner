# Two selections and one changed coordinate

[Main results and proof index](README.md)

Use [the product coordinates and estimates](coordinates.md). A color will mean any measurable function of the selection with values in a finite set. We allow an additional restriction to some selections, for example to one level at another prime.

## 1. A nested family of averages

Independently assign to every $`p\in\mathcal A`$ a uniform number in $`[0,1]`$. For each integer $`m\ge1`$ for which $`2^m\le |I_z|<2^{m+1}`$ is possible in (5), activate the set $`S_m`$ of primes with number at most $`\tau_m=2^{-m}`$. In particular

```math
\sum_m\tau_m\ll P^{-\epsilon}.
```

Write $`P_m`$ for conditional expectation averaging the coordinates in $`S_m`$. These operators satisfy $`P_m P_n=P_{\min(m,n)}`$. We include expectation in the random sets in integrals unless specified otherwise.

Let $`f_{m,p}`$ be the indicator of a selection of size in band $`m`$ with

```math
I_z\cap S_m=\{p\}.
```

Write $`f_m=\sum_p f_{m,p}`$. Then $`\sum_m f_m\le1`$. Each selection survives with probability bounded below by an absolute constant, by the binomial distribution of the intersection size. Thus for a fixed $`c>0`$

```math
\int\sum_m f_m\ge c, \tag{8}
```

with respect to $`\nu`$ and the additional random numbers.

For each $`m\le n`$ take two times $`t_1,t_2`$ conditionally independent given the coordinates outside $`S_m`$, including the fixed pair and fundamental coordinate. Use the base measure $`\nu`$ for the shared data and the two conditional probabilities for the active digits. Keep selections with $`f_{m,p}(t_1) f_n(t_2)=1`$ and sum these measures over $`p,m,n`$. For any subcollection with indicators $`f'_m\le f_m`$ the mass with both selections in the subcollection is at least

```math
\frac12\int\left(\sum_m P_m f'_m\right)^2
\ \ge\ \frac1{2\nu(1)}\left(\int\sum_m f'_m\right)^2. \tag{9}
```

The first inequality follows by expanding and using the nesting identity, counting diagonal terms at full weight on the left. For $`d_0`$ colors the mass with both selections in that subcollection and the same color is therefore at least the last expression divided by $`d_0`$, by summing (9) over colors and using Cauchy. The total measure before restrictions is at most $`\int\sum_m f_m`$, since for each first selection the total contribution from $`n\ge m`$ is at most one.

## 2. The output density

Take $`t_*`$ equal to $`t_2`$ with coordinate $`p`$ replaced by the one from $`t_1`$. Denote by $`P_{m,p}`$ the average over $`S_m\setminus\{p\}`$. The density of our measure on $`(x,y,t_*)`$, retaining the random numbers, with respect to the original product of $`\nu`$ and those numbers, is at most

```math
D=\sum_{m,p} P_{m,p} f_{m,p}.
```

Indeed drop the second selection after using $`\sum_{n\ge m} f_n\le1`$. The result follows by averaging out the unused coordinates of $`t_1`$.

We claim the uniform bound

```math
\int D^2\ll1. \tag{10}
```

For the sum of the means $`\sum_m P_m f_m`$ this follows from (9) and the total mass bound. For the remaining functions

```math
D_{m,p}=P_{m,p} f_{m,p}-P_m f_{m,p},
```

we have $`\sum_{m,p}\|D_{m,p}\|_2^2\le\sum_{m,p}\int f_{m,p}\ll1`$. For $`m\le n`$ the inner product of $`D_{m,p}`$ with $`D_{n,p'}`$ vanishes unless $`p=p'`$. Indeed $`D_{n,p'}`$ vanishes unless $`p'\in S_n\subseteq S_m`$ and then has mean zero in $`p'`$, while $`D_{m,p}`$ is independent of that coordinate for $`p\ne p'`$.

For $`p=p'`$ we need $`p\in S_n`$. Given $`S_m`$ and $`p\in S_m`$, this has probability $`2^{m-n}`$. The function $`D_{m,p}`$ uses the random numbers only through $`S_m`$ and vanishes unless $`p\in S_m`$. Thus the inner product in absolute value is at most

```math
2^{(m-n)/2}\|D_{m,p}\|_2\|D_{n,p}\|_2.
```

Cauchy at each fixed difference $`n-m`$ and the geometric sum prove (10).

## 3. Retaining four distinct centers

Let $`z_1,z_2`$ denote the first and second extension labels. We show that except for a total cost

```math
O(\lambda+P^{-\epsilon/3}), \tag{11}
```

both hits persist at $`t_*`$, giving four distinct centers, and the ranks of $`x,y`$ there are at most $`K`$. In particular (11) can be subtracted from any of the lower bounds in (9), including their same-color versions.

First discard $`p\in I_{z_2}`$. For the part where $`p`$ is good at $`t_2`$, condition on the outside of $`S_m`$ and the first sample, so $`p`$ is known. Any such second selection has an extension counted in $`Y_{p,e_p}`$ since its rank at $`t_2`$ is at most $`K`$. Its indicator summed over $`n\ge m`$ is at most

```math
Y_{p,e_p}(t_2)
1_{\{\bar Y_{p,e_p}(t_2)\le\lambda\}}.
```

Averaging in coordinate $`p`$ gives at most $`\lambda`$, so this costs $`O(\lambda)`$. For the bad part drop the first selection but require $`p\in S_m`$. The marginal of $`t_2`$ is $`\nu`$, and it must have $`R_s\le K`$. Summing and averaging in $`S_m`$ gives cost $`\ll P^{\epsilon/5}\sum_m\tau_m`$ by (7).

Now both hits persist since the first sample changes only coordinates in $`S_m`$ other than $`p`$, and the second changes only $`p`$. The centers remain distinct from both anchors. Discard any case where $`x`$ or $`y`$ has a divisible hit at $`p`$ in the first sample, or where $`z_2`$ has one at $`p`$ in the second. By [the divisible hit estimates](coordinates.md#3-divisible-hits), dropping the other selection in each case and using $`p\in S_m`$ costs

```math
\ll \sum_m\tau_m\sum_{p\in\mathcal A}1/p
  \ll_\epsilon P^{-\epsilon}.
```

At $`x,y`$ the output numerator modulo $`p`$ comes from the first sample, and at every other prime the gcd with its label has unchanged valuation from the second sample. Indeed from the first sample we shift by a rational of denominator prime to $`p`$, and from the second by one of denominator dividing $`p^{e_p}`$. The gcds cannot increase from the second sample. Thus the reduced denominators can only increase by divisibility, preserving the upper rank bound.

If the two extension centers agree at the output, then $`p\mid n_{z_2}^*`$ since $`\nu_p(z_1)<e_p\le\nu_p(z_2)`$. When $`\nu_p(z_2)>e_p`$ this is already excluded by the second sample. At equality, keeping that sample fixed, at most a $`1/p`$ fraction of the first sample's $`p`$-digits give this divisibility, since $`z_2/p^{e_p}`$ is a unit. Dropping the first selection except for $`p\in S_m`$ gives total cost $`\ll_\epsilon P^{-\epsilon}`$ as above. Together these bounds prove (11).
