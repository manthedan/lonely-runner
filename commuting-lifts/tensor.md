# Matching three scalar centers

## 1. Formula

Use [Grid lifts, Tensor §1](../grid-lifts/tensor.md#1-formula), with

```math
N^\delta\le H\le N^{2/3+o(1)},\qquad
0<p<\delta/10^6,\qquad P=N^{p+o(1)},\qquad 0<\delta<.1.
```

**Proposition.** The same one-prime tensor formula holds with power saving, uniform for $`p`$ in any compact subinterval of this range.

In particular the steps are $`a_i\lesssim H`$ with at least two $`\gtrsim H`$ and $`(a_i,a_j)\lesssim1`$, where $`\lesssim`$ absorbs $`N^{o(1)}`$. The prime multiplier is in position 1 and we take $`a_2\gtrsim H`$. We use all definitions of that section, in particular the dyadic pieces with $`1\le Q_i\le H`$, the scalar angles $`\beta_i=a_i\theta`$, the sums $`B_i`$ and $`\mathcal I=NH^2\int_{\mathbb R/\mathbb Z}`$. At each piece the two largest $`a_i h_i/Q_i`$ are comparable.

For the central part $`Z_i`$ and residual $`R_i`$ use [Tensor §2](../grid-lifts/tensor.md#2-scalar-arcs). Its estimates (1)–(3) remain valid. Indeed the disjointness of the scalar arcs at fixed $`Q_i`$ requires $`H^{1+3\eta}/N`$ small by a power, and the lift count of (2) there already includes the overlap term $`H^2/N`$. The scalar kernel estimates use the same multiplier lengths, all at most $`H`$ up to fixed constants. Choose $`\eta>0`$ sufficiently small after $`\delta,p`$.

Whenever $`a_j\gtrsim H`$ and $`i,j,k`$ are distinct, (1) and (3) there give

```math
\mathcal I(|Z_i R_j R_k|)\lesssim
P H^{3\eta}\left(H^{-1/2}+\sqrt{H/N}\right).
```

This saves a power, for any choice of $`i`$ by taking a large step among the others. For $`\mathcal I(|R_1R_2R_3|)`$ the argument of [Tensor §3](../grid-lifts/tensor.md#3-three-residuals) now applies using [the prime sum conclusion](short.md#6-prime-sums). Indeed in a failing sequence with $`\eta`$ tending slowly to zero the scalar square and residual supremum estimates force $`Q_i\lesssim1`$, each residual of size $`H^{-1}`$ up to subpowers on a set of measure $`\gtrsim H/N`$, and $`|B_1|\gtrsim H^{-1}`$ there after the one-center estimate. Conditioning on the common multiple of the first two steps gives the forbidden lift event for $`H B_1`$ with $`d=a_2/(a_1,a_2)`$.

## 2. Unequal preimages

On the scalar arcs write the centers as $`b_i/D_i`$ reduced and the actual preimages near $`\theta`$ as $`c_i/q_i`$, as in [Tensor §4](../grid-lifts/tensor.md#4-which-centers-agree). Thus

```math
D_i Q_i\le H^{1+\eta},\qquad
\|\theta-c_i/q_i\|\le H^\eta Q_i/(N h_i H a_i),\qquad
|Z_i|\lesssim1/(D_i Q_i).
```

Work on dyadic bands $`D_i\asymp A_i`$.

For any pair $`i,j`$ we claim

```math
\mathcal I\big(|Z_i Z_j|\mathbf1_{c_i/q_i\ne c_j/q_j}\big)
  \lesssim H^{2\eta} A_i A_j/N. \tag{1}
```

All fractions are taken modulo one. Write $`l=\operatorname{lcm}(a_i,a_j)`$, $`d_i=l/a_i`$, $`d_j=l/a_j`$. Conditional on $`x=l\theta`$, the scalar angles $`\beta_i,\beta_j`$ are independent uniform lifts of $`x`$ under $`d_i,d_j`$, respectively. Project the centers to

```math
l c_i/q_i=d_i b_i/D_i,\qquad l c_j/q_j=d_j b_j/D_j.
```

Each is within $`W_i=d_i H^\eta Q_i/(N h_i H)`$ or the corresponding $`W_j`$ of $`x`$. Both widths tend to zero by a power. Unequal original preimages give distinct projected centers, since equal projections would require their distance to be at least $`1/l`$, but the two errors total at most $`(W_i+W_j)/l`$.

Fix $`g_i=(D_i,d_i)`$ and $`g_j=(D_j,d_j)`$ at subpower cost. For given denominators the projected fractions have denominators $`r_i=D_i/g_i`$ and $`r_j=D_j/g_j`$. Each reduced projected fraction has at most $`g_i`$ original scalar fractions in its role, each allowing at most one lift above $`x`$. The conditional mean contribution per projected fraction in that role is thus bounded up to subpowers by

```math
\frac{g_i}{d_i D_i Q_i}=\frac1{d_i r_i Q_i}.
```

The number of distinct pairs of projected centers at distance at most $`W_i+W_j`$ is $`O(r_i r_j(W_i+W_j))`$. Indeed the nonzero scaled difference is divisible by $`(r_i,r_j)`$ and each value allows at most that many pairs. Their intervals intersect for length at most $`2\min(W_i,W_j)`$. Multiplying by both conditional bounds and integrating gives at most

```math
\lesssim NH^2\frac{W_i W_j}{d_i d_j Q_i Q_j}
  \lesssim H^{2\eta}/N
```

for each $`r_i,r_j`$. There are $`O(A_i A_j)`$ choices, proving (1).

## 3. The surviving centers

It remains to compute the integral of

```math
\sum_{\{i,j\}} Z_i Z_j B_k-2 Z_1 Z_2 Z_3.
```

All terms where the displayed central factors have unequal preimages give power savings. To see this split $`B_k=R_k+Z_k`$ on those terms. With two unlike centers and one residual, (1) and $`\sup |R_k|\lesssim P/H`$ give

```math
\lesssim P H^{1+4\eta}/N.
```

With three centers that do not all agree, some index $`v`$ differs from both others $`i,j`$. Choose the order with $`A_i\le A_j`$. Bound the unequal pair $`v,i`$ by (1) and the remaining factor by its supremum on this band. The resulting cost is

```math
\lesssim H^{2\eta}\frac{A_v A_i}{N A_j Q_j}
  \le H^{1+3\eta}/N
```

up to fixed factors. Both estimates save powers uniformly, and there are only subpower many bands.

We have therefore reduced each integral to terms where its displayed centers share a preimage, retaining the unrestricted $`B_k`$ in the two-center terms. The computation of [Grid lifts, Tensor §5](../grid-lifts/tensor.md#5-calculation-at-fixed-labels) proves the formula. The counting of large pair gcds there uses only the subpower step gcds and $`u_i\in(N h_i/2,N h_i]`$. The other losses and cutoffs use powers of $`H`$, with $`H^\eta/P`$ small by a power and $`P`$ below $`H^{.01}`$. These requirements hold here. Uniformity over a compact range of prime exponents follows by subsequence contradiction.

The proof of §§2–3, and the reductions to a prime sum event in §1, work also for $`H\le N^{1-\delta}`$. The upper exponent $`2/3`$ enters through [the bound for the shorter sum](short.md#4-assigning-points).
