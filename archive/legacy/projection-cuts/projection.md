# The projected rows

[Main results and proof index](README.md)

Use the [notation of Theorem 1](README.md#1-the-projection-theorem).

## 1. Repeated centers

For a speed $`v`$ abbreviate $`a_v,d_v`$ by $`a,d`$. Its summand after projection is

```math
Y_v(x)=\frac1d\sum_{m\in\mathbb Z}\sum_l f_l(m)
1_{\{a x-m\in (d/N) I_l\}}, \tag{6}
```

where $`l`$ ranges over the original gcd classes at $`v`$, $`I_l`$ is their specified interval and $`\sum_l f_l(m)\le1`$. The nonnegative $`f_l`$ depend only on $`\gcd(m,a)`$.

Indeed set $`m=dn-aj`$ in the [projected numerator calculation](../projected-hits/projection.md#1-the-projected-numerator). The condition $`aj\equiv-m\bmod d`$ leaves one residue class for $`j`$ modulo $`d`$. Among the $`G/d`$ lifts, $`n`$ runs through the residues modulo $`v`$ in one fixed class modulo $`a`$. Average $`c_v(n)1_{\{\gcd(n,v)=l\}}`$ on those lifts to get $`f_l(m)`$. A unit modulo $`a`$ lifts to one modulo $`v`$, so this depends only on $`\gcd(m,a)`$.

Group by the reduced fraction $`z=m/a`$ with denominator $`q\mid a`$. At each such center the row weights are $`f_l(m)/d`$, the same at all reduced numerators of $`q`$. Their scale is

```math
r_v=\frac d{Na}=\frac G{Nv}.
```

Consequently at a given $`z`$ the row weight in $`s\le r_v<2s`$ is $`w_{z,A}`$ with $`A=G/(2Ns)`$, since the preimages are exactly the original centers $`(z+j)/G`$. Also $`M`$ in [the scale estimate](scales.md) is at most one. Each speed adds at most $`a r_v/d=1/N`$.

For $`z=b/q`$ reduced, the speeds contributing to this weight must have $`q\mid a`$ and hence $`\gcd(q,d)=1`$. Their corresponding lifts require $`qj+b\equiv0\bmod d`$. The total weight at a lift is at most one by the hypothesis at centers. As $`j`$ varies uniformly modulo $`G`$, $`qj+b`$ is uniform modulo the lcm of these $`d`$, which divides $`G`$ and is coprime to $`q`$. Thus $`w_{z,A}\le\omega`$, counting overlaps just once.

## 2. Proof of Theorem 1

Apply [the variance theorem (3)](scales.md) to all the projected rows. If $`w=0`$ there are no positive weights. Otherwise, since $`M\le1`$ and $`w\le1`$,

```math
\operatorname{Var}\overline X
  \ll_{R,\epsilon}w M(1+M/w)^{2\epsilon}
  \ll_{R,\epsilon}w^{1-2\epsilon}.
```

This proves (1).

## 3. Optimality of the exponent

Take $`G=\lfloor\sqrt N\rfloor`$ and $`N`$ distinct prime speeds $`p>N^4`$, with interval $`[-1,1]`$. Retain primitive numerators only, so every original center carries at most one. The projected centers are distinct between the speeds as their reduced denominators are the different primes, and every such center has weight $`1/G`$. Thus $`w=1/G`$.

If we temporarily add back all omitted numerators then the projected count becomes

```math
\frac1G\sum_p 1_{\{\|p x\|\le G/N\}}.
```

The diagonal variance contribution is $`(2/G)(1-2G/N)`$. For distinct $`p,p'`$ the covariance of the two indicators is $`O(1/p)`$ since conditioned on $`p x`$ modulo one, $`p'x`$ is uniform on a shifted grid of mesh $`1/p`$. Thus the off-diagonal contribution is $`o(1/G)`$. Deleting the extra numerators changes the norm by at most

```math
\frac1G\sum_p\sqrt{\frac{2G}{N p}}
  =o(G^{-1/2}),
```

since the deleted term for $`p`$ is supported within distance $`G/(N p)`$ of zero modulo one. This proves a lower bound of order $`\sqrt w`$.

## 4. A separate bound for one speed

For a single speed with $`d\ge N`$ and $`0<\epsilon<1/4`$, the projected count $`Y_v`$ from (6) has $`M\le 1/N`$, $`w\le 1/d`$. By monotonicity of the variance bound in both parameters, its centered norm is

```math
\ll_{R,\epsilon} N^{-1}(d/N)^{-1/2+\epsilon}.
```

There is also an [elementary proof by cyclic averages](cyclic.md) of this estimate, avoiding the reduced-fraction variance theorem.
