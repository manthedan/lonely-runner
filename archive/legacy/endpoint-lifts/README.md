# Three-grid mixing at the linear step scale

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We give the endpoint counterpart to [three-grid mixing below the linear step scale](../triangle-lifts/README.md). The two largest steps after common division are now of size $`N^{1+o(1)}`$, including approaches from above. Conditioning on the three steps gives a cut estimate on two finite cyclic groups. A failure would produce simultaneous correlations with two shifted multiplicative characters. The boundedness of one physical test forces a large conductor, leading to cancellation by Burgess.

## 1. Product upper bound

For each of three ordered positions take a list of at most $`N`$ distinct positive integer speeds $`w`$. A hit at uniform time $`t\bmod1`$ uses

```math
N(w t-n)\in I_w
```

for an integer $`n`$ and an arbitrary interval $`I_w\subseteq[-C_0,C_0]`$, with $`C_0`$ fixed. Its center is $`n/w`$, using the common real lift of time. A mark $`p_w((w,n))`$ takes values in $`[0,1]`$ and is nonincreasing in the divisibility order of the gcd. The intervals and marks may differ by role. For a sublist $`U`$ in one role write

```math
\mu(U)=\frac1N\sum_{w\in U}|I_w|\,
\mathbb E_{n\bmod w}p_w((w,n)).
```

A score on an ordered triple of hits is nonnegative, bounded by the product of the marks and zero unless the centers are distinct. For any pair of positions and any two labels in them require the sum of scores over labels in the remaining position to be bounded pointwise by a fixed constant. The scores may depend on other hits. Assume uniform integrability of the total score when using unrestricted common factors.

**Theorem.** Consider $`N^{o(1)}`$ pairwise disjoint products of three sublists $`U_1\times U_2\times U_3`$. For each product suppose there are positive integers $`G,a_1,a_2,a_3`$ and a real number $`H`$ satisfying

```math
\begin{gathered}
H=N^{1+o(1)},\qquad
U_i\subseteq G a_i[1,N^{1+o(1)}],\qquad a_i\le H N^{o(1)},\\
(a_i,a_j)=N^{o(1)}\quad(i\ne j),\qquad
\text{at least two }a_i\ge H N^{-o(1)}.
\end{gathered}
```

Here all subpower bounds are uniform, and the data including $`H`$ may vary across products. There is no upper bound on $`G`$.

The expected total score on these products is

```math
\le\sum_{U_1\times U_2\times U_3}
\mu(U_1)\mu(U_2)\mu(U_3)+o(1).
```

If all $`G=1`$ the uniform integrability hypothesis can be dropped.

