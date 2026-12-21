# Short vectors over full translation components

[Results](README.md) · [Conditioning](conditional.md)

## 1. A uniform estimate

Fix a bounded time interval $`I`$. Take $`H_0>0`$ so large that the centered window $`I_h=[-h/2,h/2)`$ contains $`I`$ for $`H_0<h<2H_0`$. We use this range throughout the calculations. Unless indicated otherwise, the cuts on components and widths are invariant conditions under (3), defined for every positive width and evaluated in this range.

Write $`|\cdot|_{i,h}`$ and $`M_{i,f}`$ for the metric and finite module of the index $`i`$ at the centered window. The ordinary lattice and its covolume are

```math
D_i=\{v\in U_i:\lambda_i(v_f)\in K,\ P_i v_f\in M_{i,f}\},
  \qquad \Delta_i=\operatorname{covol}(D_i).
```

Here $`\lambda_i`$ extends physical inclusion and $`P_i=1-u_i\lambda_i`$. By [the covolume calculation](../finite-siegel/lattices.md#2-physical-restrictions), $`h\Delta_i`$ is invariant under (3).

For $`0<\delta<1`$, consider a finite list of positive indices of prescribed dimensions. We impose increasing restrictions with a lower bound on each $`h\Delta_i`$ and an upper bound when needed. Also choose a common $`\tau=1/n`$ so that $`|I|\sum_i b_i(\tau)<\delta`$ on the cut. This exhausts by [the mass formula](probabilities.md#1-the-mass-at-a-site).

Let $`\eta>0`$ satisfy $`2H_0 c\eta/\tau<\delta`$. Impose further that for two independent samples from $`f_{I_h}(y)\,dy/(c_i h)`$ their difference lies in

```math
B_{i,L}\times N^{-1} M_{i,f} \tag{13}
```

with probability greater than $`1-\eta`$ for each $`i`$. Here $`B_{i,L}`$ is the real ball of radius $`L`$ for the indicated metric. These are invariant conditions exhausting the law for increasing integer $`L`$ and factorial $`N`$, since differences scale with the boxes. By fixing the second sample separately in each index we can translate (13) to contain more than $`1-\eta`$ of the indicated probability.

If every lattice $`D_i`$ on this list has a nonzero vector of length less than $`1/J`$, then for $`J`$ a sufficiently large integer depending only on the cuts and $`\delta`$ we have

```math
\sum_i\left(u_{F,i}(I,\tau)+|I|b_i(\tau)\right)
  <3\delta. \tag{14}
```

Indeed (8) outside the chosen translates of the boxes contributes at most $`\sum_i c_i h\eta/\tau<\delta`$ by the first moment and (7). Inside such a translate, any candidate forces at least $`J`$ lattice sites in the same finite regions and the real region enlarged by one in radius, by adding the first $`J`$ nonnegative multiples of the short vector.

By [the uniform translate count](../finite-frames/windows.md#3-conditional-probability-of-seeing-a-member) the expected number of sites in the enlargement is

```math
\operatorname{vol}_{d_i}(B_{L+1})N^{d_i-1}/\Delta_i,
```

where $`d_i=\dim U_i`$ and the volume is ordinary Euclidean volume. Divide by $`J`$ and sum to make the inside contribution less than $`\delta`$. This proves (14).

To handle linked indices on the finite list we use [the simultaneous short-vector comparison](../finite-frames/windows.md#2-simultaneous-short-vectors). Take one representative $`j`$ of each block present. Use the map $`M:U_j\to U_i`$ of (1) from its representative to each other index, with multiplier normalized by (6). On increasing invariant restrictions we may assume

```math
|M v|_{i,h}\le C_0 |v|_{j,h},\qquad
n_0 b K\subset K,\qquad n_0 M M_{j,f}\subset M_{i,f}. \tag{15}
```

The module tests exhaust along factorials $`n_0`$, and the norm comparison exhausts along positive integer constants $`C_0`$. They are invariant under (3) by the transformation of the metric and modules. Since $`P_i M=M P_j`$, the map $`n_0 M`$ takes $`D_j`$ into $`D_i`$. Thus simultaneous sufficiently short vectors in the representative lattices suffice for (14), with a fixed length threshold after all cuts.

## 2. Separate blocks

Fix $`\delta`$ as above. Take a finite initial part of the separate list, with omitted rates summing to less than $`\delta/(2H_0)`$. These conditions are known given $`\xi`$, and the omitted part of (2) contributes less than $`\delta`$. Use countably many choices to cover almost all components, allowing also the empty list. Impose each of the countably many combinations of invariant restrictions from §1, with the index and dimension patterns fixed. At a common typical width these events exhaust the law. In particular almost surely given $`\mathcal H`$ at least one of them has positive conditional probability.

On every such event with positive conditional probability, apply [Theorem 1](README.md#2-conditional-laws) to the representative tuple. There is positive conditional probability of simultaneous short vectors as required in §1. Indeed the normalized lattices have independent Haar law, the covolumes are bounded above, and an arbitrarily small shortest length occurs on a nonempty open set in each dimension $`d_i\ge2`$. Thus

```math
\Pr\{ U_{F,T}(I)<4\delta\mid\mathcal H\}>0
```

almost surely. Using a sequence of tolerances proves the first line of (4). The sum over the shared indices is known given $`\mathcal H`$ since each $`b_i(\tau)`$ is fixed given $`\xi`$. Hence the conditional essential infimum of $`U_F(I)`$ given $`\mathcal H`$ is precisely $`U_{F,S}(I)`$. Taking conditional essential infima given $`\xi`$ proves the second line, by nesting of the conditioning fields.

## 3. Shared blocks

Start on the positive restriction in [Theorem 3](README.md#2-conditional-laws). Take $`\delta`$ so small that $`4\delta+c |I|\delta<\epsilon`$. On a further positive restriction by $`\xi`$ we can fix a finite initial shared list with index and dimension pattern specified and tail contribution less than $`\delta`$ by the same rate cutoff. If empty there is nothing more to show.

Take copies $`\omega_0,\omega`$ independent given $`\xi`$. Use §1 on the given finite list of $`\omega`$. To each of its indices apply (15) with $`j`$ now the **same index in the reference** $`\omega_0`$. This is permitted for every shared index by [Copies §1](copies.md#1-conditional-zero-or-one), even with $`M=1`$ and $`b=1`$. Thus on exhausting invariant cuts $`E(\omega_0,\omega,h)`$, all shortness requirements on $`\omega`$ will follow from a fixed positive shortness threshold in $`\omega_0`$. The cuts themselves do not require short vectors.

For each fixed choice of the cuts the condition on the reference

```math
\Pr\{E(\omega_0,\omega,h)\mid\omega_0\}>1-\delta \tag{16}
```

is invariant under (3) because of transport of the conditional law over $`\xi`$. Choose cuts so that (16) holds on a set of positive measure in the indicated range of widths. Indeed the conditional probabilities tend to one along an increasing exhaustion. All conditions can use countably many choices of parameters.

On this positive restriction of the reference impose also covolume bounds for its own list by (3) and further exhaustion. Now use [the simultaneous short vectors (14)](../finite-frames/windows.md#2-simultaneous-short-vectors) in the reference. At a fixed typical width there is a positive-probability set of references where (16) holds and every reference lattice on our list meets the required length threshold.

For such a reference, by (14) and the tail choice, a conditional draw $`\omega`$ given $`\xi`$ has $`U_{F,S}(I)<4\delta`$ with probability greater than $`1-\delta`$. The remaining probability costs at most $`c|I|\delta`$ in expectation. By conditional independence, this is a bound on the mean given $`\xi`$ alone, so (5) holds on a set of full translation components of positive probability.
