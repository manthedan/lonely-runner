# Absolute errors between two different lists

[Main results and proof index](README.md)

This extension of [the overlap estimate](overlaps.md) uses the bipartite argument of [Koukoulopoulos, Maynard and Yang, §§8–9](https://arxiv.org/pdf/2404.14628v2#page=13), abbreviated KMY below. It is independent of the applications to [projected counts](projection.md).

Take two lists in the notation of [the square-sum estimate](variance.md), with radius masses $`H_1,H_2`$, square sums $`J_1,J_2`$ and caps $`w_1,w_2`$ respectively. Write $`a_{qi},I_{qi}`$ for the first list and $`a'_{rj},I'_{rj}`$ for the second. For every $`0<\epsilon<1`$,

```math
\begin{aligned}
  &\sum_{q,r,i,j} a_{qi}a'_{rj}|E(q,I_{qi};r,I'_{rj})|\\
  &\qquad\ll_\epsilon
    (H_1H_2)^\epsilon(J_1J_2)^{(1-\epsilon)/2}\\
  &\qquad\le (H_1H_2)^{(1+\epsilon)/2}(w_1w_2)^{(1-\epsilon)/2}.
\end{aligned} \tag{1}
```

Thus (2) of [the square-sum estimate](variance.md) also holds with absolute errors throughout $`0<\epsilon<1`$. We give the modifications to the cited graph argument in detail to record the dependence on the two different masses.

## 1. The bound for two sets of denominators

First use a single radius per denominator on each side, with weights one. Denote these radii by $`s_q`$ on the left and $`s'_r`$ on the right. We claim that for $`y>1`$,

```math
\sum_{D\le y} \phi(q)s_q\,\phi(r)s'_r
  \ll_\epsilon y^{1-\epsilon}(H_1H_2)^{(1+\epsilon)/2},
  \qquad D=\operatorname{lcm}(q,r)\max(s_q,s'_r). \tag{2}
```

The claim includes both exceptional estimates of [the overlap proof, §1](overlaps.md#1-bilinear-estimates-with-several-radii), with the same extra factors $`\exp(-Ct/z)`$ or $`t^{-C}`$ and dependencies there.

For $`q=r`$ no exceptional test can hold. With $`D\le y`$ both masses at $`q`$ are at most $`y`$, so the sum of the diagonal products is at most $`\min(H_1H_2,y\sqrt{H_1H_2})`$ by Cauchy. Interpolating gives (2). To treat $`q\ne r`$, independently color every denominator left or right with equal probabilities. Keep the pairs respecting these colors. Every off-diagonal pair survives with probability $`1/4`$ and neither total mass increases. This reduces the proof to disjoint sets $`V,W`$ of denominators.

Set $`\psi(q)=qs_q`$ on $`V`$ and $`\psi(r)=rs'_r`$ on $`W`$, and $`\mu(n)=\phi(n)\psi(n)/n`$ there. Omit zero masses. Let $`\mathcal E\subseteq V\times W`$ be the tested pairs. For $`0<\tau<1/100`$ the initial quality of the GCD graph with no specified prime data is

```math
q(G)=\delta^{2+\tau}H_1H_2,\qquad
\delta=\frac{\mu(\mathcal E)}{H_1H_2}
```

by [KMY, Definition 2](https://arxiv.org/pdf/2404.14628v2#page=14), with product measure on pairs. The graph estimates of their §9 give

```math
q(G)\ll y^2
```

and also $`q(G)\ll y^2\exp(-At/z)`$ or $`q(G)\ll y^2 t^{-A}`$ on the respective exceptional tests, for any fixed $`A>1`$. We verify the application to different sides in §2.

The quality bound gives (2) at $`\epsilon_0=\tau/(2+\tau)`$ on taking the $`(2+\tau)`$-th root after multiplying by $`(H_1H_2)^{1+\tau}`$. Take $`\epsilon_0<\epsilon`$, then raise this estimate to the power $`(1-\epsilon)/(1-\epsilon_0)`$ and use $`\mu(\mathcal E)\le H_1H_2`$ for the remaining exponent. Taking $`A`$ large enough in terms of $`C,\epsilon,\tau`$ gives the asserted exceptional savings too.

## 2. The role of the two vertex sets

We follow [KMY §9](https://arxiv.org/pdf/2404.14628v2#page=16), replacing the two initial copies of the same set by $`V,W`$. Their Propositions 8.1–8.3 and Lemmas 8.4–8.6 already concern arbitrary finite bipartite GCD graphs. Use the notation and constants of their §8. Take positive edge mass, the other case being immediate.

**Final counting step.** Proposition 8.3 handles primes up to $`C_6`$ at bounded loss. Iterating Propositions 8.1 and 8.2 and applying Lemma 8.6 gives a final graph $`G'`$ with no unaccounted gcd prime, quality at least a constant times the original, and relative neighbor mass at least $`\delta'/2`$ at each vertex for its new density $`\delta'`$. With $`a,b`$ the products specified by the two lists of prime exponents in $`G'`$, every edge $`(v,w)`$ has $`a\mid v,b\mid w`$ and $`\gcd(v,w)=g:=\gcd(a,b)`$. Write $`w_0`$ for the largest right vertex, $`v_*(w)`$ for the largest neighbor of $`w`$, and restrict to edges whose left endpoint neighbors $`w_0`$.

This restriction retains at least a $`\delta'/4`$ fraction of the edge mass, by applying the neighbor bound twice. On it $`D\le y`$ gives $`\psi(v)\le yg/w_0`$ and $`\psi(w)\le yg/v_*(w)`$. Consequently [KMY (9.6)–(9.10)](https://arxiv.org/pdf/2404.14628v2#page=17) apply with the same bounds, giving

```math
q(G')\ll_\tau y^2 ab
\sum_{(v,w)\in E(G')}\frac1{w_0v_*(w)}
  \le y^2\cdot O_\tau(1). \tag{3}
```

For the last inequality there are at most $`w_0/b`$ choices for $`w`$, and at most $`v_*(w)/a`$ for $`v`$ given $`w`$. This uses only the edge conditions and the separate neighbor estimates.

**Exceptional edges.** For $`L_t>1/z`$ put $`H_0=t/z`$, and for $`\omega_t>\nu\log t`$ put $`H_0=\nu\log t`$. Let $`A'=A`$ or $`A/\nu`$ respectively. Use the graph parameter $`M=\exp(4A')`$, increasing $`A'`$ if necessary. Bounded $`H_0`$ costs only a constant, so take it large enough for Lemma 8.4 or 8.5.

After the small-prime step take a quality-maximal subgraph with the same specified prime data. This cannot add any unaccounted prime or lower the quality. Iterate Proposition 8.1 while applicable and pause, including when this iteration is empty, as in [the construction on KMY page 19](https://arxiv.org/pdf/2404.14628v2#page=19). This gives a maximal graph with $`\mathcal R^\flat=\varnothing`$. It has quality $`\gg M^n q(G)`$ where $`n`$ counts its specified primes above $`C_6`$ with unequal exponents. The exponents for newly specified primes above $`C_6`$ are exact at all surviving vertices on their respective sides. If $`n\ge H_0/4`$, continue to (3), keeping the quality gain.

Otherwise Lemma 8.4 or 8.5 removes the unaccounted primes from the test at a bounded loss of quality and a factor two loss in threshold, counting only primes above $`C_6`$. Removing additionally the specified primes loses at most $`n/t`$ in the reciprocal sum or $`n`$ in the count. In particular more than one quarter of the original threshold survives on primes in neither set. No such prime can become specified in the remaining iteration, by the containment of new primes in the previously unaccounted set. Hence in (3) every edge has either $`v/a`$ or $`w/b`$ with prime reciprocal sum above $`t`$ exceeding $`1/(8z)`$, or in the count case with more than $`(\nu/8)\log t`$ primes up to $`t`$.

Use [KMY Lemma 6.2 or 6.3](https://arxiv.org/pdf/2404.14628v2#page=9) with a sufficiently large constant on this coordinate. For $`v/a`$ this saves $`\exp(-A'H_0)`$ up to constants in the bound $`v_*(w)/a`$ on the number of choices, uniformly for each $`w`$. For $`w/b`$ use the same saving in the bound $`w_0/b`$. Thus (3) gives the desired savings in both cases, completing the verification of (2).

## 3. Returning to interval lists

Apply [the two independent quantiles](overlaps.md#1-bilinear-estimates-with-several-radii) using caps $`w_1,w_2`$ and the respective mean radii. Equation (2) then has the extra factor $`(w_1w_2)^{(1-\epsilon)/2}`$ for lists with those weight caps, since the masses in the quantile argument are $`H_1/w_1,H_2/w_2`$ before multiplying by $`w_1w_2`$. The threshold change again costs only the integral of $`\min(u,v)^{-1+\epsilon}`$. This works equally for the exceptional tests. The individual displacement calculation and [the dyadic summation](overlaps.md#3-summing-all-errors) now give the last bound of (1).

Split both lists independently into [dyadic layers](variance.md#1-absolute-errors). The last bound factorizes between the two lists, so for each side separately sum

```math
\sum_w w^{(1-\epsilon)/2}H_w^{(1+\epsilon)/2}
  \ll_\epsilon H^\epsilon J_*^{(1-\epsilon)/2}.
```

Indeed use $`H_w\le H`$ up to $`w=J_*/H`$ and $`H_w\le2J_*/w`$ above, with dyadic powers $`(1-\epsilon)/2`$ and $`-\epsilon`$. Multiplying the two bounds proves (1), including the claim about absolute errors.
