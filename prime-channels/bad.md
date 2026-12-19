# Simultaneous validity of individual coset tests

[Statement and proof index](README.md)

We give an abstract lemma allowing the number of predictions to be arbitrarily large. A random division of the label coordinates into two groups suffices. All errors below are along a sequence with $`\gamma\to0`$.

## 1. Hypotheses and assertion

Use standard Borel spaces throughout. Allow a random context, fixed throughout any resampling. Given that context, let $`I`$ be any finite set of primes. The labels $`Y_p\in\mathbb F_p`$, $`p\in I`$, are independent and uniform. Write $`Y_S=(Y_p)_{p\in S}`$. Let $`X`$ be a further random variable in a compact abelian group $`G`$, for example a product of $`\mathbb Z_\ell^r`$ over a tail of the primes. These spaces and all tests may depend measurably on the context. Throughout, conditional probabilities mentioning labels are taken given the context as well.

For a uniformly chosen subset $`S\subseteq I`$ independent of $`X,Y`$, assume that there is a coset $`C_S(Y_S)`$ of an open subgroup of $`G`$ such that

```math
\mathbb E\big\|
\mathcal L(X\mid Y_S)-\operatorname{Unif}(C_S(Y_S))
\big\|_{\mathrm{TV}}\le\gamma. \tag{1}
```

Here and below the expectation includes the context and the subset, and the conditional law uses the actual subset. On any exceptions one may use arbitrary cosets and charge unit error. No index bound on $`C_S`$ is needed.

Independently of this random partition into two groups of labels, choose for each $`p`$ and each $`z\in\mathbb F_p`$ either no test, or a set $`B_{p,z}`$ which is empty or a coset of an open subgroup with every prime divisor of its index at least $`1/\gamma`$. The choices use only the context and the indices $`p,z`$. Require for every test included that

```math
\Pr(X\notin B_{p,z}\mid Y_p=z)\le\gamma. \tag{2}
```

**Lemma.** The probability of any failure tends to zero. In other words, with probability $`1-o(1)`$,

```math
X\in B_{p,Y_p}
  \quad\text{for every }p\text{ with an included test at }Y_p.
```

We prove a bound $`O(\gamma)`$ independent of the sizes of the index sets.

## 2. Predicting the first failure on a subset

Fix any ordering of $`I`$ and write $`\min\varnothing=\infty`$. Write $`D=D(Y,X)\subseteq I`$ for the indices at which a test is included and fails. Given $`S,Y_S`$ let $`b_S(Y_S)`$ be the first $`p\in S`$ with an included test such that

```math
C_S(Y_S)\not\subseteq B_{p,Y_p},
```

using $`\infty`$ when there is no such index. Under uniform measure on $`C_S`$, every earlier test passes, and the test at the reported index, if finite, has success probability at most $`\gamma`$. Indeed for a nonempty test the image of $`C_S`$ in the test quotient is either a point, necessarily outside the prescribed coset, or a coset of cardinality at least $`1/\gamma`$. For an empty test the success probability vanishes.

Paying the total variation error in (1) only once thus gives

```math
\Pr(\min(D\cap S)\ne b_S(Y_S))\le2\gamma=:\epsilon. \tag{3}
```

The bound is uniform over orderings chosen from the context or from independent randomness.

## 3. Two resamplings

Take two independent copies $`(Y,X),(Y',X')`$ in the same context, with failure sets $`D,D'`$. Use a uniformly random ordering of $`I`$ and a uniformly random subset $`S`$ with complement $`T`$, all independent. Put $`Z=(Y_S,Y'_T)`$, using the indicated coordinates, and sample $`W`$ from the conditional law of the extra variable given the labels $`Z`$, independently of all other data given these labels and the context. Thus $`(Z,W)`$ has the original joint law independently of the ordering and the split.

By (3) for the first copy on $`S`$, the second on $`T`$, and $`(Z,W)`$ on both,

```math
\min D(Z,W)=\min\big((D\cap S)\cup(D'\cap T)\big) \tag{4}
```

except with probability at most $`4\epsilon`$. Put $`\theta=\Pr(D\ne\varnothing)`$. With probability at least $`\theta/4`$ the union $`D\cup D'`$ is nonempty, its first index $`p`$ belongs to $`D`$ and $`p\in S`$. Indeed by symmetry the first index belongs to $`D`$ at least half the time on nonemptiness. Whenever this happens and (4) holds, $`p`$ is the first failure of $`(Z,W)`$.

Now take $`b`$ to be the first failure of $`(Z,W)`$ if it exists, using a default index otherwise. If $`I`$ is empty the conclusion is automatic in that context. Form

```math
T^*=T\cup\{b\}.
```

Resample the coordinates of $`Z`$ outside $`T^*`$ from a fresh independent label vector, obtaining $`Z^*`$. Resample the extra variable $`W^*`$ from its conditional law given $`Z^*`$ using fresh randomness.

Given $`Z,W`$ and the ordering, the distribution of $`T^*`$ is bounded by twice the uniform law on subsets, because $`T`$ was still uniform. Therefore (3) holds for $`(Z,W)`$ on $`T^*`$ with error at most $`2\epsilon`$. The same domination holds after the resampling since the original joint law with an independent subset is preserved by this resampling kernel at each fixed subset. Thus (3) holds for $`(Z^*,W^*)`$ on $`T^*`$ with error at most $`2\epsilon`$ as well. The two predictions on $`T^*`$ agree exactly, so

```math
\min(D(Z,W)\cap T^*)=\min(D(Z^*,W^*)\cap T^*)
```

except with probability at most $`4\epsilon`$. The event from the previous paragraph with both comparisons valid has probability at least $`\theta/4-8\epsilon`$ and forces $`p=b\in D(Z^*,W^*)`$.

Finally let $`p_0`$ be the first element of $`D`$ if nonempty, using a default otherwise. Compare with the experiment using $`T\cup\{p_0\}`$ instead of $`T^*`$ and the very same random inputs to the resampling kernels. On the event just considered, $`p_0=p=b\in S`$, so the experiments agree. But conditional on $`Y,X`$, the ordering and the original split with $`p_0\in S`$, the comparison experiment gives the first label $`Y_{p_0}`$ at $`p_0`$ and independent fresh labels everywhere else. Indeed the labels on $`T`$ all come from the independent second copy. Consequently the probability of a failure at $`p_0`$ in that experiment is at most $`\gamma`$ by (2). Hence $`\theta/4-8\epsilon\le\gamma`$, proving the lemma.
