# Counting prime multiples

[Theorems](README.md) · [Cubic application](cubic.md)

## 1. A weak square bound

For the scales in (1), the following estimate suffices for taking absolute values of individual Fourier terms. With $`W\ge1`$ polynomial, $`W^2/N`$ saving a power and $`F=F_i`$ with frequencies $`\le Y`$, put

```math
L_W(z)=\sum_{|n|\asymp_* W}|F(nz)|.
```

Use any common subpower range. On samples of spacing $`\gtrsim1/(Y W)`$ the number $`J`$ with $`L_W\ge1/B`$ is

```math
J\lesssim h W^2 B^2 \tag{6}
```

whenever $`W^2 B^2/N`$ saves a power.

Indeed take positive multipliers, handling negatives by conjugation of coefficients. For bins of length comparable to $`1/Y`$, let $`n_y`$ count pairs of a sample and multiplier entering the bin $`y`$ and $`f_y`$ the supremum of $`|F|`$ on that bin. By the [projection and supremum bounds (5)–(6)](../transverse-tags/README.md#3-from-discrete-to-continuous),

```math
\sum_y n_y^2\lesssim J W^2(1+J/Y),\qquad
\sum_y f_y^2\lesssim h.
```

Thus $`J^2/B^2\lesssim h J W^2(1+J/Y)`$ by Cauchy–Schwarz, and the term in $`J^2`$ on the right after multiplying by $`B^2`$ can be absorbed. For the two signs one suffices on half the samples with a factor of two in the threshold.

In particular for $`W=P`$ and any set of measure $`\lesssim P/N`$,

```math
\int_{\mathrm{set}} L_P^2\lesssim P/N. \tag{7}
```

For levels $`L_P\ge1`$ apply (6) on a maximal separated subset of the level set, using its intervals of radius $`1/(Y P)`$ to bound measure. Sum over dyadic levels through the polynomial pointwise bound. The estimate below one follows from the measure assumption.

## 2. Splitting the first role

We prove (3) first with the stated $`F_1`$. Assume failure and take a sequence with integral $`\gtrsim P/N`$. For $`W=P/D`$, fix a common subpower range in $`L_W`$ for this list large enough that

```math
A_p(t)\le L_W(pt)
```

for every $`p`$. Each nonzero $`m\asymp_*P`$ has boundedly many prime divisors in the given range since $`D\ge N^\epsilon`$. Thus

```math
\sum_p A_p(t)\lesssim L_P(t),\qquad
\int_E\left(\sum_p A_p\right)^2\lesssim P/N \tag{8}
```

by (7).

Keep a dyadic band $`L_W(pt)\asymp1/B`$ giving $`\gtrsim P/N`$ in (3). We have $`B\lesssim D`$, since $`B`$ larger by a sufficiently large subpower makes the total of all smaller values negligible by $`|E|\lesssim P/N`$ and the number of primes. Take a fixed partition of the circle into arcs of length comparable to $`D/X=1/(YW)`$, and let $`\mathcal Z`$ be the union of the arcs meeting this band of $`L_W`$. By (6), applied to one sample on each such arc after coloring the arcs into boundedly many separated families, the number of arcs satisfies

```math
J\lesssim K B^2/D^2. \tag{9}
```

The required saving follows from $`W^2B^2/N\lesssim P^2/N`$.

Writing $`k(t)=\#\{p:pt\in\mathcal Z\}`$, we have

```math
\int k(t)\,dt\lesssim D J D/X
  \lesssim (P/N) B^2.
```

Since the integrand on our selected band is $`O(k(t)/B)`$, this already implies $`B\gtrsim1`$.

## 3. Excluding small values

Suppose $`B`$ grows by a positive power after passage to a subsequence. At each contributing time there are primes satisfying $`pt\in\mathcal Z`$. We can require $`\gtrsim B`$ of them by deleting times with fewer than a sufficiently small subpower multiple of $`B`$ since each term costs $`O(1/B)`$ and $`|E|\lesssim P/N`$. The resulting set has measure $`\gtrsim P/N`$ by (8). In a partition of the circle into cells of length comparable to $`1/X`$ we can therefore take $`\gtrsim K`$ cells each containing measure $`\gtrsim1/X`$ of this set. For this last conclusion it is necessary to exclude arbitrarily thin portions. To do so consider the union of **all cells containing at least one of these times**. Every point of this union has $`\gtrsim B`$ primes mapping into a bounded enlargement of $`\mathcal Z`$.

If there are $`J_0`$ such cells, use the same projection square bound as in §1 on their midpoints, now at scale $`X`$ with multiplier size $`D`$. Count only the $`O(J)`$ target arcs in the enlargement. Cauchy gives

```math
J_0^2 B^2\lesssim J J_0 D^2(1+J_0 D/X).
```

By (9) and $`K D/X=P D/N`$ saving a power, $`J_0\lesssim K`$. This proves the asserted availability of cells by discarding small portions.

Choose one row in each of these cells, spacing them at a comparable scale by using one color. They satisfy the assignment bound at $`X,K`$ for counts, meaning the bound (2) multiplied by $`X`$. Indeed any covered row lies within distance $`O(1/X)`$ of its whole portion of measure $`\gtrsim1/X`$ in $`E`$. Enlarge all radii by this amount and use (2).

Apply [Dense Completion, Lemma 1](../dense-completion/README.md#1-a-graph-lemma) at

```math
N'=ND/P,\qquad h'=K/D^2,\qquad P'=D.
```

Then $`X=N'h'D`$, $`K=h'D^2`$, and by (1), $`D^3\le N'`$. The parameters $`N,N'`$ are polynomial in one another. Also $`h'`$ grows by a fixed power in the application if $`P/D`$ or $`h`$ does so. Each row has $`\gtrsim B`$ labels $`p`$ multiplying it into the $`J\lesssim h' B^2`$ selected bins, contradicting the lemma.

If $`h'\asymp_*1`$ instead, apply [Compressed Tags, Lemma 2](../compressed-tags/short.md#4-replicating-all-branches) with $`P'=D`$, since $`D^2/X\le P/(N h)`$ saves a power and $`D\le(N')^{1/3}`$. Equivalently one may pass to the square scale directly by subpower adjustments.

For either use, take further subsequences on which all the scale exponents have limits. The bin count may be used with parameter $`\max(1,B)`$, since $`B\lesssim D`$ and the hypotheses tolerate subpower losses. Thus $`B\asymp_*1`$.

## 4. The remaining terms

Now (9) gives $`J\lesssim K/D^2`$ and on the selected band $`A_p\lesssim1`$. The band contribution is therefore at most

```math
N^{o(1)}
\int_E\sum_{p:\,pt\in\mathcal Z}\min(1,|B_p(t)|)\,dt.
```

This saves a power against $`P/N`$ by the clipped sum form of [Compressed Tags, Theorem 2](../compressed-tags/README.md#1-angular-estimates), using (1), (2) and the [prime-dependent exclusion of labels](../transverse-tags/tagged.md#2-prime-dependent-label-exclusions). This contradiction proves (3).

For the optional exclusion in the first role, choose each prime in the pool independently with probability $`1/2`$. Keep just these primes in the product and remove from the first list all labels divisible by one of the chosen primes. Multiply each remaining coefficient by $`2^{1+\nu(v)}`$, where $`\nu(v)`$ counts the original pool primes dividing $`v`$. These factors are bounded by the polynomial height and $`D\ge N^\epsilon`$. The expected multiplier at the pair $`(p,v)`$, including removal and prime selection, is exactly $`1_{p\nmid v}`$. Now use the triangle inequality at each Fourier term of $`A_p`$ and the already proved uniform estimate for the modified lists.
