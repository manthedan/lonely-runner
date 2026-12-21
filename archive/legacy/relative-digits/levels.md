# Valuation changes from the reference

[Main results and proof index](README.md)

Suppose [Theorem 1](README.md#1-the-relative-gcd) fails on a subsequence, taking $`0<\eta<1`$ by monotonicity. Use [the reference-label argument](../relative-primes/windows.md#1-choosing-one-reference-label) to retain positive probability on a sublist satisfying [(3)](prime.md). As in [the frequent-prime partition](../relative-primes/levels.md#1-the-primes-to-keep), set

```math
g_p=\nu_p(v_0),\qquad \eta_p=N^{-1}\#\{v:\nu_p(v)\ne g_p\},\qquad
\mathcal F=\{p:\eta_p\ge L^{-3}\}.
```

We have

```math
\sum_p\eta_p\ll L,\quad |\mathcal F|\ll L^4,\quad
  \frac1N\sum_v\sum_p|\nu_p(v)-g_p|\log p\ll L
```

by the bound on $`\log(A_vB_v)`$.

## 1. Frequent changes

Put $`P=L^{30}`$. We claim that except on an event of probability $`o(1)`$ no triple with distinct centers and $`d\ge L^{f_N}`$ has a prime power $`p^{\nu_p(u)}>P`$ with $`p\in\mathcal F`$. Otherwise use [the replacement lemma](prime.md) with this prime-power label condition and $`Q=L^2`$.

For a fixed prime let $`\rho_{2,e}`$ count ordered distinct labels $`x,y`$ with $`\min(\nu_p(x),\nu_p(y))=e`$, divided by $`N^2`$, and $`\rho_{1,f}`$ count labels $`z`$ with $`\nu_p(z)=f`$, divided by $`N`$. At levels $`e=f+j`$, $`j\ge1`$, the expected number of narrow triples at distinct centers with these levels, restricted to $`R_Q\le\ell^{40}`$ and multiplied by $`Q^2`$, is

```math
\ll \frac{\rho_{2,e}\rho_{1,f}}Q+
  \ell^{60}\sqrt{Q\rho_{2,e}\rho_{1,f}}\,p^{-.49j}.
```

Use [the single-prime variance bound](../gcd-primes/levels.md#2-the-conditional-variance) and the first display of [its summation](../gcd-primes/levels.md#3-summation), which use only the pair estimate at this prime, the rank cutoff and projection at level $`e`$. They impose no restriction on the absolute heights.

Sum over $`p\in\mathcal F`$ and $`e=f+j`$ with $`p^j>P`$. For the first term ignore the power cutoff. The cost is $`O(L/Q)`$ since the number of such primes for fixed labels is bounded by $`\sum_{v=x,y,z}\sum_p|\nu_p(v)-g_p|`$. In the error term for each $`p,j`$ the sum of $`\sqrt{\rho_{2,f+j}\rho_{1,f}}`$ over $`f`$ is bounded by Cauchy, so a geometric sum in $`j`$ gives in total

```math
\ll \ell^{60}\sqrt Q\, L^4 P^{-.49}.
```

Both bounds are $`o(\ell^{-27})`$, contradicting (4).

By the smooth-prime deletion of [Choices](prime.md#1-choices), with $`P`$ in place of $`L^{12}`$, except on an event of probability $`o(1)`$ every such $`d`$ has a prime factor above $`P`$. Thus [Gcd digits, Theorem 1](../gcd-digits/README.md#1-a-count-at-any-height) with exponent $`\eta/60`$ bounds the number of primes at most $`P`$ in $`u`$ by $`L^{\eta/2}`$ except at negligible cost. The part of $`u`$ on $`\mathcal F`$ now has logarithm at most $`30 L^{\eta/2}\ell`$.

## 2. The remaining changes

The pair bound discards pairs of hits at different centers which both change valuation at any $`p\notin\mathcal F`$, for a cost $`O(\sum_{p\notin\mathcal F}\eta_p^2)=O(L^{-2})`$. Remove all prime powers at $`\mathcal F`$ from $`v_0`$ to get $`D`$, and write $`v/D=a_v/b_v`$ in lowest terms. As in [the reference division](../relative-primes/rare.md#2-removing-the-frequent-primes-from-the-reference-label),

```math
b_v\mid D,\quad b_v\le N^{2A},\quad a_v\mid v,\quad\omega(a_v)\ll L^4.
```

Outside the discarded event the part of $`u`$ off $`\mathcal F`$ is exactly $`b_z`$, and the three denominators are pairwise coprime. Consequently there is still positive probability of such a triple with $`d\ge L^{f_N}`$ and

```math
b_z\ge\exp(L^{\eta/2}),\qquad (b_z,b_x b_y)=1.
```

Apply [the slow window transfer](../relative-primes/windows.md#2-a-narrow-event-of-bounded-multiplicity) to this last label condition, with $`J=L^{f_N}`$ and the auxiliary block tending to infinity sufficiently slowly. This gives a narrow event of probability $`\gg Q^{-2}`$. Here $`Q`$ is the resulting slowly growing prime. We spell out the changes in [the remaining-prime projection](../relative-primes/rare.md#2-removing-the-frequent-primes-from-the-reference-label) for this smaller threshold.

Write $`t=(\theta+k)/D`$ using independent uniform $`\theta\in[0,1)`$ and $`k\bmod D`$. In the projected tests (12) there set the gcd cutoff to $`\exp(L^{\eta/4})`$ in place of $`\exp(\sqrt L)`$. Since the expected log gcd conditional on each hit remains $`O(\log L)`$ by $`\omega(a_v)\ll L^4`$, the cost is $`O(\log L/(Q L^{\eta/4}))`$. In each [projected row](../relative-primes/rare.md#3-a-single-projected-center) at reduced denominator $`q`$ and dyadic half-width $`r`$, the candidate denominators satisfy

```math
U\le b_z<2U\exp(L^{\eta/4}),\qquad U=rQNq/T.
```

Thus on nonempty rows $`\log U\ge L^{\eta/2}-L^{\eta/4}-\log 2`$. Apply [the arbitrary residue-system estimate (9)](../relative-primes/rare.md#1-a-divisor-bound-in-an-arbitrary-residue-system) with base $`\lfloor U\rfloor`$ in place of $`N`$, since both interval endpoints have logarithms to this base equal to $`1+o(1)`$ uniformly. Hence the probability some candidate $`b_z`$ divides uniform $`k\bmod D`$ has a common bound $`w_N=o(1)`$, independently of $`Q`$.

This row bound applies after conditioning on any specified first pair, using $`(b_z,b_x b_y)=1`$ as there. The [aggregation over centers](../relative-primes/rare.md#4-aggregating-over-centers) gives the same envelope of mean $`O(1/Q)`$ and variance $`O(w_N/Q+\sqrt{w_N}/Q^{3/2})`$. Choose the block slowly enough that $`Qw_N=o(1)`$ and $`Q\log L/L^{\eta/4}=o(1)`$. Both the variance and the gcd deletion cost are $`o(Q^{-2})`$. Except for this order of probability the envelope is at most any fixed $`\lambda>0`$, so summing the conditional bounds over the first pair costs $`O(\lambda Q^{-2})`$ by the narrow pair bound. This contradicts the transferred event and proves (1).
