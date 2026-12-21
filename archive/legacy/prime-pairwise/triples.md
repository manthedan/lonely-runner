# The possible locations of a dependent triple

[Results](README.md) · [Pairwise independence](marks.md)

## 1. A geometric condition

Use the [carrier and marks](marks.md#1-carrier-hypothesis). The following also applies to the countable union of increasing carriers meeting that hypothesis. Almost surely, given the factor $`\mathcal B`$, the marks at every triple $`x_1,x_2,x_3`$ of distinct sites are jointly independent unless the following condition holds.

* At all but finitely many primes, the three nonzero differences have **equal valuations**,

```math
v_p(x_2-x_1)=v_p(x_3-x_1)=v_p(x_3-x_2). \tag{8}
```

Here $`v_p`$ uses the coordinate at $`p`$ of a position, with $`v_p(p)=1`$. In particular their sets of primes of positive valuation agree up to finite differences. Each such set is infinite almost surely for every pair of sites, since the pair measure is bounded by product Haar and $`\sum_p1/p`$ diverges. Indeed one can exhaust by boxes with the finite coordinates in $`n^{-1}\widehat{\mathbb Z}`$ and use independence over the primes not dividing $`n`$. The same pair bound ensures that all three differences are nonzero at **each** place simultaneously, almost surely.

This restricts dependence without assuming a fixed template for the three times or the finite coordinates. It gives no assertion of dependence for triples satisfying (8).


## 2. A weighted incidence measure

It suffices to work with one carrier $`C`$. For $`i=1,2,3`$ let $`h_i(x)`$ be a centered indicator of a mark set at $`x\in C`$, centered conditionally on $`\mathcal B`$ as in [the marks theorem](marks.md#2-a-centered-marked-measure-on-the-relative-square). For a triple of distinct carrier sites set

```math
w(x_1,x_2,x_3)=
  \left|\mathbb E[h_1(x_1)h_2(x_2)h_3(x_3)\mid\mathcal B]\right|^2.
```

In each conditional law, $`h_3(x)`$ for distinct $`x`$ are orthogonal with norms at most one by pairwise independence. Thus for fixed $`x_1,x_2`$,

```math
\sum_{x_3\ne x_1,x_2} w(x_1,x_2,x_3)
  \le \mathbb E[h_1(x_1)^2 h_2(x_2)^2\mid\mathcal B]\le1. \tag{9}
```

This is Bessel's inequality after normalizing the nonzero members of the family. The same holds in either other role.

Form the expected counting measure of ordered distinct triples with these weights. It is invariant under simultaneous translations and positive rational dilations. By (9) each two-site marginal is bounded by a constant times product Haar. Use translation invariance to write the measure in the form

```math
dx_1\,\rho(dd,de),
  \qquad d=x_2-x_1,\quad e=x_3-x_1.
```

Thus $`\rho`$ is invariant under $`(d,e)\mapsto(qd,qe)`$ for each positive rational $`q`$, and the marginals in $`d,e,e-d`$ are all bounded by constant multiples of Haar. The measure is allowed to be zero.

## 3. The ratio

Form $`r=e/d`$ coordinatewise as an element of $`\mathbb R\times\prod_p\mathbb Q_p`$. On each real half-space in $`d`$, the image of $`\rho`$ in $`(d,r)`$ equals Haar measure in $`d`$ times a fixed finite measure on $`r`$. Indeed, for any fixed Borel set of ratios the marginal restricted to that set has bounded density in $`d`$. The density is invariant by positive rational dilation since $`r`$ is unchanged. Apply the [invariant function lemma](../prime-entropy/white.md#1-invariant-functions) to a countable determining algebra of ratio sets and use measure uniqueness.

Consequently $`r_p`$ is integral for all but finitely many $`p`$, almost everywhere for this measure. For if a fixed $`r`$ had infinitely many nonintegral coordinates, then for independent Haar $`d`$ in a unit interval on the given half-line times $`\widehat{\mathbb Z}`$ there would almost surely be infinitely many such $`p`$ with $`d_p`$ a unit. Then $`e=rd`$ would fail to be an adèle. This contradicts the construction of $`\rho`$, by Fubini.

The same proof with the roles permuted shows that $`d/e`$ and $`d/(e-d)`$ also belong to the adèles. In particular $`r`$ and $`r-1`$ are units in the finite adèle ring, meaning nonzero at each finite place and of valuation zero outside a finite set. This proves (8) almost everywhere for the weighted measure.

Finally use a countable determining algebra in all three mark variables. Conditional pairwise independence implies joint independence precisely when all these centered triple moments vanish. Exhaustion by compact boxes proves the claim simultaneously for all triples. For [the recurring point application](recurrent.md#1-setting-and-conclusion) the candidate lists at decreasing atom thresholds suffice, and undoing a common finite shift preserves (8).
