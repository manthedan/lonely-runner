# One compression for all factors

[Results](README.md) · [Counts](tilts.md) · [Missing agreements](comparison.md)

Use the notation of [the test](README.md#1-the-test). Write $`R_l^+=R_\epsilon-R_l^-`$, so these roots have a qualifying partner in their own label residue modulo $`l`$. We will prove

```math
\limsup_*\Psi(R_l^+)\le 512M(d+\tau). \tag{20}
```

## 1. A common change

In (1), after choosing $`l`$ also choose a uniform prime $`k\in[l/4,l/2]`$. For each root of residue $`j`$ use the changes in [Counts §3](tilts.md#3-local-tests-at-a-residue) and then a uniform translation by a residue $`j'\bmod k`$ supported at $`k`$. Use $`t=k/l`$, so the target width $`th`$ is in $`Q=[H/4,H]`$.

Erase failures $`D_j`$ at the root's residue. This costs $`o_N(1)`$ in (1) at fixed $`H,\delta`$. Indeed for fixed $`l,k`$ before averaging, drop the partner requirement at failing roots. By the second observation property of that reference the resulting integral is at most

```math
2Mm \left\langle
1_{\{H\le h\le2H\}}1_{E_l}\sigma_{lk}\right\rangle.
```

Here each root residue costs at most $`2Mm/l`$ by the marked first intensity. By the first observation property and the bound $`B/l^n`$ of [Counts §1](tilts.md#1-cost-of-the-test), the displayed quantity is at most

```math
\frac{2Mm B}{l^n}
  \left\langle 1_{\{H\le h\le2H\}}\sigma_{lk}\right\rangle.
```

After normalization the remaining average tends to zero by the same reference. This justifies the change even after imposing a condition of probability at most $`B/l^n`$.

On every remaining root of $`E_l`$, in each real factor the short vector survives the first step because it belongs to the preimage of the hyperplane at $`l`$. Its image survives the second step and reduces into the defined target hyperplane at $`k`$ by the rule for the second step read downwards. The width compensation keeps its norm unchanged before covolume normalization under the common identification, and normalization multiplies its original length by $`t^{1/r_i}`$, by the [index calculation in Real Flags](../real-flags/exchange.md#3-the-other-places-and-the-lattice). The last integral translation changes none of this. The finite factors obey exactly this survival and scaling by [the rule for finite frames](../finite-neighbors/frames.md#1-the-frame-data), also [across the allowed charts](../mixed-neighbors/measure.md#4-several-changes-of-coordinates). Thus the target test $`F_{k,t}`$ of (18) holds.

## 2. The partner

The root and its partner still belong to the ordinary cell. Their new time difference in absolute value is at most

```math
\frac{L_x+L_y}{4}+\frac{L_x}8.
```

They therefore overlap in length at least $`L_x/8`$, since the overlap is the minimum of the two lengths and half their sum less the center distance. The new root center is within $`[-M,M]`$. Its entire interval lies in $`W=[-2M,2M]`$.

On any target sample the sum of lengths of all roots with this overlap property inside $`W`$ is at most

```math
16\int_W (N_1(s)-1)_+\,ds.
```

Indeed the sum of their overlap lengths is bounded by the integral of $`N_1 1_{\{N_1\ge2\}}\le2(N_1-1)_+`$.

Now sum over source residues and average over target residues, using the [exact root identity](../mixed-neighbors/compare.md#2-the-changes-at-an-ordered-pair) at this fixed pair of primes. The multiplier is $`l/k=1/t`$. Discard all source conditions after the change. The successful weighted root integral for the given $`l,k`$, before the factors in (1), is at most

```math
\frac{16}{t}
  \left\langle 1_{\{h\in Q\}} 1_{F_{k,t}}
\int_W(N_1(s)-1)_+\,ds\right\rangle.
```

Use (19) with (18). The **same** box bound $`\eta(H,\delta)`$ applies to every prime choice. Since $`t/k=1/l`$, after multiplication by $`l^n/B`$ the result is at most

```math
256M(1+1/k)^n\big((\log 4)(d+\tau)+\eta(H,\delta)\big).
```

This used only one root count across the entire tuple. Average over $`l,k`$ and take the stated limits, with $`n`$ fixed as $`N\to\infty`$. This proves (20).

Adding (14) and (20), taking upper limits in $`N`$ and $`\delta`$ in that order, and then the lower limit in $`H`$ gives (3). This proves Theorem 2.
