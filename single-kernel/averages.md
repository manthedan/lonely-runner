# Larger products by averaging over the relation matrices

[Main results and proof index](README.md)

In the [moment formulas and application](README.md#2-moment-formulas), the following weaker side condition suffices in place of the bound on $`P`$ in (1). We also allow one more prescribed relation in each block. With $`L_*=\min_i L_i`$, require

```math
1\le s\le d-1,\qquad P\le L_*^{d-s-\eta} \tag{1}
```

for some fixed $`\eta>0`$. All other assumptions are unchanged, including divergence of the scaled lengths and a fixed positive lower bound on the volume of the matrix of unit columns of $`BZ`$. For three comparable sides in dimension three, a single relation may therefore have scaled length up to $`N^{2/3-\varepsilon}`$ for any fixed $`\varepsilon>0`$.

We use the [qualitative Bessel inequality for box norms of Tao and Ziegler, Theorem 1.24](https://arxiv.org/pdf/1603.07815#page=14). In the proof below the box norms are averaged over the entire matrix parameter in a frame. Only a power separation between the side length and the available translation step is needed.

## 1. Changes to the frame bounds

Retain $`D=d+1`$ and put $`R=d-s\ge1`$, $`S=P^{1/R}`$. The proof of [the transverse lattice lemma](geometry.md#1-a-typical-transverse-lattice) only needs $`D-b-s\ge1`$ for each application with $`b`$ initial fixed columns. Apply it with $`b\le1`$, or with $`b\le2`$ when omitting the last random column. The estimates of [Geometry §3](geometry.md#3-one-prescribed-value) for zero or one prescribed value still hold since $`S=o(L_*)`$. In [Frames §3](frames.md#3-sieving-the-matrices) the kernel rank is $`R_0=R+1\ge2`$, so the parameter length $`T_i`$ there is at least $`L_i^{1/R_0}`$, which still bounds the number of large prime candidates by a constant. Every other part of the unfolding and mass comparison applies with the new parameters. In [Transfer §2](transfer.md#2-smoothing-in-the-subtorus) one still has $`P=o(N)`$ by (1). The single-form approximation and all transfer steps thus remain valid once we prove cancellation in [the affine sum](colors.md#2-the-affine-sum) **on average over $`W`$**.

## 2. The distribution of the available steps

Start with two fixed independent integral columns $`u,v\in\mathbb Z^D`$ in the linear coordinates. On good $`W`$ as in the frame proof, choose a shortest nonzero integral vector $`x`$ in

```math
H_{(W,v)}=\ker(W,v)^T\cap\mathbb Z^D
```

and put $`q=u^T x`$. Fix any tie rule. We have $`|x|\asymp S`$ and hence $`|q|\ll S`$. With $`W`$ drawn uniformly from the full product box, for any integer $`n`$ we claim

```math
\Pr(W\text{ good},\ q=n)\ll 1/S. \tag{2}
```

Include in goodness the conclusions of the transverse lemma for both $`(v,W)`$ and the shorter blocks below. This discards an arbitrarily small proportion.

To prove (2), write $`W'`$ for the first $`s-1`$ columns and $`M=M_s`$, $`P'=P/M`$. Condition on $`W'`$. In the lattice $`H_{(W',v)}`$ of rank $`R+1`$ use a basis matrix $`A`$ whose singular values are comparable to $`S_0=(P')^{1/(R+1)}`$. The vector $`x=Aa`$ for a primitive integer $`a`$ with $`|a|\asymp S/S_0`$. The number of potential $`x`$ with $`u^T x=n`$ is

```math
O(S^R/P').
```

Indeed they belong to a translate of $`H_{(W',v,u)}`$, of rank $`R`$, covolume comparable to $`P'`$ and covering radius $`O((P')^{1/R})=O(S)`$. This reasoning includes the empty initial block.

For each candidate $`a`$, the vector $`A^Tw_s`$ has size $`O(M S_0)`$ and point probabilities $`O((M S_0)^{-(R+1)})`$, by (2) of [the projection calculation](geometry.md#appending-one-column). The condition $`x^T w_s=0`$ says it belongs to the hyperplane perpendicular to $`a`$. As in that calculation, the cost is

```math
O\big(1/(M S_0 |a|)\big)=O(1/(M S)).
```

Here $`|a|\ll S/S_0=(M S_0)^{1/R}\ll M S_0`$, so the primitive hyperplane count applies even if $`R=1`$. Multiplication by the number of candidates proves (2) because $`S^R=P'M`$.

In a matrix class of level $`l`$ with the distinguished argument $`Tu/b_0`$ and another argument $`Tv`$, the translations now use rows $`l b_0 n_i x^T`$ with

```math
|n_i|\le\rho L_i/S,
```

where $`\rho>0`$ is small and fixed. Their entries are $`O(\rho L_i)`$ with constants fixed before $`\rho`$, and the increments at the distinguished argument are $`l q n_i`$. They fix the other argument and preserve the class.

Include offsets by the same case split as in [Geometry §2](geometry.md#2-translations-preserving-a-second-column). If the two linear forms alone are needed use (2). If only one nonzero linear form is required after eliminating the offsets, take any fixed independent second linear column to kill in addition. Clearing fixed denominators multiplies the step by a fixed nonzero integer, preserving (2) with altered constants. If one can move the distinguished argument by offset entries alone, one gets a full progression with fixed nonzero step and ranges $`|n_i|\le\rho L_i`$. Thus for every other form the allowed increments are either a full progression of this kind or a progression

```math
Q_{W,\nu}=\{q_\nu(W)n: |n_i|\le\rho L_i/S\}
\tag{3}
```

with $`|q_\nu(W)|\ll S`$ satisfying (2). We may discard $`q_\nu(W)=0`$ at cost $`O(1/S)`$ or count multiplicities in the progression.

## 3. Progressions from independent matrices

Use the fixed linear encoding $`\iota`$ of [the Gowers argument](colors.md#3-reduction-to-ordinary-gowers-norms) into a prime field of order $`p_*\asymp N`$, enlarging its fixed box as needed below. Each increment family is a symmetric progression of rank at most $`d`$ there with its coefficient multiplicities. Write $`Q_{W,\nu}`$ also for the encoded progression, including the fixed-step case. Dilation by a positive real constant below one means reducing the bounds on the integer parameters by this factor, leaving the step vectors unchanged.

Choose a fixed power of two $`t\ge4`$ so large that

```math
S^{1/(t-1)}=o(L_*/S)
```

by (1). Use independent matrices $`W_1,\ldots,W_t`$ sampled uniformly from the good primitive matrices in the box. The same estimates apply on any subfamily of density bounded below in that box. In particular the whole good primitive set has this property once the exceptional proportion is small, by the primitivity sieve in [Frames §3](frames.md#3-sieving-the-matrices). Conditioning on such a set changes constants in (2) by at most a bounded factor.

For fixed $`0<\lambda\le1`$ and any fixed choices of other forms $`\nu_1,\dots,\nu_t`$, consider the multiset sum

```math
\sum_{i=1}^t \lambda Q_{W_i,\nu_i}.
```

For any fixed exceptional probability $`\varepsilon>0`$, except on a set of tuples of probability at most $`\varepsilon`$, its probability density relative to the uniform measure on the field is bounded by a constant depending on $`\rho,\lambda,\varepsilon`$ and the fixed data. If one progression has fixed nonzero step and full ranges, this follows from its own point probabilities and convolution.

Otherwise let $`q=(q_{\nu_i}(W_i))_{1\le i\le t}`$. The independent entries have size $`O(S)`$ and point probabilities $`O(1/S)`$, so its law is dominated by a bounded multiple of the uniform integer box law. Apply [the transverse lemma](geometry.md#1-a-typical-transverse-lattice) to this single random column in dimension $`t`$. Except on the allowed exceptional probability its orthogonal integer lattice has rank $`t-1`$, covolume $`\asymp S`$ and covering radius $`O(S^{1/(t-1)})`$. In coordinate $`j`$ of the original index box, the number of representations of each sum by $`t`$ parameters of size at most $`\lambda\rho L_j/S`$ is then

```math
O_{\varepsilon,\lambda,\rho}
\big((L_j/S)^{t-1}/S\big)
```

by counting fundamental cells on the corresponding affine hyperplane. Thus the probability of one value is $`O_{\varepsilon,\lambda,\rho}(1/L_j)`$. The choices for different coordinates are independent at fixed $`q`$, so a whole vector has probability $`O_{\varepsilon,\lambda,\rho}(1/N)`$. All sums lie in the enlarged fixed encoding box, which proves the density bound. The box can be chosen before the exceptional probability in this argument, since the maximum step constants were fixed in §2. By a finite union bound the conclusion can hold for all the $`j_0^t`$ choices if there are $`j_0`$ other forms in the test.

## 4. Iterating the box norm estimate

We replace the pointwise last estimate of [Colors §3](colors.md#3-reduction-to-ordinary-gowers-norms). Take $`j_0\ge2`$ other forms, including dummy factors as needed. The preceding Cauchy–Schwarz steps there work with the increments just constructed. After extending the uniform base sum to the entire field we have the box norm of the encoded residual $`R_N`$ along $`Q_{W,1},\ldots,Q_{W,j_0}`$ raised to the power $`2^{j_0}`$. In this convention each direction uses two independent samples in its multiset progression, exactly as in (2) of [the affine argument](colors.md#2-the-affine-sum). Normalize $`R_N`$ to be bounded by one. To conclude cancellation in average absolute value, it suffices by Hölder to show that the average of this box norm tends to zero over good primitive $`W`$.

Here is the use of [Tao and Ziegler, Definitions 1.9–1.10 and Theorem 1.24](https://arxiv.org/pdf/1603.07815#page=14). Use the additive prime field acting by translations on itself with uniform probability. For a finite family of tuples of $`j`$ bounded-rank symmetric coset progressions, vanishing of the average box norm follows if for every fixed $`0<\lambda<1`$ the following average tends to zero. Sample two tuples independently and form the $`j^2`$ directions given by all pairwise sums of one progression from each tuple, both with parameter bounds scaled by $`\lambda`$. Average the box norm of the same function in these directions. Indeed for each fixed $`\lambda`$ the hypothesis of their theorem with tolerance $`\lambda`$ holds eventually, and its conclusion tends to zero as $`\lambda`$ does. Ranks and numbers of directions are bounded independently of the family size. Repetition is permitted by using labeled indices.

Iterate this implication $`\log_2 t`$ times. The final tuples are indexed by $`t`$ independently sampled matrices. Their directions are the sums of §3 with a common fixed dilation equal to the product of the intermediate dilations. This follows since the parameter list of a sum concatenates the two parameter lists, with all multiplicities retained. For each prescribed sequence of dilations, outside an arbitrarily small exceptional probability all these sums have bounded density by §3. The differences of two samples in each direction therefore have uniformly bounded absolute Fourier sums by Parseval. The same Fourier expansion as in [the original Gowers estimate](colors.md#3-reduction-to-ordinary-gowers-norms) bounds this final box norm by a constant times the ordinary $`U^{j_0^t}`$ norm of $`R_N`$. This tends to zero by the cyclic inverse theorem used in the color decomposition. On the exceptional tuples the norm is at most one. Taking the exceptional probability to zero proves vanishing at the final stage, hence also at each earlier stage by the quoted implication. All these arguments use fixed $`\rho`$ and fixed goodness constants. Let $`\rho`$ decrease to zero after the limit in $`N`$.

This proves the required cancellation in average absolute value. The fixed number of residue classes and the bounded total normalization in (3) of [Frames](frames.md#2-the-unfolding) permit the same conclusion for the original integrals. Thus all the reductions of [Transfer](transfer.md) apply, proving the extension.
