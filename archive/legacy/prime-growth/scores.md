# Blocks and the input estimate

[Statement](README.md) · [The local spaces](reduction.md#2-local-spaces) · [The matched angle](matched.md)

## 1. Schedule

We specify fixed constants

```math
a=10^{-7},\qquad M=10^6 B,\qquad \nu=10^{-15}.
```

Here $`a`$ without a subscript in the score and interpolation parameters is a real constant. Use initial primes

```math
\mathcal E=\{p\in\mathcal P:B<t(p)\le2B\}
```

and skip $`2B<t(p)\le M`$. For the later stages let

```math
M_j=\lceil M(21/20)^j\rceil,\qquad
v_j=\min(1,\nu M_j/M),\qquad L=M_n
```

where $`j=0,1,\ldots`$, $`n\to\infty`$ at fixed $`B`$. Block $`j`$ consists of integer stages $`M_j<i\le M_{j+1}`$, each using the primes $`i-1<t(p)\le i`$. Work on kept pieces and use only the active primes in each stage. Before taking the pieces, divide each later stage $`i`$ into $`O(e^{2\epsilon i})`$ consecutive groups of reciprocal sum $`O(e^{-2\epsilon i})`$. Greedy cutting suffices by the bounded stage sums and the bound on one reciprocal. A cut is a group boundary, including an end of a stage. In calculations involving the first block or the start of a stage allow an empty sum.

Take nested partitions of $`I_R`$ into equal intervals of length

```math
e^{-i}i^{-3}/2\le d_i\le e^{-i}i^{-3}
```

at all integer stages $`i\ge2B`$, using powers of two for the number of intervals. Use $`c_i`$ for the center of the interval containing a parameter $`\sigma\in I_R`$. In a stage of block $`j`$ put $`u_p=v_j`$ on its primes. Use the following notation for any interval of such stages, allowing a partial final stage. The imaginary unit is written $`\mathrm i`$.

```math
\begin{split}
S &=\sum_p u_p r_p(e^{\mathrm i c_i\log p}U_p+
  e^{-\mathrm i c_i\log p}U_p^*),\\
V &=\sum_p u_p/p,\qquad W=\sum_p u_p^2/p,\qquad
Z=\sum_p u_p\operatorname{Re}\zeta_p/p,\qquad
\zeta_p=e^{\mathrm i(c_i-\tau)\log p}.
\end{split} \tag{11}
```

The subscript $`i`$ in each summand is its stage. Scores commute with one another, with $`C`$ and with the frequency multipliers on a piece. We may also use $`u_p=1`$ throughout one block. We have

```math
|Z-V|\ll1\quad(\tau,\sigma\text{ in the same finest interval}),
  \qquad |Z|\ll1\quad(\tau\in I_L). \tag{12}
```

Indeed $`|c_i-\sigma|\log p\le i^{-3}`$, and stage reciprocal sums are bounded. At separated frequencies use partial summation with the nondecreasing weights in the [bounded cosine sums](../prime-prefixes/rows.md#2-two-consequences-of-the-mesh). The omitted primes within the later stages have bounded reciprocal sum. At the terminal cut using all these stages, $`V=L+O_B(1)`$ and $`W=L+O_B(1)`$.

## 2. A single sum of lowerings

For a segment starting just after integer stage $`J\ge M`$, take a sparse test $`F`$ from (5) at fixed horizontal data, suppressing scalar weights. The comparison inputs of [Reduction §3](reduction.md#3-first-shell-lowering) work as well if $`J`$ is past their fixed initial segment. Given coefficients $`|b_p|\le1`$ independent of the projection set $`A`$ we claim

```math
\sum_{\mathrm{kept}\ A}\left\|
\sum_{p\in G}b_p r_p L_p\Pi_A F\right\|^2
  \ll_{F,K} e^{-J/2}, \tag{13}
```

with the primes restricted to this segment.

By (8) each sum inside a norm is the projection by $`\Pi_A`$ of the sum over $`p\in U`$ applied to the unprojected vector. We can undo the conjugations when computing these norms, since the integral indicators are restored and the projected and lowered radial factors are invariant under integral translations. Use orthogonality and expand the one unprojected squared norm, ordering the two primes $`p\ge q`$. Move $`r_p L_p`$ by adjunction. The integrand is bounded by

```math
C_F |F| p^{-1}1_{\{\nu_p(a'_p)=-1\}},
```

since $`r_q L_q`$ has supremum norm at most one on functions and $`r_p L_p^*`$ has supremum norm $`1/\sqrt{p(p-1)}`$ with image on that shell. The prime counting bound gives $`O(p/\log p)`$ choices for $`q`$. At each point of support, summation in $`p`$ now costs at most

```math
O_K\left(\sum_{i>J}e^{\epsilon i}e^{1-i}\right)
  \ll_K e^{-J/2}
```

by (3). The $`L^1,L^\infty`$ bounds in Reduction give (13). This is the first-degree instance of [the ordered comparison](../prime-moving/moments.md#1-a-bounded-number-of-coefficients).

## 3. A commutator

At fixed frequency use (7) without the outside rotations on the initial sequences. Put

```math
T=S-2Z,\qquad
T_p=u_p r_p(\zeta_p Z_p+\bar\zeta_p Z_p^*)-2u_p\operatorname{Re}\zeta_p/p.
```

Then $`T=\sum_p T_p`$. In the full local space, with $`P_p^0`$ projection on $`h_0`$, write

```math
\begin{split}
A_p&=P_p^0 T_p(1-P_p^0),\qquad
D_p=(1-P_p^0) T_p (1-P_p^0),\\
A_*&=\sum_p A_p,\qquad D_*=\sum_p D_p.
\end{split}
```

We have $`P_p^0 T_p P_p^0=0`$ and $`T=A_*+A_*^*+D_*`$. Indeed $`Z_ph_0=r_ph_0+\sqrt{1-r_p^2}\,h_1`$, while $`Z_p^*h_0-r_ph_0`$ has this same remaining norm and is supported on the integral ball, orthogonal to $`V_p`$. Thus

```math
A_p|_{V_p}=u_p r_p\bar\zeta_p\sqrt{1-r_p^2}L_p,\qquad
A_pA_p^*=2u_p^2 r_p^2(1-r_p^2)P_p^0. \tag{14}
```

We use coefficients chosen before restriction to the active sets, as in (11). For $`F_A=\Pi_A F`$ define a summed norm by squaring over kept pieces and taking the square root. In this norm

```math
\|A_*F_A\|_{\mathrm{sum}}+\|D_*F_A\|_{\mathrm{sum}}
  +\|([A_*,T]-2W)F_A\|_{\mathrm{sum}}\ll_{F,K} e^{-J/4},
  \qquad
\|[T,[A_*,T]]\|\ll e^{-J} \tag{15}
```

where the last norm is the full operator norm on any piece.

For the first term use (13) and (14). The $`D_p`$ act only off $`h_0`$ and preserve every pattern of projections $`P_p^0,1-P_p^0`$. Their sum has norm on the indicated support bounded by

```math
O_K\left(\sum_{i>J}e^{\epsilon i}
  e^{-e^{i-1}/2}\right).
```

The commutator is the sum of $`A_p A_p^*-A_p^* A_p+A_pD_p`$. The first two terms have the same pattern property, with norm $`O(1/p)`$ off $`h_0`$ and error $`O(1/p^2)`$ from $`2u_p^2/p`$ on $`h_0`$. For the last term use Cauchy in a stage, since $`A_p D_p`$ has norm $`O(1/p)`$ and annihilates $`h_0`$. The bound on that stage is

```math
O_K\left((e^{\epsilon i}\sum_{p\text{ in stage}}p^{-2})
^{1/2}\right)
```

times the initial norm, again summable with the stated saving. Finally only equal prime indices enter the double commutator, so its norm is $`O(\sum_p p^{-3/2})`$ over this range. This proves (15). All these local computations are used on sequences before transferring the resulting bounds on the scores.
