# A prime in one multiplier at the square-root threshold

## 1. Formula

We use the [three grid hypotheses and tensor formula](../grid-fibers/trilinear.md#1-three-grids) with the size condition there changed to

```math
H=N^{1/2+o(1)}.
```

In particular $`v_i=a_i u_i`$ with $`u_i\in(Nh_i/2,Nh_i]`$, $`h_i^{\pm1}\lesssim1`$, pairwise step gcds of subpower size, at least two steps of size $`H N^{o(1)}`$ and the remaining step no larger up to subpowers. All triples of labels supporting the separated weights $`f_i`$ are primitive. Use $`\lesssim`$ for subpower losses.

Choose any one position as position 1 and designate another one with a large step as position 2. Select primes $`\pi\in[P,2P]`$ with

```math
P=N^{p+o(1)},\qquad 0<p<10^{-7},
  \qquad (\pi,a_1a_2a_3)=1.
```

Give them arbitrary complex weights $`|b_\pi|\lesssim1`$. In the left side of (1) of the cited formula insert the factor

```math
\sum_{\pi\mid m_1} b_\pi,
```

and in the right side insert $`\sum_\pi b_\pi/\pi`$ in the main term. Then the resulting formula still holds with a power-saving error. The power can be chosen uniformly for $`p`$ in any fixed compact subinterval by subsequence contradiction.

Use the smooth dyadic and sign splitting in that proof. On one piece put

```math
\begin{aligned}
  F_i(\beta)&=\frac1N\sum_{v_i=a_i u_i}f_i(v_i)e(u_i\beta),\\
  B_1(\theta)&=\frac1H\sum_\pi b_\pi
    \sum_{n\ge1}\phi_1(Q_1\pi n/H)
    F_1(\sigma_1\pi n a_1\theta).
\end{aligned}
```

For $`i=2,3`$ use a single choice of prime replaced by 1, of weight one. Write $`\mathcal I=NH^2\int_{\mathbb R/\mathbb Z}`$ as there. We need the main term for $`\mathcal I(B_1 B_2 B_3)`$. All tests are in bounded smooth families of compact support in $`(0,\infty)`$ after dividing out common subpowers if needed.

## 2. Scalar arcs

The arcs in the **scalar** variable $`\beta=a_i\theta`$ are separate for the three roles. Suppress $`i`$ and write $`\pi`$ also for the possible trivial choice in that position. Take small fixed $`\eta>0`$. On

```math
\beta=b/D+\epsilon_0,\quad (b,D)=1,\qquad
D Q\le H^{1+\eta},\qquad
  \left|\frac{N h H}{Q}\epsilon_0\right|\le H^\eta,
```

define $`Z`$ by keeping in $`B`$ the labels with $`D\mid\pi u`$ for each prime term. Put $`Z=0`$ elsewhere and $`R=B-Z`$. These scalar arcs are disjoint at fixed $`Q`$, since the product of the maximal squared denominator and the maximal width is $`\lesssim H^{1+3\eta}/N`$.

The basic estimates are

```math
\begin{aligned}
  |Z|&\lesssim1/(D Q),\qquad
    \mathcal I(|B|^2)\lesssim H/Q,\qquad
    \mathcal I(|Z|^2+|R|^2)\lesssim H^{1+\eta}/Q,\\
  &\sup |R_1|\lesssim P/H,\qquad
    \sup |R_i|\lesssim1/H\quad(i=2,3).
\end{aligned} \tag{1}
```

Indeed the count of multiples at $`\pi`$ gives $`|Z|\lesssim\sum_\pi(\pi,D)/(\pi D Q)`$, proving the first bound by the divisor estimate. Summing its square over the arcs proves the asserted square bound for $`Z`$.

For $`B`$ use Parseval with the subpower divisor multiplicities of $`\pi n u`$. For the pointwise bound at each prime of the first role use the scalar proof in [Grid fibers §2](../grid-fibers/trilinear.md#2-rational-arcs-and-scalar-estimates) at the angle $`\pi\beta`$ with multiplier length $`L=H/(Q\pi)`$. To spell out the compatibility, if the collinear case there occurs, the controlling reduced fraction $`a/r`$ at $`\pi\beta`$ has $`r\le L`$. Unless the kernel already has arbitrary power decay off its real strip,

```math
|\pi\beta-a/r|\le H^\eta/(N h L)
```

using the local difference. Thus the corresponding fraction at $`\beta`$ has denominator $`D\le\pi r\le H/Q`$ and lies in the indicated strip. The condition $`D\mid\pi u`$ is exactly $`r\mid u`$. The required deletion has therefore occurred. In the other cases that proof allows any deletion. Summing gives (1), and using $`\pi=1`$ gives the other roles.

The following bound controls overlap without assuming disjointness of the original arcs across roles. For a scalar central factor $`Z(\beta)`$ and $`d=H N^{o(1)}`$,

```math
NH^2\int (\mathcal L_d Z)^2
  \lesssim H^{4\eta}(1+H^2/N). \tag{2}
```

Indeed work on $`D\asymp D_0`$, $`(d,D)=g`$ with fixed $`g\mid d`$. The projected fractions at $`d\beta`$ have denominator $`D/g`$. At a fixed projected fraction there are at most $`g`$ choices of original fraction, and each admits at most one lift at a given point of projection. The projected intervals have radius $`\lesssim H^\eta Q/N`$.

By separation of the projected fractions, the supremum of the lift mean of this piece is

```math
\lesssim \frac{g}{H D_0 Q}
  \left(1+\frac{D_0^2}{g^2}
  \frac{H^\eta Q}{N}\right).
```

Its integral in the normalization of (2) is $`\lesssim H^{1+\eta} D_0/g`$ by counting original arcs. Multiply these two bounds, use $`D_0\le H^{1+\eta}/Q`$ and sum over subpower many choices by the triangle inequality. This gives (2).

For positions $`i,j`$ with $`a_j\gtrsim H`$, let $`A_j`$ be any of $`B_j,R_j,Z_j`$. Conditional on $`\operatorname{lcm}(a_i,a_j)\theta`$, the scalar phases at $`i,j`$ are independent uniform lifts by the Chinese remainder theorem. The multiplicity at $`i`$ is $`d=a_j/(a_i,a_j)=H N^{o(1)}`$. Hence by (1)–(2),

```math
\mathcal I(|Z_i A_j|)
  \lesssim H^{1/2+3\eta}(1+H^2/N)^{1/2}. \tag{3}
```

Thus $`\mathcal I(|Z_i R_j R_k|)`$ saves a fixed power for any permutation, using a large-step position as $`j`$ and (1) at $`k`$.

## 3. Three residuals

We have a power saving in $`\mathcal I(|R_1 R_2 R_3|)`$ for all sufficiently small fixed $`\eta`$. Otherwise take a sequence with $`\eta\to0`$ sufficiently slowly retaining all estimates with subpower losses as in [Grid fibers §3](../grid-fibers/trilinear.md#3-the-terms-with-at-most-one-center). Keep dyadic amplitudes carrying a lower bound of subpower size, discarding terms below $`N^{-10}`$ first.

By the square bounds and the two suprema at $`i=2,3`$, every $`Q_i\lesssim1`$ and all amplitudes are $`\gtrsim1/H`$. The first amplitude is also $`\lesssim1/H`$, since on a level $`|R_1|\ge D/H`$ the contribution is $`\lesssim 1/D`$ by using the square of $`R_1`$ and the suprema on the other two roles. The selected set therefore has ordinary measure $`\gtrsim H/N`$. On such a set we can require $`|B_1|\gtrsim1/H`$ since the alternative of a central term of comparable size is negligible by (3) and (1) at $`R_3`$.

In particular the two scalar events $`|B_1|\gtrsim1/H`$ and $`|R_2|\gtrsim1/H`$ have joint measure $`\gtrsim H/N`$, and each separate measure is $`\lesssim H/N`$. These are genuinely scalar tests because we used the separate arcs of §2. Projecting onto $`\operatorname{lcm}(a_1,a_2)\theta`$ gives independent conditional lifts. Thus at multiplicity $`d=a_2/(a_1,a_2)=H N^{o(1)}`$, at least $`d N^{-o(1)}`$ first-role lifts meet the $`B_1`$ event on a set of measure $`\gtrsim H/N`$. Indeed the lesser conditional fractions contribute negligibly to the intersection by the measure bound on the second role. This contradicts [the prime sum estimate](short.md#3-consequence-for-prime-sums), applied to $`H B_1`$ with $`L=H/Q_1`$.

## 4. Which centers agree

By (1)–(3) and §3 we need only the integrated terms

```math
\sum_{\{i,j\}} Z_i Z_j B_k-2 Z_1 Z_2 Z_3
```

summed over unordered pairs. For a scalar fraction $`b_i/D_i`$ in role $`i`$ use its specific preimage $`c_i/q_i`$ under $`a_i`$ near $`\theta`$ with $`q_i\le a_i D_i`$.

If two such preimages in an integrated term are different, then

```math
\frac{1}{a_i a_j D_i D_j}\le
  \left\|\frac{c_i}{q_i}-\frac{c_j}{q_j}\right\|
  \lesssim \frac{H^\eta}{NH}
\max(Q_i/a_i,Q_j/a_j).
```

Thus $`D_i D_j\max(Q_i,Q_j)\gtrsim N H^{-\eta}`$ and
$`|Z_i Z_j|\lesssim H^\eta/N`$. One of these two steps is large, so (3) applies to their product. By Cauchy and (1) at the remaining role the contribution has magnitude at most

```math
\lesssim
  \left(\frac{H^\eta}{N} H^{1/2+3\eta}(1+H^2/N)^{1/2}
H^{1+\eta}\right)^{1/2},
```

a power saving. Therefore in each remaining integral all displayed centers must have the **same preimage** $`c/q`$. No restriction on centers in the unexpanded $`B_k`$ is required.

## 5. Calculation at fixed labels

Use $`T_i=Q_i H/(a_i h_i)`$, $`T_*=\min T_i`$ and $`\Lambda=T_*/\prod Q_i`$ as in [Grid fibers §4](../grid-fibers/trilinear.md#4-summing-the-centers). Each pair of $`T_i`$ has minimum comparable to $`T_*`$ and $`\Lambda\lesssim1/Q_i`$ for every $`i`$. Fix labels on the primitive support. Leave aside $`N^{-3}\prod f_i(v_i)`$ and the prime weight $`b_\pi`$. Write

```math
W_1=\pi v_1,\quad W_2=v_2,\quad W_3=v_3,\qquad
G_\pi=(W_1,W_2,W_3).
```

At the common preimage $`c/q`$ each required central divisibility is $`q\mid W_i`$. The scalar denominator in that test equals $`q/(q,a_i)`$.

The integrated absolute bound after summing the numerators, at fixed labels and prime, is

```math
\lesssim H^\eta\Lambda G_\pi/\pi. \tag{4}
```

Indeed the integration variable $`z=NH^2(\theta-c/q)`$ has duration $`O(H^\eta T_*)`$ from the two required strips. Each such strip is determined by $`q`$ and $`z`$, independently of $`c`$. The three multiplier counts before their factors $`1/H`$ are $`O(H/Q_i)`$ with an extra $`1/\pi`$ in the first position. For three centers the sum over $`q\mid G_\pi`$ and reduced numerators costs $`G_\pi`$. For two centers at $`i,j`$, $`q\mid(W_i,W_j)`$ and the sum over all reduced numerators is a Ramanujan sum at $`n_k W_k`$. Its absolute value is $`\lesssim(q,n_k W_k)`$. Averaging over the full initial interval of positive $`n_k`$ of the indicated length gives a bound of $`\lesssim(q,W_k)\le G_\pi`$ by expanding the remaining gcd in divisors. There are subpower many $`q`$. This proves (4).

By primitivity, $`G_\pi=1`$ unless both $`v_2,v_3`$ are divisible by $`\pi`$, when it equals $`\pi`$. The exceptional-prime triples where $`\pi`$ divides **either** $`v_2`$ or $`v_3`$ cost in total $`\lesssim H^\eta/P`$ after summing (4) and restoring the weights. Indeed each position separately has at most $`\lesssim N/\pi`$ such labels because the steps are coprime to $`\pi`$, and the simultaneous condition costs both fractions. The continuum terms for these exceptions have the same negligible bound, on taking $`\eta`$ sufficiently small after $`p`$.

For other triples the pair gcds are unchanged. Discard $`\Lambda<H^{-.1}`$ and all triples with an original pair gcd above $`H^{.1}`$ as in [Grid fibers §4](../grid-fibers/trilinear.md#4-summing-the-centers), now with the factors $`1/\pi`$ in (4). The sum of these factors is subpower. Thus $`Q_i\lesssim H^{.1}`$, and for each opposite gcd $`d_k=(W_i,W_j)\le H^{.1}`$ every $`q\mid d_k`$ passes the scalar denominator cutoffs at the required centers.

The same central calculation now applies. Three centers have $`q=1`$. With two centers, summing all the reduced numerators at all $`q\mid d_k`$ gives $`d_k\mathbf1_{d_k\mid n_k}`$ since $`(W_k,d_k)=1`$. Each resulting effective multiplier length is at least $`H^{.7}`$ and the real frequencies on the common strips are $`O(H^\eta)`$. Replacing the smooth sums by integrals by Poisson summation and extending $`z`$ by rapid decay gives the same continuum expression $`\Xi`$ of Grid fibers §4 divided by $`\pi`$, up to arbitrary power accuracy. The extra $`1/\pi`$ comes from the first multiplier length. The four coefficients sum to one. Restoring all weights and summing the pieces proves the formula.
