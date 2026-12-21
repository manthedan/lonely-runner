# Substituting a product for one prime

[Results](README.md) · [Multiplicity](multiplicity.md) · [Concentration](concentration.md)

## 1. Agreement estimates

Use the [pair data](README.md#1-setting) and write $`d\zeta=d\nu(z)\,d\sigma_z(x)`$, taking any fixed window $`|s|\le R`$. We only use the following estimates on such windows, also with $`R`$ doubled. The ordinary law $`\lambda`$ of the component $`\omega`$ is taken before counting pairs. Thus the $`\omega`$ marginal of $`\zeta`$ is absolutely continuous for $`\lambda`$. The $`a`$ marginal is bounded by a constant times Haar law on $`K`$, by the product factorial pairs.

Let $`J`$ be a large integer and put

```math
T_*=2^{J+1},\qquad H=\log\log T_*,\qquad
I_*=\{p\text{ prime}:H^2\le p\le T_*\},\qquad
A_*=\{p\in I_*:a\in pK\}.
```

Then $`|A_*|/H`$ tends to one and is bounded in all fixed moments, by the Haar domination and independence at distinct primes under Haar.

For fixed $`k\ge1`$ let $`\mathcal B=\mathcal B(\omega,j)`$ be a measurable choice of ordered $`k`$-tuples of distinct primes of $`I_*`$. We use

```math
\sum_{(p_1,\ldots,p_k)\in\mathcal B} (p_1\cdots p_k)^{-1}
  =o_{\Pr}(H^k)\quad\Longrightarrow\quad
\int |\mathcal B\cap A_*^k|\,d\zeta=o(H^k). \tag{3}
```

Here the probability on the left is for $`d\lambda(\omega)\,dj`$ with Haar probability $`dj`$ on $`K`$. This is the [rare tuple estimate](../phase-spans/rarity.md#3-several-primes), using also §2 there for $`k=1`$. Its proof is unchanged for the extra phases given here. Indeed [the conditional agreement test](../phase-joint/tests.md#2-the-agreement-test) gives the same bound on the Haar cost with those phases known, and their joint law with the tested phase at a residual first site has the same product Haar domination in the sense of absolute continuity [used in that test](../phase-lists/prediction.md#3-the-number-of-accepted-profiles). This is where the residual first site is needed.

In particular (3) applies to any test of failure at the tuple with probability tending to zero uniformly for prescribed tuples under $`\lambda\times dj`$. Sum those probabilities with the displayed weights and use Markov's inequality.

## 2. The two samples

Fix $`0<\delta<1`$ and an integer $`k\ge2`$. Choose

```math
0<a_1<b_1<a_2<b_2<\cdots<a_{k-1}<b_{k-1}<a_k=\delta.
```

Sample $`i`$ from $`\lceil J^\delta\rceil,\ldots,J`$ with probabilities proportional to $`1/i`$ and put $`P=2^i`$. Choose $`p`$ uniformly from the primes of $`[P,2P)`$, with weight

```math
p1_{\{p\mid a\}} \tag{4}
```

on $`\zeta`$. Here $`p\mid a`$ abbreviates $`a\in pK`$. Thus each prime in these blocks has total coefficient $`\asymp_\delta 1/H`$ on its agreement event, by the prime number theorem. The averaged weight is bounded in all fixed moments under the pair measure.

At fixed $`i,p`$ select uniformly a product

```math
q=q_1\cdots q_k\in[P,2P),\qquad q_j\text{ prime},\qquad
J^{a_j}\le\log q_j\le J^{b_j}\quad (j<k).
```

In particular $`\log q_k\gg J^\delta`$ and the factors are distinct in increasing order for large $`J`$. Counting the last prime by the prime number theorem at each fixed choice of the other factors, then summing their reciprocals by Mertens' theorem, gives for the number of products

```math
M_i\asymp_{\delta,k} P H^{k-1}/i. \tag{5}
```

Here and below include dependence on the chosen intermediate exponents in these constants.

With $`j_0\in[0,p)`$ representing the first label modulo $`p`$ and $`b`$ uniform among integers in $`[0,q)`$ use the change on the full process $`X`$

```math
X_0=D_{1/p}(X-j_0),\qquad X'_q=D_q X_0+b. \tag{6}
```

Here $`D_t`$ dilates both real and finite positions by a positive rational $`t`$ and the additions or subtractions shift only finite labels. Thus

```math
j'=(q/p)(j-j_0)+b,\qquad (s',a')=(q/p)(s,a).
```

For fixed branch parameters the data map bijectively on the specified residue and divisibility pieces, ignoring the restriction of the real window. All phases are transported by multiplication by $`q/p`$ followed by a component-dependent translation. This is [the joint transport](../phase-joint/tests.md#1-transport-with-additional-observations), obtained also by composing the changes one prime at a time. It carries the conditional singular measure at the source to the one at the target.

## 3. The target measure

For prescribed $`i,p,q`$ the target measure, after (4) and averaging $`b`$, is bounded on $`|s'|\le2R`$ by

```math
p1_{\{q\mid a'\}}\,d\zeta'.
```

Indeed for fixed residues the map carries the unit window of first times to one of length $`q/p`$. The $`p`$ choices for $`j_0`$ give the same bound, while averaging over $`b`$ divides by $`q`$ and combines disjoint target residues. This is the [root interval calculation](../phase-lists/exchange.md#2-exchange-and-its-two-marginals), including the singular restriction.

Consequently for any nonnegative measurable target test $`F(z',x',q_1,\ldots,q_k)`$ the integral in this experiment is at most

```math
C_{\delta,k}\int H^{-k}
\sum_{(q_1,\ldots,q_k)\in (A_*')^k} F(z',x',q_1,\ldots,q_k)
\,d\zeta'. \tag{7}
```

Extend tests by zero for repeated primes or unsupported tuples. Indeed each product determines its block and its coefficient is at most a constant times $`P/(i H M_i)`$. The right side uses the enlarged target window.

In particular the target marginal is uniformly absolutely continuous with respect to the singular measure on that window, by the bounded moments in §1. If a bad set of primes satisfies (3) for one prime, then we may exclude it for **each** factor of the sampled product at the target. This follows using (7) and (3) for tuples, since the reciprocal sum with one bad factor is at most $`O_k(H^{k-1})`$ times the single bad sum.
