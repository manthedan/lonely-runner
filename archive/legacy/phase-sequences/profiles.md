# Exchange of regular primes

[Theorem](README.md) · [Choosing the range](regular.md)

## 1. Two arrays

Use the measure $`\nu`$ in [the statement](README.md#1-setting) on either the original or doubled gap window. Reserve the term ordinary law for the law of components before counting pairs. Use large integers $`H`$ and $`m=m(H)\to\infty`$ with $`m=o(H)`$ and put

```math
Y=\exp(e^m),\qquad I_*=\{p\text{ prime}:Y<p\le\exp(e^H)\}.
```

Use the [subproduct array](../phase-lists/windows.md#1-the-array) on this list, retaining $`I\subseteq I_*`$ by the invariant exclusions there. We recall the precise scope of this use.

* Take the cutoff $`M\to\infty`$ sufficiently slowly with $`M\le Y^{1/4}`$ and the tolerance decreasing sufficiently slowly. Exclude users of the places up to $`M`$ and infinity and exclude $`p`$ using a place $`\ell\le\sqrt{2p}`$. The omitted reciprocal sum is $`O_r(M/Y+1/\sqrt Y)=o(1)`$ by bounded numbers of users per place. The array proof applies verbatim. It uses the one-label comparisons for finite lists with minimum tending to infinity, then the bound on users and an independent subset of the list. The displayed reciprocal estimate replaces its use of a lower endpoint $`H^2`$.
* For $`p\in I`$ write $`l_X(p)`$ for the one-label prime at label zero in $`D_pX`$, with a failure value if needed. This function satisfies exactly

```math
l_{D_v X+c}(p)=l_X(p)\quad
(v\in\mathbb N,\ p\nmid v,\ c\in\mathbb Z) \tag{12}
```

by (3) of the cited array. With probability tending to one, the entire upward array from $`X`$ at squarefree products in $`I`$ has the inclusions (4) there. Each edge multiplying by $`p`$ enlarges the scaled lattice by index $`l_X(p)`$ at that place alone. The real body scales exactly.
* Require also the array starting at $`D_{1/D_*}(X-j_*)`$ with $`D_*=\prod_{p\in I}p`$ and $`j_*`$ representing $`j\bmod D_*`$. This gives the comparisons for all restrictions to $`j`$ at subproducts, as in [the simultaneous digit argument](../phase-prefixes/quotient.md#2-simultaneous-digits). For ordinary law times independent Haar $`j`$ the starting component has ordinary law by invariance of $`I`$. Both array conclusions transfer to $`\nu`$ by [absolute continuity in the component and first label](../phase-lists/prediction.md#3-the-number-of-accepted-profiles).

We use the strengthened regularity estimate, for ordinary law,

```math
\sum_{p\in I:\ l_X(p)\ne p}1/p=o_{\Pr}(1). \tag{13}
```

Here and below failures count as unequal. To see this, use the common parent $`D_{\prod_{p\in I_*}p}X`$. By (12) the one-label indices at label zero in this parent are exactly the indices used here. At that parent [prime matching, §§1–3](../prime-channels/matching.md#1-simultaneous-hyperplane-tests) gives, with the same sufficiently slow cutoff and tolerance choices, a set of discarded primes of vanishing reciprocal weight in probability such that at every remaining prime **all** labels have one-label prime $`p`$. Indeed (16) there permits discarding every $`p`$ with $`\alpha_p>0`$ or $`q_p\ne p`$, using the notation there. The initial exceptional set in [the capacity argument](../prime-channels/capacity.md#4-discarding-composite-indices) has finite reciprocal sum given the invariant lists, so its tail is negligible as well. These estimates apply first conditionally on the lists and then unconditionally. Equivalently choose slow parameters by diagonalizing the bounded failure probabilities after integration. This proves (13).

## 2. Which primes can be moved

Independently choose an integer $`h`$ uniformly from $`[H/2,H]`$ and set $`T=\exp(e^h)`$. Discard cases where an agreement in $`I_*`$ lies outside $`I`$ or any agreement there has valuation greater than one. The loss tends to zero by the product pair bound even given the invariant lists, since the excluded reciprocal sum and $`\sum_{p>Y}p^{-2}`$ both tend to zero.

For $`p\in I`$ with $`p\le T`$ take $`e_p=1_{\{a\in pK\}}`$. Use the list

```math
\mathcal J=\{p\in I:p\le T,\ l_{X(p)}(p)=p\},\qquad
X(p)=\begin{cases}
  X, &e_p=0,\\
  X_p,&e_p=1.
\end{cases}
```

Put $`d=\prod_{p\in\mathcal J}p^{e_p}`$. On the good arrays this is the product of **all** regular agreements in $`(Y,T]`$ by (1). The eligibility of an agreement uses the downward edge, and eligibility of a nonagreement uses the upward edge.

Let $`[P,2P)`$ be the dyadic bin containing $`d`$. Form the set $`\mathcal D`$ of all squarefree products of primes in $`\mathcal J`$ lying in this bin, including $`d`$. Choose $`q`$ uniformly in $`\mathcal D`$ and $`b`$ uniformly in $`[0,q)\cap\mathbb Z`$. Use $`j_0`$ representing $`j\bmod d`$ similarly. Take

```math
X_0=D_{1/d}(X-j_0),\qquad X'=D_q X_0+b. \tag{14}
```

Then $`j'=(q/d)(j-j_0)+b`$ and $`(s',a')=(q/d)(s,a)`$.

The list $`\mathcal J`$ is unchanged **exactly**, including possible failures in its defining test. For $`p\in\mathcal J`$ the new valuation is $`1_{\{p\mid q\}}`$. Both values of the eligibility test use $`l_{X_0}(p)`$ by (12), since removing the one factor of $`p`$ when present leaves an integral translation and a multiplier prime to $`p`$. For $`p\notin\mathcal J`$ in the range, neither $`q`$ nor $`d`$ contains $`p`$. The valuation is unchanged. If it is zero, (12) again applies from $`X_0`$. If it is one, use the common starting configuration $`D_{1/p}(X_0-c)`$ with $`c`$ representing the first label of $`X_0`$ modulo $`p`$. Both projected configurations in the tests are integral translates of its dilates by $`d,q`$ respectively. This proves invariance without assuming any favorable array event.

Thus the reverse choice uses the same $`\mathcal D`$ and exchanges $`q,b`$ with $`d,j_0`$. As in [the two marginal bounds](../phase-lists/exchange.md#2-exchange-and-its-two-marginals), the clock factor $`q/d`$ in the pushforward takes weight $`1/(q|\mathcal D|)`$ to $`1/(d|\mathcal D|)`$. [Conditional phase transport](../phase-joint/tests.md#1-transport-with-additional-observations) carries $`\rho_z`$ to $`\rho_{z'}`$ by an affine map of linear part $`q/d`$. In particular

```math
|\widehat\rho_{z'}(w')|=|\widehat\rho_z((q/d)w')| \tag{15}
```

for rational rows in common coordinates. The target marginal including $`h`$ is dominated by $`\nu`$ on the doubled window times the same uniform law of $`h`$. This remains true after any further restrictions of the experiment without renormalization.

## 3. Enough replacements

We have

```math
\sum_{Y<p\le T,\ p\notin\mathcal J}1/p=o_{\Pr}(1). \tag{16}
```

Indeed outside the agreements this follows by (13), first-point absolute continuity and the uniform omissions in §1. All agreement primes above $`Y`$ cost at most $`O(\sum_{p>Y}p^{-2})`$ in expectation by Haar displacement. All conclusions with probability tending to one can use deterministic error bounds decreasing sufficiently slowly.

Fix $`0<c<C`$ and require $`T^c\le d\le T^C`$. On (16), with the indicated deterministic error bound,

```math
|\mathcal D|\gg_{c,C} P/\log Y. \tag{17}
```

Choose a fixed integer $`k>10(C+1)`$. Form a squarefree product $`t`$ of primes of $`\mathcal J`$ below $`T^{c/(20k)}`$, requiring $`t\le T^{c/10}`$. The sum of $`1/t`$ over these choices is $`\gg_{c,C}\log T/\log Y`$ by Mertens' estimate and (16). Indeed before truncating $`t`$ the normalized weights give expected $`\log t\le c(\log T)/(20k)+O(1)`$.

For each $`t`$ take $`k-1`$ distinct primes in $`\mathcal J`$ with the exponents $`\log p/\log T`$ within $`c/(100k^2)`$ of $`\log(P/t)/(k\log T)`$. Each choice has reciprocal sum bounded below by a fixed positive constant, even after avoiding earlier primes. Complete to the required bin by one more prime. Its exponent, like the first $`k-1`$ exponents, lies between $`c/(2k)`$ and $`1/2`$. The prime number theorem thus gives $`\gg P/(t\log T)`$ ordered tuples before excluding missing last primes. Avoiding the earlier primes in this last choice costs a negligible fraction.

For tuples whose last prime is missing from $`\mathcal J`$, count instead the first prime last, in the dyadic interval determined by the others. It costs at most a constant times $`P/(t\log T)`$ divided by their product. The sum of their reciprocal products is $`o(1)`$ by (16) and the bounded reciprocal sum throughout this fixed range of exponents. Thus the desired lower bound survives. Each product recovers $`t`$ from its small prime factors and is counted at most $`k!`$ times. Summing proves (17).
