# Counting the agreements on the output pair

[Main results and proof index](README.md)

Work with [the coupled selections](coupling.md). Keep the restrictions in §3 there and call the resulting measure $`\Pi`$. The output lies at a pair $`x,y`$ of ranks at most $`K`$ with two additional hits at distinct centers. In passing from each sample to the output, both anchor hits and that extension hit translate together. In particular all three signed displacements of each triangle are unchanged.

## 1. Levels at an earlier prime

For $`q\in\mathcal Q`$ put $`\alpha=\min(\nu_q(x),\nu_q(y))`$, and let $`v`$ denote the $`q`$-valuation of a selected extension label before coupling. The mass of selections with $`v<\alpha`$, integrated as in (8), is $`o(1)`$ uniformly in $`q`$. Indeed the original narrow configuration would be irregular at $`q`$, since otherwise each center has just one level and the three centers have a unique minimum. Apply [(4)](narrow.md#2-pair-measure-and-irregularity) and the rank bound.

The same conclusion holds for $`v>\alpha`$. If its mass is $`b_q`$, (9) and (11) imply a lower bound $`\gg b_q^2`$ minus $`O(\lambda+P^{-\epsilon/3})`$ for the $`\Pi`$-mass of pairs with both levels higher. At the output this forces irregularity at $`q`$ by taking these two centers and one anchor of level $`\alpha`$. By (10) and Cauchy the mass is at most

```math
O_K\big((\mathcal E_s
1_{\{\mathrm{irregular\ at\ }q\}})^{1/2}\big)
  \ll_K q^{-1/200}.
```

Here and below the bound by the center-pair integral uses the rank restriction at the output. Thus $`b_q=o(1)`$ uniformly, since the least $`q`$ tends to infinity.

## 2. New agreements

Restrict (8) to extensions of level exactly $`\alpha`$ and pairs with $`q\nmid D_{xy}`$. The latter deletion costs $`O(1/q)`$ in $`\nu`$ by [the displacement count](../gcd-primes/narrow.md#1-probabilities-at-one-pair), valid without a height restriction in (2) there. The retained mass is at least $`c/2`$ for all sufficiently large $`P`$, uniformly in $`q`$.

Choose the same anchor $`w`$ of valuation $`\alpha`$ for both samples, breaking ties by taking $`x`$. Give each retained selection the color in $`\mathbb F_q`$

```math
\frac{n_z}{z/q^\alpha}
  -\frac{n_w}{w/q^\alpha}\pmod q.
```

It depends only on a center difference and the level, so survives the shifts. Equal colors therefore give $`q\mid D_{z_1z_2}^*`$, with the star denoting the output. By (9) and (11) the mass of such pairs with $`q\nmid D_{xy}`$ is at least

```math
\frac{c^2}{8\nu(1) q}
  -O(\lambda+P^{-\epsilon/3}).
```

The error is $`o(1/q)`$ uniformly by $`\lambda=Q^{-1/2}`$ and the two blocks in [Narrow windows §1](narrow.md#1-choosing-a-narrower-window). Thus if $`M`$ counts primes in $`\mathcal Q`$ dividing $`D_{z_1z_2}^*`$ but not $`D_{xy}`$, then

```math
\int M\,d\Pi\gg h. \tag{12}
```

## 3. Inherited agreements

We may delete outputs where some $`q\in\mathcal Q`$ divides both labels and both numerators at $`x,y`$. The $`\nu`$-measure of this event tends to zero by the $`O(q^{-2})`$ bound in [Coordinates §3](coordinates.md#3-divisible-hits), so the $`\Pi`$-measure tends to zero by (10). We will justify retaining (12) after this deletion in §4.

Both triangles have at least $`h-H^{9/10}`$ agreements in $`\mathcal Q`$ common to their three displacements, and $`D_{xy}`$ has at most $`h+H^{9/10}`$ such prime factors in total. At least $`h-3H^{9/10}`$ primes work for both. For each of these primes both extensions have valuation at least $`\alpha`$. Otherwise agreement with the lower extension would force both anchor numerators to be divisible by $`q`$, and both labels already have positive valuation.

Since $`w`$ has minimum valuation among $`w,z_1,z_2`$ at this prime, the two agreements with $`w`$ imply agreement between $`z_1,z_2`$. Indeed their normalized displacement is a linear combination of the two with $`w`$ with coefficients integral at $`q`$, as in [Common prime factors (1)](../common-factors/README.md#1-the-estimates). The inherited primes are disjoint from those counted by $`M`$, so on these outputs

```math
\omega(D_{z_1z_2}^*)\ge h-3H^{9/10}+M. \tag{13}
```

## 4. Excess prime factors are rare

At narrow time let $`W`$ be the maximum of $`\omega(D)`$ over individual pairs at distinct centers, using zero for an empty maximum. For fixed $`a>0`$,

```math
s^{-2}\Pr(W\ge w)\ll \exp\big((e^a-1)h-a w\big)
  \qquad (w>0).
```

Indeed expand $`\exp(a\omega(D))`$ on each pair as the product of $`1+(e^a-1)1_{\{q\mid D\}}`$ over $`\mathcal Q`$. Sum using the ordered pair count for nonzero displacement divisible by any given product of distinct primes, at cost $`O(s^2/N^2)`$ divided by that product. This argument needs no height bound.

For any fixed $`\delta>0`$, take $`a`$ sufficiently small depending on $`\delta`$. The last probability bound decays exponentially in $`w`$ for $`w\ge(1+\delta)h`$ after multiplying by $`s^{-2}`$. So does the center-pair integral of the event. To see this split at $`R_s=\exp(\beta w)`$ with sufficiently small fixed $`\beta>0`$. Below the split pay at most $`\exp(2\beta w)`$, and above it use [(3)](narrow.md#1-choosing-a-narrower-window). Thus by (10) and the output rank restriction,

```math
\Pi(W(t_*)\ge w)\ll_\delta e^{-c_\delta w}
  \qquad(w\ge(1+\delta)h).
```

In particular the integral of $`W(t_*)`$ above $`(1+\delta)h`$ is $`o(1)`$. This justifies the deletion in §3 in (12), since $`M\le W(t_*)`$ and an event of $`\Pi`$-measure $`o(1)`$ then contributes $`o(h)`$. On the rest, (13) bounds $`M`$ by $`\delta h+3H^{9/10}`$ below the same split for $`W`$. As $`\Pi`$ has bounded mass and $`\delta`$ is arbitrary, this gives $`\int M\,d\Pi=o(h)`$, contradicting (12). This proves Theorem 1.
