# Testing a divisor in two parts

[Main results and proof index](README.md)

We give a form of the [projection theorem](README.md) in which a single exceptional integer works for every divisor $`G\le N^C`$ with fixed $`C`$. Put

```math
L=\log N,\qquad R_0=\log L.
```

Take any $`P`$ with $`\log P\sim R_0`$ and $`P R_0=o(L)`$, for instance $`P=L\exp(-\sqrt{R_0})/R_0^3`$. Put

```math
D_N=\prod_{p<P}p^{\lfloor4R_0/\log p\rfloor},
  \qquad G_0=G/\gcd(G,D_N).
```

Then $`\log D_N\le4P R_0=o(L)`$.

**Corollary.** Suppose all the speeds counted in $`X`$ fail divisibility by $`G_0`$. If $`F_N`$ is measurable in $`Gt`$ modulo one and bounded in $`L^2`$, we claim

```math
\mathbb E[X F_N]=(\mathbb E X)(\mathbb E F_N)+o(1) \tag{9}
```

and the [capped product estimate](README.md#2-consequences-for-products) also holds under the hypotheses there. In fact (2) itself holds for the full $`G`$. We can replace $`D_N`$ by any of its multiples in the divisibility hypothesis. This includes the [earlier loss at small primes](../fixed-height/simultaneous.md) with the example choice of $`P`$ above.

**Proof.** Write $`G_1`$ for the part of $`G`$ supported on primes at least $`P`$, with their full exponents. Apply (2) first to the speeds not divisible by $`G_1`$, averaging with $`G_1`$ in place of $`G`$. Indeed

```math
\sum_{p\mid G_1}1/p=o(1).
```

The sum from $`P`$ through $`L`$ is $`O((1+\log(L/P))/\log P)=o(1)`$ by the Chebyshev bound on dyadic intervals. Above $`L`$, there are at most $`CL/\log L`$ prime divisors. Hence

```math
\sum_{1<d\mid G_1}1/d\le \prod_{p\mid G_1}(1-1/p)^{-1}-1=o(1).
```

Conditioning next on $`Gt`$ can only decrease the centered $`L^2`$ norm, since $`Gt`$ modulo one is a function of $`G_1t`$ modulo one.

For all remaining speeds set $`d=G/\gcd(G,v)`$. We have $`d\nmid D_N`$ and $`d`$ has only prime factors below $`P`$. Some $`p<P`$ satisfies

```math
q_p=p^{1+\lfloor4R_0/\log p\rfloor}\mid d,\qquad q_p>L^4.
```

Summing over all such distinct $`d`$ costs at most

```math
\sum_{p<P}\frac1{q_p}\sum_{1\le k\le G}\frac1k
  \le P L^{-4}(1+C L)=o(1).
```

Apply (2) at $`G`$ itself to this part and add the bounds.

**Scope.** The set on which we require the labels to fail a divisibility test uses $`G_0`$. The random variables in (9) can use every speed that is a multiple of $`G`$. Labels in $`G_0\mathbb Z\setminus G\mathbb Z`$ can be left out of both sets. The hypothesis concerns the counted labels only. One may still elect winners on the full list.
