# Primitive relations and their height

[Main results and proof index](README.md)

Use the [score hypotheses](README.md#2-scores-and-conditional-limits), with expected total bounded below, $`R=N`$ and $`f=d`$. For a triple put

```math
\mathbf v=(v_1,v_2,v_3),\quad \mathbf n=(n_1,n_2,n_3),\quad
G=\gcd(v_1,v_2,v_3),\quad D=\max_i v_i/G,\qquad
\mathbf a=\frac{(\mathbf v/G)\times\mathbf n}{d},
  \qquad H_*=\|\mathbf a\|_\infty.
```

Here the capital $`D`$ without subscripts is the triple height, while $`D_{ij}`$ is a signed displacement.

**Corollary 4.** On the triples in (1) of Theorem 1, suppose the distinguished pair contains a largest speed. One may instead assume that the pointwise cap on each label pair holds at all three positions. Then both the finite and limiting conclusions of Corollaries 2 and 3 apply with the exponent

```math
\log_N(D/H_*) \tag{1}
```

in place of $`\log_N d`$. For the entropy assertion for (1), assume in addition a polynomial bound on $`D`$. All conditioning and interval choices can use the original distinguished pair.

Assume now $`D\le N^{C'}`$ with $`C'`$ fixed. If $`\log_N(D/H(v_1,v_2))`$ converges in probability to zero, the conditional limit assertion applies also to $`\log_N H_*`$. For the finite assertion at $`h\to\infty`$, $`h\le\log\log N`$, it suffices that for some fixed $`B`$

```math
D/H(v_1,v_2)\le(\log N)^B \tag{2}
```

on the scored triples. The limit assertion still holds if $`\log_N D`$ is included in the mark **provided** it is given up to $`o(1)`$ in probability by the two labels alone.

In particular the assertion applies to the shortest relation height whenever a chosen shortest relation $`\mathbf a_0`$ satisfies $`\mathbf a_0\cdot\mathbf n=0`$. This is the central case in [the zero-level calculation](../triple-heights/central.md#3-subtracting-the-baseline-once). The hypotheses on scores matter here. The mixed scores in that calculation have a growing cap at one of the pairs. Uniform integrability of their total is not automatic from a cap on two pairs of labels. The corollary covers the all-winning case with a fixed cap, and other applications verifying the two score conditions.

## Proof

By [the gcd identity](../common-factors/README.md) the vector $`\mathbf a`$ is primitive integral, and it is perpendicular to both $`\mathbf v`$ and $`\mathbf n`$. In fact each entry of the cross product before division has magnitude $`|D_{ij}|\gcd(v_i,v_j)/G`$ at the complementary index. For each prime at least two of the three multipliers $`\gcd(v_i,v_j)/G`$ are units. If one multiplier is not a unit, divisibility of both normalized displacements incident with the lowest-level label by a prime power implies divisibility of the remaining displacement by that power, by eliminating the numerator at the lowest-level label. This gives the identity. Distinct centers ensure that $`\mathbf v`$ and $`\mathbf n`$ are independent. Thus whenever the shortest relation vanishes on the numerators too, it must be $`\pm\mathbf a`$.

We have

```math
\frac{\gcd(v_i,v_j)}G |D_{ij}|
  \le d H_*\le 2T D/N,
```

the upper bound by replacing $`\mathbf n`$ with $`\mathbf n-t\mathbf v`$. Outside normalized score mass $`O(e^{-h})`$ there is a pair $`i,j`$ containing a largest speed and satisfying

```math
|D_{ij}|\ge e^{-h} H(v_i,v_j)/N.
```

Indeed use the designated pair in the first case and take a union over all three pairs in the second. On each pair the number of possible positive magnitudes violating the bound is at most $`e^{-h} H(v_i,v_j)/N`$, and each costs $`O(N^{-2}N/H(v_i,v_j))`$ by the fixed-label displacement estimate and the cap. Consequently

```math
\log_N(D/H_*)=1+\log_N d+O((1+h)/\log N) \tag{3}
```

on the remainder.

The error in (3) is at most $`e^{-h+o(h)}`$ for $`h\le U`$. Thus any one bin or interval at $`e^{-h}`$ for (1) on the retained part requires only $`e^{o(h)}`$ bins for $`\log_N d`$. The proof of [the finite scores result](counting.md#2-finite-scores) applies, using bounded exponent range in the polynomial case for the entropy upper bound. For the limit, (3) gives convergence in probability of the difference to zero, and a unit translation preserves pointwise dimension.

Under (2) the additional uncertainty in replacing $`\log_N D`$ by the pair function $`\log_N H(v_1,v_2)`$ is at most $`B U/\log N`$, again $`e^{-h+o(h)}`$ throughout the stated range. This proves the finite assertion for $`\log_N H_*`$. For the limit, adjoin the approximating pair function to the mark, using the bounded range of $`\log_N H(v_1,v_2)`$ and taking a further subsequence. Conditional laws under this larger mark have pointwise dimension one by translation and reflection of (1) at each mark. On forgetting a mark component they still annihilate every set of Hausdorff dimension below one, since the new conditional laws are mixtures of the old ones.

For clarity, this last property implies lower pointwise dimension at least one almost everywhere. For a probability $`\sigma`$, if $`\sigma([u-r,u+r])>r^s`$ for arbitrarily small $`r`$, for fixed $`s<1`$, then $`u`$ belongs to a limsup of sets covered at mesh $`2^{-j}`$ by $`O_s(2^{js})`$ intervals. Indeed for $`2^{-j-1}<r\le2^{-j}`$ the triple of mesh intervals around the containing one has at least $`2^{-(j+1)s}`$ mass. The limsup has Hausdorff dimension at most $`s`$. Use countably many $`s\uparrow1`$. The upper pointwise bound at almost every $`u`$ follows as in [the proof for conditional limits](counting.md#3-conditional-limits), first restricting to bounded intervals if necessary.
