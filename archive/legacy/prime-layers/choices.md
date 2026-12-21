# Simultaneous control of the larger windows

[Result](README.md) · [Small pairings](short.md) · [Changes of prime](change.md)

## 1. Lists fixed throughout the process

Use the [full extension](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor) with the [ordered cosets](../prime-weyl/phases.md#2-ordering-on-the-full-extension). Let $`X`$ denote this configuration, including its order, and $`D_b`$ the simultaneous dilation by a positive rational $`b`$. Fix a coset index and work on the event that its dimension is $`r`$ and that the rate thresholds of [Lemma 1](short.md#2-a-count-in-a-time-interval) hold. This event is invariant under all translations and positive rational dilations. Condition on it if its probability is positive. All component data below are for the real translation action. We compute the hidden data in the ordinary cell with finite coordinates in $`K=\widehat{\mathbb Z}`$.

At a typical point of the coset in an ergodic component let $`Y`$ be the hidden position, with law $`\mu`$, and $`\lambda\in K`$ its finite label. As in [the hidden partition](../prime-hidden/partitions.md#1-a-partition-by-residues), $`\lambda`$ is Haar in each component and is a function of $`Y`$. Passing to $`D_{1/d}X`$ in the ordinary cell conditions on $`\lambda\equiv0\bmod d`$ and divides the hidden position by $`d`$ up to translation. The same description for other residues follows by translating the finite coordinates in $`K`$ first. These laws are stationary for every residue projection by full-space invariance. A typical marked component projects to an ergodic component in the ordinary cell. The identifications of hidden laws use uniqueness up to translations in the [joint lift](../tight-erosion/pairs.md#1-selecting-cosets).

For a finite set $`A`$ of places say that a prime $`p`$ uses $`A`$ if $`\lambda\bmod p`$ and $`Y_A`$ are statistically dependent within the component. Almost surely the number of such primes is at most $`r|A|`$ by [the dimension bound](../prime-rank/README.md#1-the-theorem). We claim there exist lists $`J_A`$ of at most $`r|A|`$ primes each, unchanged under translations and positive rational dilations, containing every user. Use $`J_\ell`$ for a single finite place.

Here is the argument, adapted from [the deterministic lists construction](../prime-channels/capacity.md#3-passing-to-deterministic-lists-of-possible-users). Write $`h_p`$ for the indicator of use of $`A`$ at $`p`$. It depends on the real component, is unchanged by finite translations in $`K`$, and is unchanged by $`D_d`$ for all integers $`d`$ coprime to $`p`$. Indeed the [invariant posterior law](../prime-channels/posteriors.md#2-an-invariant-of-each-label) preserves dependence under projection to every other prime and we can invert dilations. By the mean ergodic theorem the averages of $`h_p(D_{p^j}X)`$ over $`1\le j\le n`$ converge in $`L^2`$ to its conditional expectation $`h_p^*`$ on the joint invariant field of all dilations. The limit for the single dilation is also invariant under every other prime dilation by commutation. This limit is unchanged by translations in $`K`$, since $`p^j K\subset K`$, and hence by all finite translations by conjugation. It remains invariant under real translations as well.

The $`h_p`$ are conditionally independent over the joint dilation invariant field. Test any finite product against a bounded invariant function, and replace one factor by its averages and then by its limit. All other factors are invariant under this averaging. Repeat to obtain the claimed factorization. Thus $`J_A=\{p:h_p^*>0\}`$ has size at most $`r|A|`$ by the original bound. Almost surely all users belong to it, proving the claim. These statements are simultaneous for the countably many finite sets and rational dilations, and hold almost surely under each fixed translation.

## 2. Large primes appearing together

Take any sequence of nonempty finite sets $`I`$ of primes with $`\min I\to\infty`$. We will use $`D_q X`$ for every $`q\in I`$. Use a cutoff $`M\to\infty`$ sufficiently slowly, always below $`\min I`$. Put $`A_0=\{\infty\}\cup\{\ell:\ell\le M\}`$, using finite primes in the second set. Discard from consideration the primes $`q\in I`$ in $`J_{A_0}`$ or in some $`J_\ell`$ with $`\ell\le\sqrt{2q}`$. In a dyadic block $`[P,2P)`$ this discards at most

```math
r|A_0|+2r\sqrt P. \tag{3}
```

Write $`\mu^+`$ for the hidden law in $`D_qX`$, and $`\mu^0`$ for its conditional law given $`\lambda=0\bmod q`$. These are in the same coordinates. Thus $`\mu^0`$ is a translate of the image of the source law $`\mu`$ under multiplication by $`q`$. Use superscript $`+`$ for the local bodies of $`\mu^+`$, with dependence on $`q`$ implicit.

**Lemma 2.** With probability tending to one, simultaneously for every prime under consideration there is a finite prime $`l>M`$ with $`l\le2q`$ and $`q\in J_l`$ such that

```math
\mu^+_{A_0}=\mu^0_{A_0},\qquad
K_\infty^+=qK_\infty,\qquad
K_\ell^+=q K_\ell\quad(\ell\ne l). \tag{4}
```

Moreover $`\mu^+`$ gives mass $`1-o(1)`$ to a single coset in the coordinates $`\ell>M,\ \ell\ne l`$ of the product of the $`K_\ell^+`$ there. The prime $`l`$ need not be $`q`$.

**Proof.** The low equality follows from $`q\notin J_{A_0}`$. This includes the assertion on the real body and that on each finite low place. The simultaneous conclusions at high places use the [one-label indices](../prime-channels/posteriors.md#5-the-one-label-indices).

For details let $`D=\prod_{q\in I}q`$ and consider $`D_D X`$. Its law is the original one. In this common larger window the labels to use are zero at all primes in $`I`$. For the posterior tests they have the law obtained by using an independent uniform residue modulo $`D`$. Indeed add an independent random integer in $`[0,D)`$ to the finite coordinates of this process. This preserves its law and permutes label names while leaving the law of the hidden positions unchanged up to translation. Testing zero in the translated process tests a uniform residue in the initial one. On projecting to $`D_qX`$ we are conditioning at every prime in $`I`$ other than $`q`$. The law of the log posteriors at the specified $`q`$-label is unchanged by that projection, and the index tests transfer with it by [posterior invariance](../prime-channels/posteriors.md#2-an-invariant-of-each-label).

In particular take $`A`$ a random set of primes above $`M`$ chosen by independent fair coins. For $`M`$ sufficiently slow the following holds with probability tending to one, simultaneously for all $`q`$. There is a positive integer $`Q`$ with prime divisors above $`M`$ and $`Q/q\to1`$ such that in $`D_q X`$

```math
\log\frac{d\mu^0_A}{d\mu^+_A}(Y_A)
  =\sum_{\ell\in A}v_\ell(Q)\log\ell+o(1) \tag{5}
```

in probability for $`A`$ and $`Y\sim\mu^0`$, uniformly over those $`q`$. This is (6) of the one-label result since the density ratio is $`q`$ times the posterior probability of the specified value. For every prime divisor $`\ell`$ of $`Q`$, the label at $`q`$ uses $`\{\ell\}`$. This follows for all the specified labels by [the local score bound (13)](../prime-channels/capacity.md#4-discarding-composite-indices) in the common window. Its proof before discarding composite indices applies to all labels in the finite set. Indeed it uses the one-label estimate and the random edge comparison for that same set. A score close to one implies dependence by its definition, since independence would give a nonpositive score for every candidate. Hence $`q\in J_\ell`$, and for the primes under consideration (3) forces $`Q`$ prime, say $`Q=l`$.

When $`l\notin A`$ the right side of (5) tends to zero. Consequently

```math
\mathbb E_A[1_{\{l\notin A\}}
\|\mu^0_A-\mu^+_A\|_{\mathrm{TV}}]=o(1). \tag{6}
```

Here total variation is the supremum of differences on sets. It equals the integral of $`(1-e^{-W})_+`$ against $`\mu^0_A`$ where $`W`$ is the log density in (5). This proves (6) by boundedness. The errors remain uniform, since (5) gives a uniform bound on the probabilities of exceptional events.

Under $`\mu`$ all finite coordinates together above $`M`$ have law within $`o(1)`$ of product Haar on $`\prod_{\ell>M}K_\ell`$ with probability tending to one. This follows by $`L^1`$ approximation of the density by functions on finitely many coordinates times the indicator of the integral tail, as in [the local shape construction](../tight-erosion/windows.md#1-local-shapes). The statement is intrinsic under translations if Haar on a coset is allowed. Thus in $`\mu^0`$ we have the corresponding approximation on a coset, with modules $`qK_\ell`$, simultaneously for every $`q`$. For every $`\ell>M,\ \ell\ne l`$, (6) implies total variation $`o(1)`$ between the two individual marginals by contraction, since $`A`$ omits $`l`$ and contains $`\ell`$ with probability $`1/4`$. The Fourier threshold defining the local body gives $`K_\ell^+=qK_\ell`$ exactly, because the uniform coset has character means of modulus zero or one.

To obtain the last assertion use (6) again. Under $`\mu^0`$ the probability of missing any of the stated coset coordinates is $`o(1)`$. For a point missing even one of them, $`A`$ tests some missed coordinate and omits $`l`$ with probability at least $`1/4`$. Averaging over $`\mu^+`$ and using (6) therefore bounds its probability of missing any of them by $`o(1)`$ as well. This proves Lemma 2.
