# One quotient of order close to the sampled prime

[Result](README.md) · [Coincidences](collisions.md)

## 1. A simultaneous index statement

Use [the setting for larger windows](../prime-layers/choices.md#1-lists-fixed-throughout-the-process). The selected coset in the ordinary cell has a direction space $`U`$ of dimension $`r`$ and a hidden position $`Y`$ with law $`\mu`$ in the real component. The local modules and the real body are those of [the small pairing estimate](../prime-layers/short.md#1-phase-and-lattice). In particular a marginal close in total variation to uniform on a coset of a local module has exactly that module, by the defining Fourier threshold $`1/2`$. We write $`X`$ for the full process and use $`D_q`$ for dilation of both real and finite coordinates by $`q`$.

For a finite set of places $`A`$ take the invariant list $`J_A`$ of at most $`r|A|`$ primes from that setting. In every window considered, outside $`J_A`$ the label residue is independent of $`Y_A`$. We use $`J_\ell`$ at one finite place. For arbitrary finite lists $`I`$ of primes with minimum tending to infinity choose $`M\to\infty`$ sufficiently slowly and below the minimum. Put $`A_0=\{\infty\}\cup\{\ell:\ell\le M\}`$, with primes in the second set. Discard each $`q\in I`$ in $`J_{A_0}`$ or in $`J_\ell`$ for any $`\ell\le\sqrt{2q}`$. Use superscript $`+`$ for the component in $`D_q X`$.

**Lemma 1.** In [Lemma 2 on the larger windows](../prime-layers/choices.md#2-large-primes-appearing-together), with the same simultaneous conclusion off an event of probability tending to zero, we may require

```math
qK_l\subset K_l^+,\qquad
[K_l^+:qK_l]=l,\qquad l/q=1+o(1). \tag{1}
```

Here $`l>M`$ is the exceptional place there with $`q\in J_l`$. At all other finite places $`qK_\ell=K_\ell^+`$.

**Proof.** We spell out the transfer of an index statement to this particular pair of windows. In the proof of that lemma take the common configuration $`D_D X`$ with $`D=\prod_{q\in I}q`$. Use a uniform translation of its finite labels modulo $`D`$ to view the zero residues as independent uniform choices. For $`S\subseteq I`$ condition the hidden law in this common configuration on the specified residues in $`S`$. In original coordinates this is the hidden law in the projected window carried back by dilation by $`\prod_{s\in S}s`$, up to translation. Statements of containment and indices of two such marginal modules are invariant under a common change of coordinates. In particular the comparison for $`S=I\setminus\{q\}`$ versus $`I`$ is exactly that between $`K_l^+`$ and $`qK_l`$. The uniform translation argument uses the law of the entire array of comparisons. After choosing representatives for restricted digits, the extra translations in the projected windows belong to $`K=\widehat{\mathbb Z}`$ and leave the modules unchanged.

With probability tending to one every retained $`q`$ has the [one-label index](../prime-channels/posteriors.md#5-the-one-label-indices) equal to a single prime $`l`$ with $`l/q\to1`$ uniformly, as in the proof of the cited lemma. Select any one retained $`q`$ before drawing a random half $`S`$ of the label primes by independent coins. This selection may depend on the full data. Compare the restrictions at

```math
S_0=S\setminus\{q\},\qquad S_1=S\cup\{q\}.
```

By [the random subset comparison](../prime-channels/indices.md#1-a-uniformly-sampled-edge), with probability tending to one in the coordinates of the first restriction the finite tail of its hidden law is close in total variation to uniform on the integral tail. Under the further restriction it is close to uniform on an affine subcoset of that tail with the one-label index vector. This is the relative map conclusion in the proof of that comparison, also used for [the local score estimate](../prime-channels/capacity.md#4-discarding-composite-indices). Thus the two modules at $`l`$ in common coordinates have the required inclusion and index, by the Fourier threshold.

If (1) fails for any retained prime choose a failing one before the coins. With probability at least $`2^{-r}`$ they put every member of $`(J_l\cap I)\setminus\{q\}`$ in $`S_0`$. The missing restrictions other than $`q`$ have no effect on either marginal at $`l`$ in common coordinates. Indeed they may be imposed one at a time, and the same list $`J_l`$ applies after every projection. Thus in this event the comparison just proved is the failing comparison. Its probability has to tend to zero. This proves the lemma.

## 2. The digit at a pair

Use the [prime change at a pair](../prime-layers/change.md#1-pair-measure). Fix the coset index, dimension and positive rate thresholds as there. Write $`z`$ for the component $`\omega`$, the first finite label $`j`$, the displacement $`(s,a)`$ and any retained marks. Its measure $`\nu`$ counts ordered pairs per unit time of first points on $`|s|\le R`$, integrating over the components. Selection of pairs is allowed as in that result.

Sample $`\lceil\log J\rceil\le i\le J`$ with weights $`1/i`$ and let $`P=2^i`$. In $`[P,2P)`$ with $`m_i`$ primes draw distinct uniform primes $`p,q`$ in order, and draw $`b`$ uniformly among $`0,\ldots,q-1`$. Weight the measure by

```math
p\,1_{\{a\in pK\}}. \tag{2}
```

Use $`j_0`$ for the representative in $`[0,p)`$ of $`j\bmod p`$. With additions and subtractions of integers acting **only on finite labels**, form

```math
X_0=D_{1/p}(X-j_0),\qquad
X'=D_q X_0+b,\qquad X^+=D_q X. \tag{3}
```

Write subscripts $`0`$ after a comma for the first of these, primes for the second. Each of these changes acts on real components. The target has $`|s'|\le2R`$. We use the marginal bounds for (2) proved in the cited change of primes.

Here is a choice depending only on $`\omega,p,j_0`$. Among primes $`l\in[p/2,2p]`$ with $`p\in J_l`$ seek a unique one at which

```math
pK_{l,0}\subset K_l,\qquad [K_l:pK_{l,0}]=l. \tag{4}
```

On success choose a homomorphism $`\gamma_p:K_l\to\mathbb F_l`$ with this kernel, using any fixed measurable convention. This reads a linear form on $`K_l/lK_l`$. The index condition ensures existence. With $`x_f\in K_f=\prod_\ell K_\ell`$ the finite part of the phase representative, our digit is

```math
\gamma_p(x_l).
```

**Lemma 2.** Except on vanishing weighted mass the choice succeeds, $`l/p=1+o(1)`$, and

```math
\begin{aligned}
  &K_\infty'=(q/p)K_\infty,\qquad
    qK_\ell\subseteq pK_\ell'\quad(\ell\ne l),\\
  &pK_l'=q p K_{l,0}.
\end{aligned} \tag{5}
```

**Proof.** Use Lemma 1 at both ends, with $`I`$ all primes of the sampled blocks and $`M\le\log J`$ increasing sufficiently slowly. Its good event for the whole list transfers to the weighted measure at both ends by marginal control. Both primes avoid the discarded lists except on vanishing weighted mass. Also we may assume no $`J_\ell`$ for $`\ell\le4P`$ contains both. These are [the list estimates for the prime change](../prime-layers/change.md#2-the-intermediate-component), using the upper bound by product pairs even conditionally on the invariant lists.

Apply Lemma 1 at the source with prime $`q`$ and at the target with prime $`p`$. Both larger components have the modules of $`X^+`$ since $`D_pX'`$ differs from $`X^+`$ by a finite translation in $`K`$. Hence $`qK_\ell\subseteq K_\ell^+`$ everywhere and $`pK_\ell'=K_\ell^+`$ except at the target exceptional place $`l`$ where $`pK_l'`$ has index $`l`$. The real equality follows from the larger window comparison. On every place in the search for (4), $`q\notin J_\ell`$. Therefore $`K_\ell^+=qK_\ell`$ and $`K_\ell'=qK_{\ell,0}`$, the latter by restriction from $`X'`$ to the residue $`b`$ modulo $`q`$. This proves (4), its uniqueness and (5).