For example, uniform integrability holds when two positions count only the first label at each center in speed order, by the pair cap and [the uniform square theorem](../cluster-pairs/README.md#1-the-theorems) on enclosing centered intervals. This example is optional. The proof of the stated theorem uses only the hypotheses above.

## 2. Proof

[Cut](cut.md#1-statement) proves cancellation on the lifts of $`x=d\theta`$, using the [affine amplification theorem](../affine-amplifier/amplifier.md). [Tensor](tensor.md#1-three-narrow-grids) deduces a smooth formula for prime-weighted plane sums. Its proof separates small-denominator arcs from the two unfiltered factors. A single remaining bounded factor suffices for the cut estimate. On the arcs themselves the only surviving contribution comes from matching preimages of their central fractions.

Apply the argument of [Hits §§1–5](../triangle-lifts/hits.md#1-preparations-and-a-pair-bound) with the following parameter choices and substitution.

* Choose a fixed window $`0<\gamma<\gamma'<.001`$. The index cuts in §1 there and the common division leave all inner lengths and the two largest divided steps of size $`N^{1+o(1)}`$. For the opposite pair used in §2 there, the quantity $`R`$ is at least $`N^{1-o(1)}`$ on retained triples. Thus $`N^{2\gamma'}/R=o(1)`$ as required for the prime count. This pair is selected from the steps, with at most three choices of positions. The same weight applies to all triples containing the pair within one such family.
* The projection and mark expansions in §§3–4 there use only polynomial bounds on the divided labels, subpower divisor counts, and coprimality of the window primes to the divided steps and the auxiliary small integers. The projected single mass is unchanged. Dividing by any further factors introduced there changes each step by at most a subpower. The two primitive tests implemented by independent parity choices and the projection of common factors therefore work without further changes.
* Use [Tensor (1)](tensor.md#1-three-narrow-grids) in place of the tensor estimate in §§4–5 there, both for the smooth tensor terms and for the absolute majorant controlling discretization. The prime weights are $`1/L`$ on each retained dyadic band, with $`L`$ the full reciprocal mass of the retained window. Their contributions in the main term sum to one. The new power saving is uniform over the prime bands and absorbs all subpower losses. The normalization $`1/(N^2 H)`$ on the lattice side and $`1/(N^3|\mathbf x|)`$ in the continuous term is identical. The adjustment of $`H`$ in §5 there by a subpower factor preserves the endpoint range, so the bounds for the kernel and the Jacobian identity remain unchanged.

Summing back therefore gives the indicated products of single masses, with total positive error bounded by $`O(1/\sqrt L)+o(1)`$ with a constant independent of the choice of window. As there, first pass to the upper limit in $`N`$, then let $`\gamma\downarrow0`$ with $`\gamma'`$ fixed. This proves the theorem.

## 3. Application to the large-pair test

The [step argument on many grids](../grid-blocks/steps.md#1-step-condition) now verifies the [large-pair test (4)](../grid-blocks/local.md#2-three-tests-on-rectangles) **without** the condition (12) there. All other hypotheses of that argument, including the polynomial height bound, remain in force. In the mixed setting the full raw box lies on one grid, with its step included among the available steps.

Indeed retain the assignments and the fixed dilations in §1 there. A product contributing to the test has pairwise reduced step ratio heights at least $`N^{\delta/2}`$ as in (13), where $`\delta>0`$ is fixed in (4). Two identical steps are excluded already by this inequality. The drops in (14), rectangle restrictions and disjointness are unchanged. Use [the same separation threshold](../grid-blocks/steps.md#2-the-two-mixing-ranges), and handle the separable products by §§3–4 there, which do not use (12).

On the remaining products let $`x\ge y\ge z`$ be the steps after division by the common gcd. All pair gcds are subpower, $`x/y=N^{o(1)}`$, and $`x\ge N^{\delta/2}`$. For any fixed sufficiently small $`\eta>0`$ apply the two mixing estimates in §2 there to the products with $`x\le N^{1-\eta}`$ or $`x\ge N^{1+\eta}`$. Each gives a summed error $`o(1)`$ for the indicated class. By taking $`\eta=\eta_N\downarrow0`$ sufficiently slowly we may retain this conclusion. For instance use thresholds in $`N`$ beyond which the two errors for fixed choice number $`j`$ are at most $`1/j`$.

On the remaining products $`x=N^{1+o(1)}`$ uniformly. Apply §1 here with $`G`$ equal to the removed gcd and $`H=x`$, keeping the original marks and scores. The [two score settings](../grid-blocks/scores.md#1-lists-and-measures) meet the hypotheses.

* The original sparse election marks are nonincreasing in divisibility since losing a center persists under multiplying the numerator. This also applies after the fixed dilation. Use unit marks at the raw position and split a list of size $`O(N)`$ into boundedly many lists of size at most $`N`$ if needed.
* The required center condition and caps are part of the score definition and the global cutoff implies uniform integrability. Any further score restriction in (4) is allowed.
* The prime weight in §2 is auxiliary. Select the filtered coordinate opposite the two largest steps regardless of which position is raw or how the score uses the triple. The fixed pair cap holds for every ordering. No symmetry of the score is needed.

Adding the bounds over the separate families gives (4) since the resulting products of single masses sum to at most the full rectangle product.

## 4. Checks

Run `python3 -IB check.py` here. The exact checks test the lifted phases, shifted character factorizations, completion and duality identities, including shared prime factors in the extra moduli. They also test the preimage count in the tensor comparison. These supplement the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
