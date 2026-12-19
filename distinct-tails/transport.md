# Transport of pairs from a single valuation class

[Main results and proof index](README.md)

## 1. A divisibility condition that survives a change of speeds

Use $`K,L,P`$ as in Theorem 1. At a prime $`P\le p<2P`$ write $`U_p(t)`$ for the number of ordered pairs of distinct counted centers assigned to the same class $`j`$ of size at least $`L`$. The size uses the assignments $`X_j^{(p)}`$ by largest active valuation. Use one speed from the assigned class giving the hit at each center, for example the least such speed.

For each such class use a uniform $`r`$ among the units modulo $`p^j`$, with $`r=0`$ for $`j=0`$. Send the time and each center in the class to

```math
t'=pt+r/p^j,\qquad z'=pz+r/p^j. \tag{1}
```

Each center is still offered by its original speed $`v`$, since $`p^j\mid v`$. The error increases by a factor $`p`$ and the new center is counted by $`X_{2PR}(t')`$. All the centers in the class remain distinct, since each old center has a lift within $`R/N`$ of $`t`$ and $`2pR/N<1`$.

At a time $`s`$ use an ordered pair of distinct centers counted by $`X_{2PR}(s)`$ and take their lifts within $`2PR/N`$ of $`s`$. Let $`v,w`$ be their least offering speeds, write the centers as $`m/v,n/w`$ and define

```math
D=\frac{v n-w m}{\gcd(v,w)}\ne0.
```

The integer is unchanged by changing the common lift of time. For every target pair from (1),

```math
p\mid D. \tag{2}
```

Indeed using the original speeds and the lifts in (1), the displacement is multiplied by $`p`$. In passing to reduced fractions, if the original speeds have common valuation $`j>0`$, their new numerators $`p n_0+r(v/p^j)`$ and $`p n_1+r(w/p^j)`$ are units at $`p`$. If $`j=0`$ the two speeds are already units there. Thus the two **reduced denominators** have valuation exactly $`j`$. Writing displacement as the difference of centers times the lcm of the speeds, reduction loses only a factor coprime to $`p`$. Changing to any two offering speeds multiplies the reduced displacement by an integer. This proves (2) also for the new least speeds.

In fact, if we used the least speed $`v`$ among the hits in the assigned class at each old center, then $`v`$ itself becomes the least offering speed at the new center. Any smaller speed offering that center would have valuation at least $`j`$, and the old reduced denominator divides the new one. Thus it would have given an old hit too, contradicting either the choice of class or the choice within it. The globally least speed at the old center can be smaller than $`v`$.

## 2. The inverse count

For fixed $`p,j`$ the change of time (1) preserves uniform probability. Given $`t'`$, its inverse has $`r`$ as before and $`k`$ uniform modulo $`p`$, independently, with

```math
t=(t'-r/p^j+k)/p.
```

When testing a specific target pair, the only possible $`j`$ is read from its reduced denominators by §1. If its first lifted center is $`a/q`$ in reduced form, the corresponding old lift must be $`(a/q-r/p^j+k)/p`$. Its reduced denominator must have valuation at most $`j`$. Consequently

```math
a-r(q/p^j)+kq\equiv0\pmod p.
```

For $`j>0`$ this specifies one nonzero residue of $`r`$ modulo $`p`$. For $`j=0`$ it specifies $`k`$. Thus the inverse mass is at most $`1/(p-1)`$. At an inverse time at most one ordered pair can map to the prescribed pair, by the lift formula or injectivity on the old window.

Write $`X^*=X_{2PR}`$ and let $`\omega_P(D)`$ count primes in $`[P,2P)`$ dividing $`D`$. Averaging (1) separately in each class and then summing, we get

```math
\sum_{P\le p<2P}\mathbb E U_p
  \le \frac{2}{P}\mathbb E\left[
  1_{\{X^*\ge L\}}\sum_{\mathrm{pairs}}\omega_P(D)
\right], \tag{3}
```

where the prime sum uses only primes and the inner pairs are those of $`X^*`$.

## 3. Two estimates on the target

By $`2P\mu<L/4`$, the mean of $`X^*`$ is below $`L/4`$. At each reduced denominator its least offering speed is the same for every reduced numerator. The [variance bound (2)](projection.md) with weight one therefore gives

```math
\mathbb E[(X^*)^2 1_{\{X^*\ge L\}}]
  \ll_{\delta} L^{1+\delta}. \tag{4}
```

For every fixed positive integer $`b`$ we have

```math
\mathbb E\sum_{\mathrm{pairs}}\omega_P(D)^b
  \ll_{b} L^2. \tag{5}
```

To see this, fix $`v,w`$ and drop their masks. Put $`h=\max(v,w)/\gcd(v,w)`$. Then $`0<|D|\le4PRh/N`$, with probability at most $`4PR/(Nh)`$ per value. Indeed the integer equation for $`m,n`$ with $`D`$ fixed has solutions in one translate of the multiples of $`(v,w)/\gcd(v,w)`$. The two centers move together by $`1/\gcd(v,w)`$ and the intersection length per placement is at most $`4PR/(N\max(v,w))`$. For any $`B>0`$,

```math
\sum_{1\le d\le B}\omega_P(d)^b\ll_b B.
```

Expand the power, group by the equality pattern of the primes, and use at most $`B/(p_1\cdots p_a)`$ multiples for distinct primes. The sum of their reciprocals in the block is bounded. This gives (5) by summing over the at most $`|V|^2`$ ordered speed pairs and using $`PR|V|/N=L/64`$.

Apply Hölder to (3) over time and pairs, using (4) with exponent $`1-1/b`$ on its right side and (5) with exponent $`1/b`$. With $`1/b\le\delta`$ we obtain

```math
\frac{1}{\#\{p\text{ prime}:P\le p<2P\}}
\sum_{P\le p<2P}\mathbb E U_p
  \ll_\delta
  \frac{\log P}{P^2} (L^{1+\delta})^{1-1/b} (L^2)^{1/b}
  \ll_{M,\delta} B_\mu\mu^2 L^{-1+3\delta}.
```

Here the prime count is $`\gg P/\log P`$ by the prime number theorem. In the last inequality use $`\log P\ll_\delta B_\mu L^\delta`$. This is the second estimate in Theorem 1.
