# Comparing separated frequencies

[Statement](README.md) · [The two initial factors](initial.md) · [Numerators](numerators.md)

## 1. Completed and partial blocks

For each later prime at stage $`i`$ use the correction

```math
I-u_p r_p e^{\mathrm i(\tau-c_i)\log p} L_p. \tag{29}
```

The center is that of its own stage. Denote a product from the beginning of the later stages through any cut by $`J_*`$, with the corresponding scores (11). For a kept piece we have

```math
\|e^{S/2}J_* F\|^2
  \ll_K e^{W+2Z}\|F\|^2. \tag{30}
```

Here $`F`$ uses the support and local spaces in [Reduction §3](reduction.md#3-first-shell-lowering), as in (22).

In detail compress each factor of $`e^S`$ to $`V_p`$. By [the triangular calculation](../prime-moving/scores.md#2-factorization), its $`h_0`$ entry has logarithm

```math
(u_p^2+2u_p\operatorname{Re}\zeta_p)/p
  +O(r_p^3).
```

After dividing by this entry factor as in (23), now with upper row $`u_p r_p\bar\zeta_p L_p+B'_p`$, where $`B'_p`$ vanishes on $`h_0`$, maps into its span and has norm $`O(1/p)`$. The block diagonal fixes $`h_0`$ and has error $`O(r_p)`$ from identity elsewhere. These estimates also follow by expanding to second order in $`r_p`$ and using (14). Multiplying the upper factor by (29) cancels the leading row exactly. As in (15) the sum of error rows is bounded on the stated support by

```math
O_K\left(\sum_{i>M}
  (e^{\epsilon i}\sum_{p\text{ in stage}}p^{-2})^{1/2}
\right)=o(1)
```

in norm. The block diagonals together differ from identity there by $`o(1)`$. Exponentiating the sum of the error rows proves (30). This choice of exact centers avoids any mesh error against the higher count.

In each stage $`i>M`$ divide all its primes before restriction to the pieces into $`O(e^{2\epsilon i})`$ consecutive groups of reciprocal sum $`O(e^{-2\epsilon i})`$, by greedy cutting. We use the group boundaries as cuts. For one group put

```math
A_i=\sum_{p\text{ in group}} u_p r_p
e^{\mathrm i(\tau-c_i)\log p} L_p
```

on the active set. The group correction is $`e^{-A_i}`$. On the same support

```math
\|A_i\|\ll_K1,\qquad
\sum_{I\text{ at }i}\|A_i F\|^2\ll_K i^3 e^{\epsilon i}\|F\|^2.
\tag{31}
```

Indeed $`\sum_p\|L_p F\|^2\le K e^{\epsilon i}\|F\|^2`$ in the group. Use Cauchy for the first bound. For the second use [the sampling estimate](../prime-telescope/rows.md#2-the-lowering-in-a-new-block). The integrated squared norm over variable center in $`I_R`$ costs at most
$`O(e^{-i})\sum_p\|L_p F\|^2`$, by grouping logarithms of primes in unit intervals with reciprocal sum $`O(e^{-i})`$ and using a smooth majorant on $`I_R`$. The same bound for the derivative costs a factor $`O(e^{2i})`$ more. Sampling at the centers thus costs $`O(d_i^{-1})`$ against the first bound since $`d_i e^i\le1`$. The second inequality of (31) holds also with $`e^{-A_i}-I`$ in place of $`A_i`$ by the first and preservation of the support condition by lowering.

## 2. Cost at each change

In (27) use $`h=f_{\mathrm{new}}`$, $`g'=g^{(L)}`$. First take the finest mesh. After $`J_E(w)`$ on the right insert the entire product $`J_{\mathrm{end}}`$ of (29). Insert also

```math
P_I=\Psi(1+S_{\mathrm{end}}-2V_{\mathrm{end}}-2\sqrt L)
```

at the front. This is one on the support of $`h_I`$. Using (22), (30) on the output and (12), the sum of squared norms of the second entries at common angle $`\theta`$ is at most

```math
O_K(1)\, d_L^{-1}\sup_{I} e^{-2V_{\mathrm{end}}-2\sqrt L
  +W_{\mathrm{end}}+2Z_{\mathrm{end}}}
\|g'\|^2
  \ll_{K,B} L^3 e^{-2\sqrt L}\|g'\|^2. \tag{32}
```

The supremum also allows all output frequencies and pieces. We used the disjoint prime ranges in (22) and (30), so that the estimates tensor on these sequences. The rotations at other places in (7) preserve all these inputs and radial operations.

Now telescope $`J_{\mathrm{end}}`$ as the identity plus the sum, over successive groups of later primes, of

```math
J_*(e^{-A_i}-I),
```

where $`J_*`$ stops just before that group. For this term in (27) one can use the stage $`i`$ mesh. Indeed the entire change is fixed on each such interval, independent of $`w`$, since all its centers are shared by the descendants. Expanding (21) and taking its Cauchy means gives exactly the same contribution whether the input was split at this stage or at the finest one. This identity is used without the optional $`P_I`$.

Let $`j`$ be the block of $`i`$ and use the partial block ending just before the current group. Take

```math
P_I= \left(\prod_{k<j}\Psi(1+S_k/v_k-3H_k/2)\right)
\Psi(1+S_{\mathrm{part}}/v_j-3H_{\mathrm{part}}/2+M_j/100),
```

again one on the support of $`h_I`$, by [the block restrictions](matched.md#2-restrictions-on-completed-blocks). Denote by $`S_*,V_*,W_*,Z_*`$ the quantities (11) up to the cut before the group. On the support of $`P_I`$,

```math
S_*\ge 3V_*/2-v_j M_j/100-\sum_{k\le j}v_k.
```

Use (22) and (30) on the changed vector $`(e^{-A_i}-I)g'`$. Its norm squared is therefore charged a factor at most a constant times

```math
\exp\left(-1.9\lambda B-3V_*/2+v_j M_j/100+
  \sum_{k\le j}v_k+W_*+2Z_*\right).
```

Here we used commutation of the initial operators with $`P_I`$ and the later operators on these sequences. In particular the input of (22) still has the same initial support after applying the later scores. This use of commuting local operations is on the output sequences, with the outside rotations suppressed as in §1.

We have $`W_*\le V_*`$ and $`|Z_*|\ll1`$. For $`M_j\ge 2M`$ we have $`V_*\ge v_j M_j/5`$ by summing the stages just before $`M_j`$ down through its last half, whose weights are at least $`v_j/2.2`$, using the block ratio. For $`M_j<2M`$ we have $`v_j M_j\le4\nu M=0.04a B`$. Also $`\sum_{k\le j}v_k\ll1+\log i`$. Consequently, after using (31), the sum of the squared norms of the second entries in (27) over the stage $`i`$ mesh for this change is at most

```math
O_K(i^{C}e^{\epsilon i})
\begin{cases}
  e^{-1.8 aB}\|g'\|^2 & M_j<2M,\\
  e^{-1.8 aB-\nu i/20}\|g'\|^2 & M_j\ge 2M
\end{cases} \tag{33}
```

for an absolute constant $`C`$. The bounds are uniform in $`\theta`$. They transfer to the Gram space since the products of lowerings on $`g^{(L)}`$ are realized by (10) and all score factors are continuous on the finite blocks.

## 3. Returning to the initial pairing

In (27) use Cauchy on the intervals and pieces. Each contribution from (32) or (33) costs at most $`2\|h\|`$ times the square root of the corresponding squared-norm bound, integrating also over frequencies. For (32) this tends to zero at fixed $`B`$. For (33) sum over $`O(e^{2\epsilon i})`$ groups at each $`i`$. Since $`2.5\epsilon<\nu/100`$ and $`i\le3M`$ in the first case, the sum is $`\ll_{f,g,K} e^{-0.8a B}`$. Telescoping as above gives

```math
\limsup_{L\to\infty}|{\mathcal{B}}_E(f_{\mathrm{new}},g^{(L)})|
  \ll_{f,g,K} e^{-0.8a B}. \tag{34}
```

All constants can depend on the fixed test data throughout. By (28), (18) and (9) we can replace the inputs by $`f_{\mathrm{term}}`$ and $`g^{(2B)}`$ with error $`O_{f,g,K}(e^{-10B})`$.

For each $`D\subseteq\mathcal E`$ put

```math
H_D=1_{\{v'_p\in\mathbb Z_p^\times\ \forall p\in D\}}.
```

Define $`A_\lambda`$ on the original space with integral vertical indicators, using (20) on all initial pieces, including discarded ones, and returning to the original coordinates. This is independent of $`L`$, since only the initial horizontal partition and projections are needed. The action preserves the integral vertical indicators in the sense of support, and preserves every initial piece. Indeed on a conjugated active coordinate we restore the integral indicator before undoing the shift. This restores invariance under $`E_p`$. On inactive coordinates the only actions from other primes are simultaneous unit rotations. They preserve all the pieces. In particular $`A_\lambda`$ commutes with the remaining projections. These assertions can also be read in [the explicit formula below](numerators.md#1-the-local-action).

In (26) we can now sum the pieces using this operator. For $`D\subseteq G`$ the lowered second entry is the projected $`L_D g^{(2B)}`$ by (8), since conjugation leaves the projected factors unchanged on the integral indicators. For $`D\not\subseteq G`$ the projection of $`H_D L_D g^{(2B)}`$ is zero. Move the projections to the first entry by commutation. Thus (34) uses the one vector $`f_{\mathrm{term}}`$ supported on the kept pieces, and a finite sum of pairings testing it independently of $`L`$. At fixed $`B`$ take the weak limit (19), divide by $`\beta>0`$ and replace $`P_{B,\infty} f`$ by $`f`$. Indeed the omitted pieces at each finite level cost at most

```math
O_{f,g,K}\big(R^{-1/2}\exp(C_K e^{2\epsilon B})\big)
```

by (6), (24), (25) and Cauchy over all pieces. The same bound holds in their limit. We obtain uniformly for $`a\le\lambda\le2a`$,

```math
\left|\sum_{D\subseteq\mathcal E}(-\lambda)^{|D|}d_D^{-1/2}
  \left\langle C D_{1/d_D} A_\lambda f,
H_D D_{1/d_D} L_D g^{(2B)}\right\rangle\right|
  \ll_{f,g,K} e^{-0.8aB}. \tag{35}
```
