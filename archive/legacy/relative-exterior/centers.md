# At least two centers and the shorter count

[Main statements](README.md)

## 1. Tensor formula

Use [trilinear §1](trilinear.md#1-setup), including its letter $`\beta`$ for the adjustment to the filter. Let $`w_i`$ denote the labels in the three roles and write

```math
x_i=w_i/(NH),\qquad d_i=(w_j,w_k),\qquad Y_i=\max(h_j,h_k),\qquad
\{i,j,k\}=\{1,2,3\}.
```

Keep the configurations and the cutoff $`J=H^{1-\tau+o(1)}`$ there. Set

```math
\mathcal U(\mathbf A)=
  \mathbf1_{(C_1'A_1,C_2'A_2,C_3'A_3)<\beta J}.
```

Work with $`H=\max_i h_i`$. Require primitivity at primes through $`H^3`$ for every support triple. Except for $`O(N^3H^{-100})`$ triples assume

```math
(w_1,w_2,w_3)=1,\qquad Y_i/d_i\ge H^\sigma\quad(i=1,2,3)
\tag{1}
```

for a fixed $`0<\sigma<.01`$. Also require the second largest $`h_i`$ to be at least $`H^\sigma`$. The latter requirement would follow from (1) whenever there is any such triple.
For compactly supported smooth functions $`\psi_i`$ on the line, including functions supported across zero, we have for some $`c>0`$

```math
\begin{aligned}
  \frac1{N^2 H}\sum_{\mathbf w,\mathbf A}\mathcal U(\mathbf A)
    \prod_i f_i(w_i)\psi_i(A_i/H)
  ={}&\frac1{N^3}\sum_{\mathbf w}
    \frac{\prod_i f_i(w_i)}{|\mathbf x|}
    \int_{\mathbf x^\perp}\prod_i\psi_i(y_i)\, d\mathcal H^2(\mathbf y)
    +O(H^{-c}).
\end{aligned}
\tag{2}
```

Here the left sum is over nonzero coordinates $`A_i\in\mathbb Z`$ subject to $`\mathbf A\cdot\mathbf w=0`$. The phase signs used below come from their signs. Each label weight is of subpower size and may be complex. We may take smooth tensors with common compact support and subpower bounds at every fixed derivative order, by dividing each by a common subpower factor large enough to ensure uniform bounds at every fixed order, then undoing it. Such a factor exists by taking maxima through an order increasing sufficiently slowly.

Split the multiplier tests by signs and smooth dyadic scales down through $`1/H`$, rescaling each piece to fixed compact support in $`(0,\infty)`$. This only removes real strips $`|y_i|\ll 1/H`$ from the continuum expression. Their area inside fixed support is $`O(1/H)`$ for each coordinate other than one with maximal height, by solving the plane equation in that maximal coordinate. For the remaining strip solve instead in a second-largest coordinate, giving area $`O(H^{-\sigma})`$. Every discrete point with all $`A_i\ne0`$ is retained. This is the decomposition of [prime-window transfer §4](../prime-window/transfer.md#4-from-multiplier-sums-to-a-continuous-plane).
On a fixed piece with rescaled tests $`\widetilde\psi_i`$ and scale divisors $`Q_i`$, keep the two largest $`h_i/Q_i`$ comparable within sufficiently large fixed constants. Other pieces vanish on both sides by the equation. The discrete expression equals $`\mathcal I(\mathcal T(B_1,B_2,B_3))`$ by Fourier orthogonality, since $`NH^2/(NH)^3=1/(N^2 H)`$. By the [trilinear proposition](trilinear.md#1-setup), up to power savings only the four terms with at least two centers remain. In configuration 4 the remaining two terms involving no ordinary center were estimated together, which suffices here.

## 2. Fixed labels

We give the argument following [the central calculation](../prime-window/central.md#2-a-summand-at-fixed-labels-and-primes), keeping divisor counts at the multiplier scale. Set

```math
T_i=Q_i H/h_i,\qquad T_*=\min_i T_i,\qquad
\Lambda=T_*/\prod_i Q_i\le\min(1,H/(Y_j Q_j))
```

for any $`j`$. The inequality uses the maximal height and a position other than $`j`$ with height $`Y_j`$. The minimum of any two $`T_i`$ is comparable to $`T_*`$ by the preceding scale comparison.

At fixed labels and a divisor choice $`D`$ in the filter, including $`D=1`$, the exceptional triples failing (1) have negligible cost. Indeed the arcs have polynomial normalized measure $`O(H^{10})`$ by counting $`q`$ and duration. The number of $`D`$ is $`H^{1+o(1)}`$, coefficients have subpower bounds, and each single-label multiplier sum before the weight $`f_i(w_i)/N`$ is $`O(1)`$. Thus the $`O(N^3 H^{-100})`$ exception can be discarded before the central calculation. Its continuum cost is also negligible.
For other triples put $`W_i=D_i w_i`$ and $`G=(W_1,W_2,W_3)`$. By primitivity $`G\mid D`$, since prime by prime some $`w_i`$ has valuation zero and every $`D_i\mid D`$. Setting the label weights and $`N^{-3}`$ aside, the bound for any term with two or three centers is

```math
\lesssim H^\eta \Lambda G/\prod_i D_i.
\tag{3}
```

Indeed the multiplier $`m_i=D_i n_i`$ gives $`O(1/(Q_iD_i))`$ cost in absolute value. The integration duration in the common arc coordinate $`u`$ is $`O(H^\eta T_*)`$. For three centers sum over all reduced numerators with $`q\mid G`$, at cost $`G`$. For a pair of centers at $`i,j`$ we have $`q\mid(W_i,W_j)`$ and use every reduced numerator at a given allowed offset. Their sum in position $`k`$ gives the Ramanujan sum at $`n_k W_k`$, bounded by $`\lesssim(q,n_k W_k)`$. Dividing by $`X_k=H/(Q_kD_k)`$, we have

```math
X_k^{-1}\sum_{1\le n\le C_1 X_k}(q,nW_k)\lesssim (q,W_k)\le G
```

by expanding the remaining gcd in divisors, with zero for an empty sum. Only subpower many denominators occur, since $`q\le H^{2.05}`$ divides $`W_i`$ and the labels have the truncated divisor bound of local §1. This proves (3). Summing it for $`D\ge\beta J`$ costs $`\lesssim H^\eta\sum_{D\ge\beta J}D^{-2}\lesssim H^{-1+\tau+\eta}`$.

For $`D=1`$ the continuous integral on this piece per triple is

```math
\Xi=\frac1{\prod_i Q_i}\int_{\mathbb R}\prod_i
  \left(\int_0^\infty\widetilde\psi_i(y)e(\pm y u x_i/Q_i)\,dy\right)du,
```

by Fourier inversion on the plane. Its absolute value is $`O(\Lambda)`$ by decay.
If $`\Lambda<H^{-\sigma/4}`$, (3) already suffices, taking $`\eta<\sigma/100`$. Otherwise $`Q_i\le H^{1+\sigma/4}/Y_i`$ and all $`H/(Q_i d_i)\ge H^{3\sigma/4}`$. The three centers have only $`q=1`$. With two centers at $`i,j`$ the common arc cutoff is automatic on the strips at every $`q\mid d_k`$, since $`d_k\le H`$, $`T_*\ll H`$ and $`\eta<.01`$. Thus the sum over all reduced numerators and these denominators is

```math
\sum_{\ell\bmod d_k}e(\pm \ell m_k w_k/d_k)
  =d_k\mathbf1_{d_k\mid m_k}
```

using $`(d_k,w_k)=1`$. This replaces $`H/Q_k`$ by $`H/(Q_k d_k)`$ in the normalized multiplier average without changing its outside factor $`1/Q_k`$.

At all positions we may now replace the smooth average by the corresponding inner integral in $`\Xi`$ by Poisson summation, with arbitrary power saving. In fact $`|u|x_i/Q_i\ll H^\eta`$ and the effective lengths are $`\ge H^{3\sigma/4}`$. Extend the resulting $`u`$ integral to the line by rapid decay in the position attaining $`T_*`$. Each term thus gives $`\Xi`$ up to power errors. Their coefficients sum to $`3-2=1`$. Summing the subpower many pieces proves (2).

## 3. Proof of the shorter count

We prove [Theorem 2](README.md#3-shorter-equations), using $`H=X`$ and $`h_i=H^{1+\tau_0+o(1)}`$. A grid role may be assumed to have $`h_i/a=H^{o(1)}`$. Indeed $`h_i/a\lesssim1`$ follows from the band and the index bound for a nonempty role. If on a subsequence $`h_i/a<H^{-\omega}`$ for some fixed $`\omega>0`$, its support has at most $`NH^{-\omega}`$ labels. Reclassify it as an ordinary role with sufficiently small fixed exponent. It has a translate gap at every step and a centered box gap at that exponent, so configurations 1 and 3 suffice after reclassifying all such roles. This argument is by contradiction to any fixed saving, passing to subsequences of the size exponents, and decreasing the fixed gaps freely. The trilinear proposition needs only a fixed $`\tau<.001`$ in configurations 1–3.

For configuration 2 split the assigned supports into subpower many choices of common coordinate denominators $`b_i`$ on each list. Multiplication by $`b_i`$ gives integral containment in a subpower enlargement of the given box. Equivalently use its steps divided by $`b_i`$ for rational scalar representations of the unscaled labels.
If an assigned list in a piece has size $`\gtrsim N`$ the [division lemma of rows §2](rows.md#2-occupied-boxes) on the multiplied labels gives an integral box of volume $`\lesssim N`$ for the original labels, compatible at subpower distortion with the assigned box. Indeed multiplying all labels by $`b_i`$ preserves the grid exclusion since intersection with a grid of step $`j`$ pulls back into one of step $`j/(j,b_i)`$ with no larger index. Thus the two boxes remain incompatible at some fixed power distortion. If an assigned list has a power deficit in size, configuration 1 applies instead with a smaller gap. All these reductions preserve a uniform power saving by subsequence contradiction.

Discard the exceptional labels in [masks §2](masks.md#2-bounded-primes-and-large-gcds) at $`A=200,C=2`$, at total cost $`O(N^2 H^{-190})`$ by fixing that label, one other label and the three coefficients, which determine the third label. Use the finite bit weights there through primes $`\le H^{200}`$ on the triple gcd. Since the filter indicator and desired upper count are nonnegative, the expected bit test dominating the primitivity indicator suffices. For each realization at most $`O(N^3 H^{-190})`$ supported triples could still fail full primitivity by masks (2).

Take nonnegative smooth majorants on signed dyadic pieces for $`1\le |A_i|\le H`$. Divide the count by $`N^2H`$ and on each piece apply the same Fourier calculation as in §1 with $`\beta=C_i'=1`$, $`J=H^{1-\tau}`$. It uses only configurations 1–3. The trilinear proposition applies at these larger heights. For the terms with two or three centers omit the possible nonprimitive triples at negligible cost by the crude arc bound of §2.
The proof of (3) requires no pair cutoff, and here $`G=D`$, including at $`D=1`$. The two-largest comparison is available from the equation and $`\Lambda\lesssim H^{-\tau_0}`$. Thus (3) summed over all $`D`$ costs $`\lesssim H^{\eta-\tau_0}`$, a power saving on taking $`\eta<\tau_0/10`$. Sum over the dyadic choices and average the bits to conclude. The extension to sufficiently small fixed increases of the subpower bounds follows again by diagonal contradiction.
