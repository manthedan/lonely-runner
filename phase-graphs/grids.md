# Rows in an integral box

[Theorem](README.md) · [Weak limits](limits.md)

## 1. Rational row spaces

Use a putative interaction $`S`$ as in [the proof guide](README.md#2-proof-guide), choosing one of its indices, called the first. Use $`X`$ for the phase of this index and $`Y`$ for all other phases in $`S`$ together. Here $`X,Y`$ are variables on compact abelian groups, not the entire process. Denote their rational character spaces by $`A=U_1^*`$ and $`B=\bigoplus_{i\in S\setminus\{1\}} U_i^*`$. Write $`r=\dim A`$. Use

```math
e_{w,v}=\chi_w(X)\chi_v(Y),\qquad
c(w,v)=\int e_{w,v}\,d\rho,\qquad \rho=\rho_z.
```

All assertions below about $`\rho`$ are for almost every datum with respect to the data measure weighted by the mass of this interaction. Both $`X,Y`$ separately have Haar law.

By [Corollary 2 of Coinciding returns](../phase-coincidence/README.md#2-results) there is a partition of $`A\setminus\{0\}`$ into classes. Each class $`C`$ with zero adjoined is a rational subspace. With it we have a rational subspace $`B_C\subset B`$, formed by taking in each other row space the corresponding equivalence class with zero adjoined, using zero alone if absent, and summing these spaces directly. Thus

```math
\begin{aligned}
  B_C\cap B_{C'}&=\{0\}\quad(C\ne C'),\\
  c(w,v)\ne0,\quad w\in C &\ \Longrightarrow\ v\in B_C.
\end{aligned} \tag{2}
```

Every class in $`A`$ gives a **proper** subspace. Otherwise take a basis of the dual lattice $`\Gamma^*`$. Each row has $`(1+o(1))\log\log T_n`$ regular returns along the sequence in the corollary, passing to a further subsequence to have the counts almost surely by [the ordinary estimate](../phase-coincidence/returns.md#1-all-regular-primes). Their common intersection then has the same order. Yet at a regular prime of return a row must annihilate the designated nonzero line modulo that prime, and the whole basis cannot do so.

## 2. A dense set

Use the first lattice $`\Gamma`$ in the data. For $`t\in A`$ put

```math
f_t(Y)=\mathbb E_\rho[\chi_t(X)\mid Y].
```

**Lemma 1.** For almost every datum there are numbers $`L\to\infty`$, injective rational linear maps $`J:A\to\mathbb Q^r`$ and finite sets $`D\subset A\setminus\{0\}`$ along this sequence with

```math
\begin{gathered}
|D|\ge L^{r-o(1)},\qquad
JD\subset \mathbb Z^r\cap[-L,L]^r,\qquad
J\Gamma^*\subset\mathbb Z^r,\\
|Jw|_\infty\le O_w(L)
  \quad\text{for each fixed }w\in A.
\end{gathered} \tag{3}
```

For some $`\delta\to0`$ every $`t\in D`$ satisfies

```math
\Pr_\rho(|f_t|>1-\delta)>0. \tag{4}
```

The probability in (4) can be arbitrarily small.

**Proof.** Disclose $`Y`$ in the pair data. Use [the singular comparison for an interaction](../phase-coincidence/exchange.md#1-two-samples). Almost everywhere on our law the conditional distribution of $`X`$ given $`z,Y`$ is dominated by a finite multiple of the normalized conditional singular law from [Nearly constant characters](../phase-rigidity/README.md#1-setting). Indeed the restricted measure is dominated before disintegration. Its conditional measure is singular since $`\rho`$ is singular with Haar $`Y`$ marginal, and its conditional weight is positive almost everywhere for the restricted data. The multiple can first be bounded by any sufficiently large constant at arbitrarily small cost.

Sample a uniform prime $`p\le T`$ of agreement of the two finite labels. Write

```math
\mathcal M=p\Gamma(\mathcal X_{\{p\}}),
```

where $`\mathcal X_{\{p\}}`$ denotes the projection of the process to the first residue modulo $`p`$ followed by division by $`p`$. Except for vanishing loss we have

```math
\mathcal M\subseteq\Gamma,\qquad
[\Gamma:\mathcal M]=l=(1+o(1))p,\qquad
\lambda_1(\mathcal M)\ge p^{1/r-o(1)}. \tag{5}
```

Here use the source coordinates of [the two lattices](../phase-siegel/README.md#1-the-lattices). The inclusion and index are the [simultaneous quotient](../phase-prefixes/quotient.md#2-simultaneous-digits). For the length bound use [the one-prime calculation](../phase-siegel/short.md#1-one-high-agreement), where for every $`\kappa<1/r`$ only $`o_{\Pr}(\log\log T)`$ agreements violate the bound with exponent $`\kappa`$. Primes below $`(\log\log T)^2`$ have negligible probability.

By [the near-constant character result](../phase-rigidity/README.md#2-results) there are at least $`p^{1-o(1)}`$ distinct nonzero rows $`t`$ of bounded real norm in a fixed basis with $`|f_t(Y)|\to1`$ uniformly on the chosen rows, outside vanishing loss. In fact the cited assertion for the larger singular law gives small squared distance from a constant of modulus one and so passes to our bounded-density restriction. The rows belong to $`\mathcal M^*`$. In [the simultaneous approximation there](../phase-rigidity/concentration.md#4-simultaneous-approximation) their finite characters on the original integral cell factor through the digit, whose kernel is the completion of $`\mathcal M`$ at the exceptional place by [the digit definition](../phase-digits/place.md#2-the-digit-at-a-pair). At other places the original modules suffice.

Let errors decrease slowly and require $`p\to\infty`$, which holds in probability. For almost every fixed $`z`$ these successes thus occur along some sequence of primes, for each of which (4) holds for all the chosen rows. To see this, require a fixed error and any fixed lower prime threshold first. On the set of $`z`$ admitting no such prime and rows, success has probability zero by countability of the rows and conditional sampling of $`Y`$ with Haar law. Hence this set is null. Intersect the conclusions for countable tolerances and thresholds.

In these fixed data $`\mathcal M`$ has covolume $`p^{1+o(1)}`$. It has $`r`$ independent vectors of length at most $`p^{1/r+o(1)}`$. Indeed a cube of side $`p^{1/r+\epsilon}`$ has a translate containing at least $`p^{r\epsilon+o(1)}`$ lattice points by volume averaging.
If they were on an affine hyperplane, packing with (5) would give only $`O(p^{(r-1)\epsilon+o(1)})`$ points. Take differences and let $`\epsilon`$ tend to zero slowly. Evaluating rows on these vectors gives an injective rational map $`J`$. Taking $`L=p^{1/r+o(1)}`$ sufficiently large to bound the vector lengths and the resulting integral coordinates on the chosen set $`D`$ proves (3). This proves Lemma 1.
