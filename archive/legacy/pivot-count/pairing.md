# Pairing while allowing a repeated direction

[Main results and proof index](README.md)

## 1. Windows and residues

Suppose contrary to Theorem 2 that (2) occurs with probability bounded away from zero along a subsequence. Apply the [Last prime input construction](../last-prime/input.md), replacing its interval test by the bound on $`\omega(u)`$ in (2). All steps there hold unchanged, since the tests use only the labels, $`f`$ and its selected prime. In particular $`p`$ on the retained inputs is the largest prime divisor of $`f`$ at most $`L^2`$ for $`L=\log N`$. Set

```math
H_*=\log\log P_N,\qquad
1/2<\rho<1-\beta.
```

We may take $`P_N\le L^2`$. For the dyadic lower cutoff choose $`h_0\to\infty`$ so slowly that $`h_0=o(\log\log H_*)`$.

Recall that $`x\ge y`$, $`\gamma=(x,y)`$, $`X=x/\gamma`$, $`Y_0=y/\gamma`$, $`B`$ is the largest power of two at most $`(\log L)/128`$, and $`\mathcal P_h`$ is the block $`h\le\log\log r<2h`$ of primes. We take the input parameter $`s=T/Q`$ for a prime $`Q\in\mathcal P_B`$. Write $`\mathcal E_s`$ for $`s^{-2}dt`$ summed over ordered pairs of distinct hit centers. In choosing $`Q`$ require also

```math
\mathcal E_s R_s^{1/10}\ll 1. \tag{4}
```

This is possible by the [averaged moments (8)](../last-prime/average.md#1-uniform-moments). The successful mass at each $`Q`$ is bounded, so discarding $`Q`$ with too large a moment costs arbitrarily little in the input average.

Choose one extension at each retained input pair and time as there. The inputs have $`R_{C_1s}\le K`$ for fixed $`C_1>1,K`$. Also exclude any two hits at distinct centers both divisible at a prime $`r`$ with $`\log\log r\ge h_0`$, meaning both corresponding labels and numerators divisible by $`r`$. This costs $`o(1)`$ since the [divided-pair bound](../common-factors/projection.md#1-windows-and-pair-integrals) gives $`O(1/r^2)`$ after normalization and there are at most $`K^2`$ input pairs. All the stated pair deletions of the input construction are still in force.

Use the [selection weights](../last-prime/pairing.md#1-selection-weights). At a fixed ordered pair $`x,y`$ take one common state $`(S,l_0,v)`$, with input index $`i=(z_i,a_i,b_i,c_i,p_i)`$, where $`(a_i,b_i,c_i)`$ is the primitive normal on the labels and numerators with $`c_i>0`$. Each input branch has

```math
J_i=D_{xy}=S U_i,\quad U_i=\pm p_i R_i,\quad R_i\in\mathcal P_{4B}
```

with $`R_i`$ common to all three displacements at that input. The gcd data for this triangle have subscript $`i`$ and

```math
c_i=u_i f_i,\qquad k_i=(a_i,b_i)\le K_0,\qquad
u_i\le\exp(L^{1/1000}),\qquad f_i/p_i\mid S. \tag{5}
```

Every prime of $`f_i`$ above $`L^2`$ exceeds $`N^{\kappa(1-\delta)}`$. Also $`R_i>\exp(L^{1/1000})`$ and $`R_i=N^{o(1)}`$.

On the bounded state measure $`\mu`$ including the ordered anchor summation take the input and paired densities

```math
F=\sum_i w_i/p_i,\qquad d\Pi_{ij}=
  \frac{w_i w_j}{p_i p_j}\,d\mu,\qquad
\sum_{i:p_i=r}w_i\ll1 \tag{6}
```

with $`\int F\,d\mu\asymp1`$. Attach to each selected index its branch with the conditional proportions in the input density. This does not change (6).

## 2. Output and clipping

For now discard only

```math
p_i=p_j,\qquad p_i\mid u_j,\qquad p_j\mid u_i. \tag{7}
```

The proof of the [first three deletions](../last-prime/pairing.md#2-repeated-primes-and-coincident-directions) and the [choice of the earlier block](../last-prime/finish.md) bound their total cost in the paired measure by $`O(P_N^{-c})`$ for some fixed $`c>0`$. We retain pairs in the same direction, meaning $`a_i b_j=a_j b_i`$.

Apply [Restoration and reversal](../last-prime/reversal.md) through its density bound (14). We specify the modification for a repeated direction. The new time $`t'`$ with $`J'=SU'`$ and $`U'=p_i p_j`$ uses the same $`v`$ and residue state. Both extensions are integral and hit with the anchors at radius $`s'/N`$, where $`s'=s2^{-m}`$ as in that proof. Each extension is at a center different from both anchor centers, with the two extensions at the same center precisely for a repeated direction. Indeed the triangle displacements scale by $`U'/U_i`$ or $`U'/U_j`$, and the determinant of the two extension rows is $`(a_i b_j-a_j b_i)/(c_i c_j)`$ times the determinant of the two anchor rows.

The bound of $`K+1`$ possible primes at fixed output width, time and anchor labels still holds. Reversing the largest prime only uses individual triangles and a fixed realization at that prime, followed by the input hit bound $`R_{C_1s}\le K`$. In particular each smaller-prime candidate has its chosen prime determined by its own label and the output, even in the presence of another candidate at the same center. The anchor ranks and density calculation are unaffected. Thus for nonnegative functions $`D`$ of output time and width we have

```math
\int D\,d\Pi_*\ll
  \frac1B\sum_{\exp(4B)/4\le m\le4\exp(8B)}
  \frac1m\mathcal E_{s2^{-m}}D
  =:\mathcal L_2 D, \tag{8}
```

where $`\Pi_*`$ sums the paired measure after (7). In particular $`\int F^2\,d\mu\ll1`$ and $`\mathcal L_2 R_{s'}^{1/10}\ll1`$ by the averaged moments.

Multiply all $`w_i`$ at a state by $`1/\max(1,F)`$, keeping notation for the new quantities. As in [Reversal §3](../last-prime/reversal.md#3-density-bound) we have

```math
0\le F\le1,\qquad \Pi_*(1)=\int F^2\,d\mu-o(1)\gg1. \tag{9}
```

Each marginal including its branch is now dominated by the original selected input law under $`\nu_s`$. Indeed the other index has mass at most one and clipping only decreases the first weight.
