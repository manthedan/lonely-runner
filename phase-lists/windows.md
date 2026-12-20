# Larger windows at every subproduct

[Theorem](README.md) · [Transport](exchange.md)

## 1. The array

Call the law of components $`\omega`$ under the conditioning in [the theorem](README.md#1-result), before counting pairs, the ordinary law. Let $`X`$ denote the full process, $`D_b X`$ the result of multiplying positions in both real and finite coordinates by a positive rational $`b`$. We write $`K_\ell(X)`$ for the finite local modules of the chosen coset, $`K_\infty(X)`$ for its real body, $`\mu`$ for the hidden law with hidden position $`Y`$, and $`a_B(X)`$ for its overlap statistic, using [the lattice conventions](../prime-layers/short.md#1-phase-and-lattice). All are component statistics, the hidden law being taken up to translation.

Write $`H=\log\log T`$ and take the list $`I_*`$ of primes in $`[H^2,T]`$. Choose $`M\le H`$ tending to infinity sufficiently slowly and set $`A_0=\{\infty\}\cup\{\ell\le M:\ell\text{ prime}\}`$. Use [the invariant lists](../prime-layers/choices.md#1-lists-fixed-throughout-the-process) $`J_A`$ of primes possibly affecting the hidden marginal on a finite set $`A`$ of places, with $`J_\ell`$ at a single finite place. These have size at most $`r|A|`$. By construction the residue at prime $`p\notin J_A`$ is independent of $`Y_A`$ within the component, and this holds after all the projections in use. Let

```math
I=I_*\setminus\left(J_{A_0}\ \cup\
  \{p:\exists\ell\le\sqrt{2p}\text{ with }p\in J_\ell\}\right).
```

The exclusions have reciprocal sum $`o(1)`$ uniformly. Indeed the first costs $`O_r(M/H^2)`$ and in each dyadic block $`[P,2P)`$ the second removes $`O_r(\sqrt P)`$ primes.

For $`p\in I`$ define $`l_X(p)`$ by taking [the one-label index vector](../prime-channels/posteriors.md#5-the-one-label-indices) in $`D_p X`$ for label zero modulo $`p`$, with cutoff $`M`$ and a common slowly decreasing tolerance. Require that it give a single prime $`l_X(p)`$, and leave the value undefined on failure. An observation we will need, even at configurations of atypical shape, is

```math
l_{D_v X+b}(p)=l_X(p)\qquad ((p,v)=1), \tag{3}
```

including matching failures. Here $`v`$ is a positive integer and $`b`$ an integer added in the finite coordinates. Indeed in $`D_{pv} X+pb`$ project to label $`pb`$ modulo $`v`$ and subtract $`pb`$ before division. This gives $`D_p X`$ and carries label zero modulo $`p`$ to itself. Apply [the exact invariance of posterior laws](../prime-channels/posteriors.md#2-an-invariant-of-each-label). Using an arbitrary representative of the prescribed residue merely translates labels. These statements hold simultaneously almost surely for the countable choices used here.

**Lemma 1.** With probability tending to one under the ordinary law, all $`p\in I`$ have a defined $`l_X(p)>M`$ with $`p\in J_{l_X(p)}`$. For every squarefree product $`v`$ of primes in $`I`$, every $`p\in I`$ with $`p\nmid v`$ and every finite prime $`\ell`$, simultaneously

```math
\begin{split}
p K_\ell(D_v X)&\subseteq K_\ell(D_{pv} X),\\
[K_\ell(D_{pv} X):p K_\ell(D_v X)]
&=\ell^{1_{\{\ell=l_X(p)\}}}.
\end{split} \tag{4}
```

Moreover, for fixed $`B\ge1`$ and all $`p\in I`$,

```math
K_\infty(D_p X)=pK_\infty(X),\qquad
a_B(D_p X)\ge a_B(X)-o(1). \tag{5}
```

Here and below the $`o(1)`$ on good events can be taken deterministic.

## 2. A random comparison

Use the common parent $`D_D X`$ with $`D=\prod_{p\in I_*}p`$. In that parent restrict the hidden law to the zero residues for a subset $`S\subseteq I_*`$. In common coordinates this is the law from $`D_{D/d_S}X`$ scaled by $`d_S=\prod_{s\in S}s`$, up to translation. This is the [comparison for one edge](../phase-digits/place.md#1-a-simultaneous-index-statement). As there a common independent uniform translation of finite labels modulo $`D`$ permits testing random uniform specified labels in the parent, because the law of the entire array is preserved. Extra finite translations in descendants leave the modules unchanged. We compare the modules in parent coordinates, thus including the indicated scaling.

Here are the two inputs from that comparison.

* With probability tending to one all the specified one-label indices for $`p\in I`$ in the parent are single primes $`l>M`$ with $`p\in J_l`$. This uses [the single-prime conclusion](../prime-layers/choices.md#2-large-primes-appearing-together) with the exclusions above. In the zero-residue array these are exactly $`l_X(p)`$ by (3).
* Choose any $`p\in I`$ before independent fair coins determining $`S`$, with access to the entire array. With probability tending to one the marginal modules at $`S\cup\{p\}`$ are contained in those at $`S\setminus\{p\}`$, with index $`\ell^{1_{\{\ell=l_X(p)\}}}`$ at each $`\ell>M`$. This is the [uniformly sampled edge argument](../prime-channels/indices.md#1-a-uniformly-sampled-edge) used in the comparison. In coordinates of the first restriction $`S\setminus\{p\}`$ its tail law is close to product Haar on the integral tail, and the further restriction gives a law close to Haar on one affine subcoset of the indicated index vector. The local Fourier threshold $`1/2`$ gives the exact modules of these cosets when the total variation errors are small. These arguments use the deterministic list $`I_*`$ throughout, allowing selection of $`p`$ from the invariant sublist. Empty choices require no conclusion.

At each finite place $`\ell`$ the restricted marginal law in parent coordinates depends only on $`S\cap J_\ell`$. Indeed impose the other restrictions one at a time after imposing these. They do not affect this marginal by the defining independence, which holds within each projection. For low places we can use the same reasoning jointly on $`A_0`$.

If (4) fails, choose a failing $`v,p,\ell`$ before the coins. The places up to $`M`$ give equality by independence on $`A_0`$, so $`\ell>M`$. Take the edge just described at $`p`$. With conditional probability at least $`2^{-r}`$ the coins on $`J_\ell\cap I_*`$ other than $`p`$ match the restrictions at this failure, namely those in $`I_*`$ not dividing $`pv`$. On that event the local comparison is the failing one. Indeed the two modules in parent coordinates at the prescribed restrictions are $`(D/(pv)) K_\ell(D_{pv} X)`$ and $`(D/v) K_\ell(D_v X)`$. This contradicts the edge estimate if the probability of any failure stays positive. Thus (4) holds with the stated simultaneous probability.

## 3. The overlap statistic

With probability tending to one, for every subset $`S`$ and every $`\ell>M`$, its marginal in the parent coordinates is close in total variation to uniform on a coset of its module, with error tending to zero uniformly. Indeed at a uniform random subset the projected configuration has the ordinary law, and this assertion for all high places there follows by [tail approximation](../prime-layers/choices.md#2-large-primes-appearing-together). The assertion is invariant under the common coordinate changes. If any subset and prime violate this bound, select them before independent coins. Matching the subset at that prime's users costs probability at most a fixed factor $`2^r`$ as in §2.

Use also the simultaneous tail control of [Lemma 2 on the larger windows](../prime-layers/choices.md#2-large-primes-appearing-together). For each $`p\in I`$ it puts all high coordinates in $`D_p X`$, except possibly one, on a coset of their product module with probability $`1-o(1)`$. The preceding individual estimate supplies that last coordinate. Thus two independent samples there have differences in every high module with probability $`1-o(1)`$ uniformly in $`p`$.

When omitting the high places in $`a_B`$, the overlap is the real normalized overlap times indicators of membership of the difference in the low modules. Its average agrees at $`X`$ and $`D_p X`$ since their low marginals on $`A_0`$ agree up to scaling and translation, including the asserted body scaling. Restoring high places can only decrease the value, and costs $`o(1)`$ at $`D_p X`$ by the preceding paragraph. This proves (5).
