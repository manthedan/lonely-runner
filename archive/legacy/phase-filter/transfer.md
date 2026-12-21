# Broad marker windows and prime dilations

[Main results and proof index](README.md)

Use [the high and low counts](high.md#2-reduction-to-one-high-and-one-low-count) and the inserted tests (22). We prove that the left side of (23) tends to zero.

## 1. Moving the high position to time $`q\theta'`$

Fix $`p,q`$ and write $`\rho=p/q`$. On a tested column, both $`p,q`$ are units of the speed $`v`$. Recenter at an integer $`r_0`$ representing $`l/v`$ to sufficient precision there, zero modulo $`m`$. Change variables by

```math
\theta'=\rho(\theta-r_0)+r_0,\qquad
l'=\rho(l-vr_0)+vr_0.
```

For a high label $`p h`$ and its numerator $`k`$, use the new label $`q h`$ and numerator $`k'=k+(q-p)h r_0`$. The error is unchanged and the mask in $`G'`$ has period $`h`$. Thus $`G^+`$ becomes $`G'(q\theta')`$. The low hit of (22) at $`w`$ uses the same label and new numerator

```math
n'=\rho(n-wr_0)+wr_0.
```

Its error and the marker error are multiplied by $`\rho`$. Its new congruence is $`n'\equiv w l'/v\bmod p`$. The original low mask $`R_w(n)`$ becomes $`R_w(q n')`$, since $`p n\equiv q n'\bmod w`$ and $`p\nmid w`$. The marker's numerator condition $`m\mid l`$ is unchanged.

This is the [integer-representative transfer](../multiplier-exchange/transport.md#3-the-incidence-identity). In detail take a sufficiently high fixed power $`D`$ of $`pq`$. Sum over representatives $`r_0`$ modulo $`pqD`$ chosen zero modulo $`m`$ and require $`l-vr_0\equiv0\bmod qD`$. This maps bijectively to $`l'-vr_0\equiv0\bmod pD`$, with the new congruence ensuring integrality of the inverse low numerator. The old column occurs $`p`$ times, the new one $`q`$ times. Uniform time on the image interval gives the same laws by fixed periods, hence the original integral is $`1/\rho`$ times the transported one. For passage to joint limiting laws cap the full column counts on both sides first. The sparse products are uniformly integrable at each fixed $`p,q`$ by [the affine covariance theorem](../slope-colors/affine.md#1-statement). The new low masks are submasks of the old ones by monotonicity. Include the finitely many rational copies before passing to limits and then remove the caps. In the limiting laws the products on each side are integrable against the full column windows by the conditional sparse moments given ordinary observations. Congruence selectors depending on a column use only finitely many fixed residue choices at this step.

For $`P>0`$ let $`S_P`$ be the sum on marker columns in the horizontally selected box with $`m\mid l`$, $`p\nmid v`$ and $`z=N(v\theta-l)\in PJ`$, each weighted by the low count with

```math
N(w\theta-n)\in P I_1,\qquad n\equiv w l/v\bmod p,
  \qquad\text{original mask }R_w(n).
```

Time is again denoted by $`\theta`$. When $`q\in[Q,(1+\epsilon)Q)`$ with $`0<\epsilon<1`$ and $`P=p/Q`$, we have

```math
\mathbb E[(G^+-m')M_q]
  =\frac1P\,\mathbb E[(G'(q\theta)-m')S_P]
  +O\left(\frac{\epsilon+D_q+1/q}{q}\right), \tag{24}
```

with $`D_q`$ for the low containing list. We detail the errors after the transfer.

* The low mask loss in replacing $`R_w(qn)`$ by $`R_w(n)`$, with the given residue modulo $`p`$, has single mean at most $`O(\rho D_q/p)`$. Indeed $`p\nmid w`$ so this residue is independent of all the label's mask tests in the uniform numerator mean. For a fixed prescribed residue $`l/v`$ the conditional product of this lost count and $`G'(q\theta)`$ is bounded by a constant times the lost mean. Use the difference of the two conditional formulas at distinct centers, and at common centers bound by the lost single count since there is at most one high partner. The full marker mean is $`O(\rho)`$. Including the factor $`1/\rho`$ therefore costs $`O(D_q/q)`$.
* The restriction $`q\nmid v`$ can be removed at cost $`O(1/q^2)`$, since the unmarked column mean with $`q\mid v`$ is $`O(\rho/q)`$ and the conditional low mean for each residue choice is $`O(\rho/p)`$. Use the same product bound.
* Changing the two scaled windows to $`P I_1,PJ`$ costs the same bounds with a relative factor $`O(\epsilon)`$ from endpoint strips, using the full marker or low mean for the other position. Changing $`1/\rho`$ to $`1/P`$ has this cost too.

All these estimates use the ordinary **unmarked** full column windows as majorants, so there is no need here for a conditional first moment with the extra low numerator residue after observing horizontal bits.

## 2. A second moment

We claim for $`P\ge\sqrt p`$ that

```math
\|S_P\|_2\ll P^2/p. \tag{25}
```

Bound the second moment by using the full unmarked marker box, and condition on its ordinary data. At any two columns, distinct-center low pairs contribute at most $`O((P/p)^2)`$ by the conditional sparse product formula. A common low center requires $`l/v=l'/v'\bmod p`$ since every low speed is a unit, with the same election in both positions. This part is bounded by $`O(P/p)`$ when the residues match.

The full column count in this box has second moment $`O(P^2)`$. The expected number of ordered column pairs with $`p\nmid vv'`$ and matching residues is $`O(P+P^2/p)`$. Indeed for independent columns apply [the two-numerator formula](../pair-incidence/positions.md#2-the-two-numerators), with the fixed level $`p`$ and the two spans of length $`O(P)`$. The numerators at such columns are independent uniform residues. Proportional columns contribute $`O(P)`$ even without any congruence. On a nonzero layer only equality can occur. On layer zero, use the [primitive intensity calculation](../relative-colors/README.md#4-a-mixed-conditional-identity) in dimension $`D=d+1\ge3`$. Group the two nonzero multipliers by their maximum absolute value $`k`$ to get a bound $`O(P\sum_{k\ge1} k/k^D)`$.

Thus the second moment is

```math
O(P^4/p^2+P^2/p+P^3/p^2)=O(P^4/p^2),
```

as asserted.

## 3. Cancellation over the small primes

Write $`\delta_p=\max_{q\in\mathcal Q}D_q`$ for the original high containing list. Within a bin $`[Q,(1+\epsilon)Q)`$ let $`k`$ be the number of primes of $`\mathcal Q`$ in the bin. For these primes,

```math
\left\|\sum_q(G'(q\theta)-m')\right\|_2
  \ll \sqrt k+k\sqrt{\delta_p+1/Q}.
```

Indeed the variances are bounded, while the covariance on two distinct primes equals the mean at common centers by [the conditional moments](../slope-colors/README.md#1-statement). Apply [the common-center estimate for two prime dilates](../pair-sparse/dilations.md#2-batches-of-dilates) using (20) on the high containing list after division. The resulting bound is $`O(\delta_p+1/p+1/Q)`$.

By Cauchy–Schwarz and (25), the sum of the main terms in (24) over this bin costs

```math
O\left(\frac{\sqrt k+k\sqrt{\delta_p+1/Q}}{Q}\right).
```

Take consecutive geometric bins starting at $`\min\mathcal Q`$. For each occupied bin $`P=p/Q\ge\sqrt p`$. The sum of $`k/Q`$ is bounded by (21) and the sum of $`\sqrt k/Q`$ tends to zero at fixed $`\epsilon`$ by $`k\le2Q`$ and the geometric increase. Thus the total main contribution tends to zero. The error in (24) sums to $`O(\epsilon)+o(1)`$ by (21). Letting $`\epsilon`$ decrease, (23) and (19) prove [the proposition](high.md#1-statement-and-notation).
