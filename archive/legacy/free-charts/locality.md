# A finite change acts place by place

[Theorems](README.md) · [Conditional moments](moments.md)

## 1. The ratio of two displacements

Use a finite chart $`J`$. On the joint measure of samples and $`a\in F`$ with Haar measure, let $`b=J(a)`$. Both coordinates are marginally Haar, so almost surely each local coordinate is nonzero. In the unrestricted product of the multiplicative groups put $`u=b/a`$.

The probability law of $`u`$ given $`a`$ is constant almost everywhere. Indeed the conditional probability of any Borel test is invariant under $`a\mapsto da`$ for every positive rational $`d`$ by the chart symmetry. Such bounded functions are constant by [dilation ergodicity](../ratio-root/palm.md#2-a-one-variable-ergodicity-argument), applied with a dummy positive real coordinate. Take a countable generating family. The same argument applies given $`b`$, with possibly a different constant law.

Consequently $`u`$ is an idèle almost everywhere. For a fixed multiplier with negative valuations at infinitely many primes, Haar almost every $`a`$ would give $`ua\notin F`$. Indeed at those primes almost every integral tail has infinitely many units, by independence, and one can exhaust by factorial denominators. Apply this fact first with the product law in $`a,u`$ and then with $`b,u^{-1}`$. Reanchoring gives the assertion on almost every pair of inputs.

## 2. Local dependence

Fix a prime $`p`$, and write $`\psi(t)=\min(1,|t|_p)`$. For any compact open subgroup $`L\subset F`$ the function

```math
v\longmapsto
  \frac1{|L|}\mathbb E\int_L
\psi\big(J(z+v)_p-J(z)_p\big)\,dz
```

is continuous by local translation continuity in measure and bounded convergence. For almost every $`v`$ it equals $`\int\psi(u_p v_p)\,d\kappa(u)`$ by reanchoring and §1, where $`\kappa`$ is the law given the input. This expression too is continuous. Thus the function vanishes at **every** $`v`$ with $`v_p=0`$.

Exhaust by $`L`$ and integrate these shifts over the group away from $`p`$. By Fubini, almost surely $`J(z)_p`$ depends only on $`z_p`$ up to a Haar null set. Denote the resulting local map by $`J_p`$. It is measurable as a random element of the space of maps modulo null sets. For example integrate a bounded Borel coding of $`J(z)_p`$ against a fixed probability equivalent to Haar on the other coordinates and invert the coding. Taking all $`p`$ gives the chart as a countable tuple of such maps. The translation and dilation rules descend to each, using Haar almost every anchor for translations.

## 3. Local volumes

The same conclusions hold for the inverse by [reanchoring the inverse](origins.md#2-the-inverse-action), whose proof for the charts alone uses only their definition. Thus the two local maps at each place are inverse modulo null sets and their input and output measure classes are Haar. For the latter assertion, the inverse image under $`J`$ of a null cylinder is null, and likewise for its inverse. The other coordinates and any exhaustion by sets of finite measure may be used in this argument.

In fact each local chart takes Haar volume to a fixed multiple of Haar volume, with multiplier possibly depending on the sample. Split $`F=\mathbb Q_p\times F^{(p)}`$ into that place and the remaining restricted product. The latter map is likewise invertible modulo null sets. Both factor maps are nonsingular in both directions, and the product of their pushforwards equals the original product measure. Comparing on rectangles gives the assertion.

For $`B_p=p^{-1}\mathbb Z_p`$, the variation distance of the following probability measures tends to zero in mean as $`p\to\infty`$,

```math
(J_p)_*{\mathrm{Unif}}(B_p),\qquad {\mathrm{Unif}}(B_p).
\tag{1}
```

Indeed the first is uniform on the image modulo null sets. The portions outside the intersection, for the two measures respectively, are the fractions of $`B_p`$ carried outside $`B_p`$ by the forward and inverse maps. Their expectations tend to zero. For the forward map use §1 on the Haar probability of $`p^{-1}K`$. The exceptional fraction is bounded in expectation by $`\kappa\{u_p\notin\mathbb Z_p^\times\}`$, tending to zero by the idèle property. Use the reverse law in §1 for the inverse. The same proof holds for any choice of levels in place of $`-1`$.
