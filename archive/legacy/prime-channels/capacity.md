# At most r possible users of a hidden prime

[Overview](README.md)

Let $`p`$ denote a label prime and $`\ell`$ a finite hidden place. This chapter bounds the number of different $`p`$ which can require information at the same $`\ell`$. We work under the hypotheses of [the posterior lemmas](posteriors.md#1-conditional-independence). Here and below, probabilities at fixed environment use $`X\sim f(x)\,dx`$.

## 1. A score for a local constraint

For $`z\bmod p`$ take the supremum

```math
s_{p,z,\ell}=
  \sup_{B\subset D}
\big(\Pr(X_\ell\in B\mid Y_p=z)-2\Pr(X_\ell\in B)
  +\Pr(X_\ell\in D)-1\big). \tag{12}
```

Here $`D`$ is an affine coset of an open subgroup in $`\mathbb Q_\ell^r`$ and $`B`$ one of its affine subcosets of index $`\ell`$. The subgroups are $`\mathbb Z_\ell`$-modules by closure. We may take the supremum over compact pairs, a countable family, since intersecting any pair with expanding balls gives that index for all sufficiently large balls. The value lies in $`[0,1]`$, using expanding $`D`$ with a subcoset $`B`$ escaping to infinity for the lower bound.

A positive supremum is attained, allowing noncompact pairs. Indeed along a maximizing sequence $`B`$ has a positive lower bound on its mass for the conditional law given $`Y_p=z`$. Local absolute continuity gives a fixed compact open ball on which the intersections have positive lower Haar volume. Hence both $`B,D`$ are unions of cosets of a common fixed open lattice. To see this, the subgroup of differences of $`B`$ intersects the lattice of that ball in bounded index and thus contains a fixed power of $`\ell`$ times the lattice. Take a diagonal subsequence on the countable quotient by the common lattice. The limits of the indicators give nested affine cosets with the same positive score by bounded convergence. Their index is at most $`\ell`$ by finite witnesses, and is a power of $`\ell`$ since multiplication by $`\ell`$ sent the larger difference group into the smaller one throughout. Index one gives nonpositive score. This proves attainment. One may also choose a maximizer measurably by this proof, using a measurable maximizing sequence and successive decisions whether a given bit occurs infinitely often in the restricted sequence.

An optimizer stays optimal after **every** restriction on labels of modulus coprime to $`p`$, with the score unchanged. Indeed all the probabilities in (12) average correctly over these other residues by label independence. Projecting the same pair gives an admissible pair there. Consequently the average of the projected optima is at least the original value. As in [§2 of the posterior lemmas](posteriors.md#2-an-invariant-of-each-label), sum over $`z`$, average over environments and apply stationarity to obtain equality. Apply Jensen to the sum of squares to get equality for each residue in the original naming of the $`p`$-labels. Now any optimizer gives the right average, hence is an optimizer separately at every residue.

## 2. A dimension bound valid in each environment

Put $`\epsilon=1/(10(r+1))`$. Call $`p`$ active at $`\ell`$ if some $`z`$ has $`s_{p,z,\ell}>1-\epsilon`$. Almost surely each $`\ell`$ has at most $`r`$ active primes, even allowing just one label value to witness each activity.

For otherwise choose $`r+1`$ distinct active primes and witnessing optimizers $`B_i\subset D_i`$, with labels $`z_i`$. Under any conditioning on other labels, the probability of $`D_i`$ is at least $`1-\epsilon`$ and that of $`B_i`$ at most $`\epsilon`$. If one then fixes label $`i`$ to $`z_i`$, the probability of $`B_i`$ is at least $`1-\epsilon`$. These bounds follow term by term from (12) and the optimizer property.

Thus $`D_*=\bigcap_i D_i`$ has unconditional probability at least $`1-(r+1)\epsilon`$. The $`B_i`$ have nonempty common intersection by conditioning on all the specified labels. Each $`D_*\cap B_i`$ is then a subcoset of index $`\ell`$ in $`D_*`$, since it is nonempty and its unconditional probability is too small to be all of $`D_*`$. Taking a point of the common intersection as origin, these are kernels of nonzero linear forms on the difference module of $`D_*`$ modulo $`\ell`$. That vector space over $`\mathbb F_\ell`$ has dimension at most $`r`$. Indeed lifts of any independent family are $`\mathbb Q_\ell`$-independent, by clearing denominators and making at least one coefficient a unit in a putative relation. Consequently one of the forms, say $`i`$, lies in the span of the others. Under conditioning on just the other specified labels, the event $`D_i\cap\bigcap_{j\ne i} B_j`$ has probability at least $`1-(r+1)\epsilon`$ and implies $`B_i`$. This contradicts its upper bound $`\epsilon`$.


## 3. Passing to deterministic lists of possible users

We prove that we may condition on random lists $`J_\ell`$ of at most $`r`$ primes such that the hypotheses on the environments still hold and, almost surely, every active $`p`$ at $`\ell`$ belongs to $`J_\ell`$. Thus after this conditioning a label prime outside $`J_\ell`$ has probability zero of activity there. The point is to impose these lists before applying [the index result](indices.md), whose input moduli are fixed independently of the sampled environment.

Take the countable array $`Z`$ of activities in the source and in each projected environment, indexed by all moduli and residues, with the identity included. This uses only the intrinsic scores. One may compute projected entries in the original hidden coordinates by cutting the law to the relevant label cell, normalizing and taking the quotient label. The affine change has no effect on the scores. The array is a standard Borel random variable. For a projection to residue $`j\bmod d`$, its new array $`Z'`$ is the corresponding subarray by composition of projections. For a uniform residue the array law is stationary.

Adjoin an independent Haar point $`U\in\widehat{\mathbb Z}`$. For each $`d\ge1`$ there is a measure-preserving map on the array with this point given by

```math
T_d(Z,U)=(Z',(U-j)/d),\qquad j=U\bmod d,
```

where $`0\le j<d`$. Indeed the remaining point is independent of the residue and Haar. The maps obey $`T_d T_b=T_{db}`$. Write $`\mathcal I`$ for their common invariant sigma-field. For any fixed $`p,\ell`$ let $`h_{p,\ell}`$ be the indicator of activity in the current environment. It is invariant under every $`T_b`$ with $`p\nmid b`$ by §1.

At fixed $`\ell`$, the $`h_{p,\ell}`$ for different $`p`$ are conditionally independent given $`\mathcal I`$. In fact their individual averages along powers of $`T_p`$ converge in $`L^2`$ to their conditional expectations on $`\mathcal I`$. This is the mean ergodic theorem, since the limit remains invariant under all the other prime maps by commutation. Against a bounded invariant test the expectation of any finite product of these indicators is unchanged if one replaces just the factor at $`p`$ by its average, the others being $`T_p`$-invariant. Pass to the limit and repeat for the remaining factors. This proves the factorization. Hence

```math
J_\ell=\{p:\mathbb E[h_{p,\ell}\mid\mathcal I]>0\}
```

has size at most $`r`$ by §2. The countable family of lists includes all actual activities almost surely.

We check that this conditioning is legitimate on the original environments. Every bounded invariant $`V=V(Z,U)`$ is a function of $`Z`$ alone up to null sets. Indeed put $`\bar V(Z)=\int V(Z,u)\,du`$. By invariance its conditional expectation given $`Z`$ and $`U\bmod d`$ is $`\bar V(Z')`$. This has the same law as $`\bar V(Z)`$, so the two conditional expectations agree by equality of squared norms. Let $`d=n!`$ and use martingale convergence. This proves the assertion. Thus the lists $`J_\ell`$ depend only on $`Z`$, and are preserved by each projection to each residue by invariance and uniform residue sampling. The original and projected representatives have the same law and the same lists in their coupling, so the conditional laws given the lists satisfy the same hypotheses. All the countably many comparisons can be disintegrated simultaneously.

## 4. Discarding composite indices

Fix any conditional law from §3 for which these conclusions hold. Delete all label primes $`p`$ for which $`p\in J_\ell`$ for some $`\ell\le\sqrt{2p}`$. The deleted primes have finite reciprocal sum, since among $`P\le p<2P`$ there are at most $`2r\sqrt P`$ of them.

For any finite list of remaining primes with the minimum tending to infinity, use the vectors $`v_p`$ from [the one-label lemma](posteriors.md#5-the-one-label-indices). We claim that with probability tending to one the following holds for **every** realized label. For each prime $`\ell`$ with $`(v_p)_\ell>0`$ we have

```math
s_{p,Y_p,\ell}\ge1-o(1). \tag{13}
```

Here the notation $`Y_p`$ uses the label prime itself as modulus. To see this, choose the first failure at a prescribed positive tolerance, including a choice of the offending $`\ell`$. Use the two endpoints of [the random subset comparison](indices.md#1-a-uniformly-sampled-edge) at that $`p`$. At the first endpoint the unconditional integral tail is close to uniform, and the conditional law at the specified $`p`$-label is close to the low marginal times the uniform law on a coset with index vector $`v_p`$. The local coset at $`\ell`$ is contained in some subcoset of index $`\ell`$ of the integral module. Use this pair in (12). Its score is at least $`1-2/\ell-o(1)`$ and the score transfers back by §1. This proves (13) since $`\ell>M\to\infty`$. We can let the tolerance tend to zero sufficiently slowly.

In particular every prime divisor of $`Q_p=\prod_\ell\ell^{(v_p)_\ell}`$ has $`p\in J_\ell`$. Since $`Q_p/p\to1`$ uniformly at the realized labels by (6), the deletion implies that every $`Q_p`$ is a **prime** with high probability. Otherwise it would have a divisor at most $`\sqrt{2p}`$. This conclusion allows arbitrary lengths for the finite lists.
