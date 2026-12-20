# Which prime digits can change?

[Main results and proof index](README.md)

## 1. Choosing inputs

Suppose either assertion fails on a subsequence. Order $`x\ge y`$ as in [Last Prime, Input](../last-prime/input.md), interchanging the prescriptions if needed. Put

```math
L=\log N,\qquad H_*=\log\log P_N,\qquad
B=\text{largest power of two at most }(\log L)/128.
```

Use all the reductions there with our test in place of the interval condition. The tests are preserved by projection to $`s=T/Q`$, with $`Q`$ prime of log-log in $`[B,2B)`$, because labels, normals, displacement ratios and $`p`$ are unchanged. As there, we use $`p`$ defined on the projected records as the largest prime factor of $`f`$ at most $`L^2`$. This agrees with the stipulated prime on the ordinary witnesses outside a negligible event. Assume $`P_N\le L^2`$ and use the slightly stronger cutoff

```math
u\le\exp(L^{1/2000}), \tag{3}
```

available in the same argument from [Relative Digits](../relative-digits/README.md#1-the-relative-gcd). Then $`\log\log r\le B/4`$ for all prime factors of $`u`$ and all sufficiently large $`N`$. Use a dyadic $`h_0\to\infty`$ with $`h_0=o(\log\log H_*)`$ for the earlier blocks as in [Pivot Count, Pairing](../pivot-count/pairing.md).

Put $`U=H_*`$ and write $`v_r`$ for prime valuation. At the narrow input we may require

```math
\sum_{r\mid u,\ r\ge U}1/r=o(1) \tag{4}
```

over prime factors, with a uniform bound. Indeed the [argument for Last Prime (7)](../last-prime/input.md#3-keeping-a-narrow-input) works down to any growing cutoff, using (3) and [the averaged irregularity bound](../last-prime/average.md#2-irregularity). Also retain the original threshold at $`P_N`$ for its rate.

For Corollary 2 fix a reference $`v`$ from each prescribed family satisfying the same uniform (4), ignoring empty families after this cut. Use as $`\mathcal T`$ the set of its prime factors at least $`U`$. It satisfies (1), and we have the second line of (2) on these narrow inputs. Indeed every prime factor of $`u`$ outside $`\mathcal T`$ is below $`U`$ or divides $`u/(u,v)`$. The smaller primes together contribute at most $`\lceil(2h)^\rho\rceil\log U`$ to the logarithm of any tested divisor, and the rest obey the count of [§2](README.md#2-relative-restrictions). Choose $`1/2<\rho<1-\beta`$ and $`\epsilon=1/2`$. Thus for either assertion we have a common test at the narrow windows.

## 2. The orbit restriction

The chosen triples have $`R_{C_1s}\le K`$ for fixed $`C_1>1,K`$ and three distinct centers. Use the ordered individual pair measure $`\nu_s`$ on $`x,y`$, the center-pair measure $`\mathcal E_s`$ and the windows averaged with weights $`1/(BQ)`$, as in Last Prime. Each uses $`s^{-2}dt`$ at its given width, with the appropriate sum over pairs. The successful mass is bounded below by a constant in the averaged measures, and we can keep $`\mathcal E_s R_s^{1/10}\ll1`$ as in [Pivot Count (4)](../pivot-count/pairing.md#1-windows-and-residues).

Exclude two hits at distinct centers with both numerators and labels divisible by the same prime of log-log at least $`h_0`$, as in Pivot Count. Also exclude a hit with both numerator and label divisible by $`r^2`$ at any $`r\ge U`$. The latter costs $`O_K(\sum_{r\ge U}r^{-2})`$ since there is a second center, by [the divided pair estimate](../common-factors/projection.md#1-windows-and-pair-integrals). Keep the pair deletions of Last Prime.

Apply [Stable Orbits, Theorem 2](../stable-orbits/README.md#1-two-results) with parameters $`B,U`$ and the triple $`x,y,z`$. Thus for primes in

```math
\mathcal R_0=\{r\text{ prime}: r\ge U,\quad\log\log r\le B/4,\quad
1\le v_r(z)\le\min(v_r(x),v_r(y)),\quad r\nmid D_{xz}\}
```

we may use marked orbits and independent activation bits. On these spaces $`r\mid n_z`$ means the bit is active and has probability $`1/r`$. All labels, centers up to common translation, normal, errors and displacements are fixed.

Here are the details of keeping the orbit restriction at fixed $`Q`$. Take $`\tau`$ sufficiently small and fixed in that theorem. Write good for the marked orbits of its conditional probability at least $`\tau/2`$. The averaged triple measure of actual inputs with $`R_s\le K`$ on the other orbits is arbitrarily small. Require at least half the conditional markings at each actual input to be good, at cost at most twice this amount. At a prescribed $`Q`$ let $`M(Q)`$ be the total $`s^{-2}dt`$ measure of ordered triples on good marked orbits, integrating **all** bits, with no count cutoff on the resulting inputs. The same theorem gives

```math
\frac1B\sum_Q M(Q)/Q\ll_{C,T,K,\tau}1.
```

Thus we can require $`M(Q)`$ to be bounded by a sufficiently large fixed constant. This deletion costs arbitrarily little in the averaged successful mass by bounded total pair measure at every $`Q`$.

We can now choose $`Q`$ retaining positive $`\nu_s`$-mass of inputs with at least one such extension and choose one extension at each pair and time. When bounding any further loss on these selected triples we may pass at cost two to the entire measure on the good marked orbits, dropping the selection. In particular we can eliminate all activations at primes in $`\mathcal R_0\cap\mathcal T`$, since $`\mathcal T`$ is fixed on the orbit and the bound

```math
2 M(Q)\sup_{\mathcal T}\sum_{r\in\mathcal T}1/r=o(1)
```

applies. We keep the survivors as our narrow inputs.

## 3. Pairing

Use exactly [the pairing of Pivot Count](../pivot-count/pairing.md), now omitting its condition on $`\omega(u)`$ and using the narrow inputs above. No restriction on $`\omega(u)`$ enters that pairing. Recall the state and the weights there,

```math
\begin{aligned}
  &x,y,\quad S,l_0,v,\qquad J_i=D_{xy}=S U_i,\qquad
    U_i=\pm p_i R_i,\\
  &F=\sum_i w_i/p_i\le 1,\qquad
    d\Pi_{ij}=\frac{w_iw_j}{p_i p_j}\,d\mu,\qquad
    \sum_{i:p_i=q}w_i\ll 1 \quad(q\text{ prime}).
\end{aligned} \tag{5}
```

Here $`i`$ indexes an extension at the state, including its label $`z_i`$, normal $`(a_i,b_i,c_i)`$ and chosen prime $`p_i`$. The branch additionally fixes $`U_i`$. The prime $`R_i`$ is a common prime on its input with $`4B\le\log\log R_i<8B`$. The measure $`\mu`$ includes both the pair summation and the state. In particular $`\int F^2d\mu\gg1`$. At a given state $`f_i/p_i\mid S`$ and the two input tests (3) and (4) of [Last Prime](../last-prime/input.md#1-ordinary-time) hold in the specified ranges there.

After clipping as in (5), either single input with its branch has marginal dominated by the original $`\nu_s`$ selection. This also holds if multiplying by the total mass of partner choices at its state, by $`F\le1`$. Remove the three exceptions

```math
p_i=p_j,\qquad p_i\mid u_j,\quad p_j\mid u_i
```

at cost $`O(P_N^{-c})`$ for some $`c>0`$, using the original rate retained after (4). It suffices by the [earlier prime comparison](../last-prime/finish.md) to discard the repeated directions $`[a_i:b_i]=[a_j:b_j]`$ at cost $`O(H_*^{-c'})`$ for some $`c'>0`$. Indeed the remaining pairs obey the output bound of [Pivot Count (8)](../pivot-count/pairing.md#2-output-and-clipping) at four distinct centers. The number of primes in $`\mathcal P_{h_0}`$ is at most $`\exp(e^{2h_0})=H_*^{o(1)}`$, so this discard meets the requirement of the comparison and yields the same contradiction.
