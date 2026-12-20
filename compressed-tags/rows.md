# A graph on the bases of the lifts

[Main results and proof index](README.md)

Use the scales of [Theorem 1](README.md#1-angular-estimates). We prove the following discrete version of (3).

## 1. Supported digits

Take $`\lesssim K/D^2`$ points $`z`$ at spacing $`\gtrsim D/X`$ in $`[0,1)`$. Select any triples

```math
(z,p,j),\qquad p\in\mathcal P,\quad 0\le j<p,\qquad
x=(z+j)/p.
```

Assume the multiset of selected $`x`$ has $`\lesssim1`$ points per interval of length $`1/X`$ and satisfies the [assignment bound](short.md#1-the-graph-lemma) at $`X,K`$, counting multiplicities. We claim that

```math
\sum_{(z,p,j)\ {\mathrm{selected}}}\ \
\sum_{m\asymp_*P,\ p\nmid m}|F(mx)|\le N^{-\xi}K \tag{5}
```

for some fixed $`\xi>0`$ eventually. We use positive $`m`$, since the other sign can be taken separately by conjugation of the coefficients.

Suppose on a subsequence the sum is $`\gtrsim K`$. On any sublist of $`J`$ selected triples the sum is $`\lesssim\sqrt{J K}`$, as in [Transverse Tags §3](../transverse-tags/README.md#3-from-discrete-to-continuous). Indeed $`J\lesssim K`$, $`K/Y`$ saves a power, and by projection (5) there the counts into bins of width $`\asymp1/Y`$ from all $`mx`$ have sum of squares $`\lesssim J P^2`$. The corresponding suprema of $`|F|`$ have sum of squares $`\lesssim h`$ by (6) there. Apply Cauchy.

Discard $`z`$ with fewer than a sufficiently small subpower multiple of $`D^2`$ selected pairs $`(p,j)`$. The discarded terms cost at most half the lower bound by the preceding estimate, so there remain $`\asymp_* K/D^2`$ bases $`z`$. Each now represents $`\gtrsim D^2`$ selected triples. Consequently the $`z`$ satisfy the assignment bound at

```math
X_0=X/D,\qquad K_0=K/D^2
```

by [the compression inequality](../dense-completion/assignments.md#2-compression). Indeed each arc family $`(q,U)`$ lifts to the families $`(pq,C U)`$ with $`p\in\mathcal P`$ at scale $`X`$, at cost $`\lesssim D^2 qU`$ and with all selected triples over the covered bases covered. The extra copies in the multiset are included on both sides of this count.

## 2. A degree level and its bins

Take $`T=Y/D`$ and equal bins of width $`\asymp1/T`$. Give each pair $`(z,m)`$, without any digit test, the bin $`w`$ of $`m z\bmod1`$, and denote by $`I`$ the integral branch so that

```math
|m z-I-w|\ll 1/T
```

using its center for $`w`$. The count $`A_w`$ of pairs at each bin satisfies

```math
\sum_w A_w^2\lesssim K_0 P^2,\qquad
\sum_w A_w\lesssim K_0 P. \tag{6}
```

Use the same projection at $`X_0`$ with $`K_0 P/X_0=P^2/(ND)`$ saving a power. Keep a dyadic band of $`W`$ bins with $`A_w\asymp A`$ contributing $`\gtrsim K`$ to the sum. Define

```math
\ell=W A/K_0,\qquad H=h/D^2.
```

We have $`1\lesssim\ell\lesssim P`$, since each pair allows at most $`O(D^2)`$ digits over all primes. By (6),

```math
W\gtrsim H\ell^2. \tag{7}
```

Each $`(z,m)`$ contributes at most

```math
S_w=\sum_{p\in\mathcal P}\ \sum_{k\bmod p}
  \sup_{|u|\le C}|F((w+k)/p+u/Y)|,
```

for a fixed large $`C`$. Indeed $`k=m j+I\bmod p`$ permutes the digits since $`p\nmid m`$ in (5). At any fixed $`u`$ and $`w`$, for $`i=0,1`$,

```math
\sum_{p,k}|Y^{-i}F^{(i)}((w+k)/p+u/Y)|^2
  \ll \frac D{N^2}\sum_{v,v'}\#\{p\in\mathcal P:p\mid v-v'\}
  \ll D.
```

Orthogonality in $`k`$ gives the first bound. Each nonzero difference has boundedly many prime factors in the range, while $`D\le N`$. The one-dimensional Sobolev inequality in $`u`$ and Cauchy therefore give $`S_w\ll_C D^{3/2}`$. Hence

```math
K\lesssim W A D^{3/2},\qquad \ell\gtrsim D^{1/2}. \tag{8}
```

This step needs no hypothesis on $`v\bmod p`$.

To get the reverse of (7) we recall the argument of [Terminal Tags, Transfer §1](../terminal-tags/transfer.md#1-the-level-bound), including the mean. It suffices to consider the suprema in $`S_w`$ of size at least $`1/(P C_0)`$ for a sufficiently large subpower $`C_0`$. Indeed the total cost of smaller terms after multiplication by $`O(A)`$ is $`O(W A D^2/(P C_0))`$ and can be made less than half our lower bound.

On a dyadic level with suprema $`\asymp1/L`$, $`1\lesssim L\lesssim P`$, the points $`(w+k)/p`$ lie within $`O(1/Y)`$ of $`\lesssim h L^2`$ points $`y`$ at spacing $`\gtrsim1/Y`$, by the same bound on suprema of $`|F|`$ as in §1. Each $`p,y`$ fixes $`w,k`$ up to bounded multiplicity, and $`\|p y-w\|\ll1/T`$. Thus [the centered projection estimate (3)](../dense-completion/completion.md#1-a-centered-estimate) bounds the level count over all retained bins by

```math
\lesssim D\sqrt{h L^2 W}+h L^2 W D/T.
```

The second term costs $`\lesssim A h L W D/T=K\ell L/N`$ after weighting by $`A/L`$, negligible since $`P^2/N`$ saves a power. Hence $`K\lesssim A D\sqrt{h W}`$. Substituting $`A=K_0\ell/W`$ and using (7) proves

```math
W\asymp_* H\ell^2. \tag{9}
```

## 3. Contradiction

There are $`\asymp_* K_0\ell`$ pairs $`(z,m)`$ entering these $`W`$ bins without any further restrictions. Thus $`\gtrsim K_0`$ bases $`z`$ have $`\gtrsim\ell`$ distinct such multipliers. Indeed delete bases with fewer, using a sufficiently small subpower threshold. From any $`J`$ remaining bases the number of pairs is at most $`\lesssim P\sqrt{JW}`$ by projection as in (6), forcing $`J\gtrsim K_0`$ for the whole remaining set by (9).

Use the assignment bound proved in §1. The graph on these bases has parameters

```math
N'=ND,\quad X_0=P T,\quad T=N'H,\quad
K_0=H P^2,\quad W\asymp_*H\ell^2.
```

In particular $`N,N'`$ are polynomially bounded in each other and $`P/T=P D/(Nh)`$ saves a power.

On a subsequence take all exponents to have limits.

* If $`H\lesssim1`$, each alternative of (2) gives $`P\le (N')^{3/8-\epsilon'}`$ for some fixed $`\epsilon'>0`$. Apply [Lemma 2](short.md#4-replicating-all-branches) at $`N',H`$.
* If $`H`$ grows by a power, alternative (a) allows [Dense Completion, Lemma 1](../dense-completion/README.md#1-a-graph-lemma) and alternative (c) allows [Paired Lattices](../paired-lattices/README.md#1-result). Alternative (b) cannot occur.

Each forces $`\ell\lesssim1`$, contradicting (8). This proves the discrete estimate (5).

Finally [the passage from discrete to continuous](../transverse-tags/README.md#3-from-discrete-to-continuous) applies unchanged with absolute values moved inside the sum over $`m`$. Its only scale requirement for the upper square bound is that $`K/Y`$ save a power, as in §1. The Jacobians are $`O(1/X)`$ and all samples have disjoint assigned portions of size $`\gtrsim1/X`$ each. Thus failure of (3) would give a sum $`\gtrsim K`$ in (5). This proves [Theorem 1](README.md#1-angular-estimates).
