# Earlier cutoffs

[Statement and proof index](README.md)

## 1. The two selections at lead zero

Let $`F`$ be the singular carrier in [the division argument](division.md#2-an-absolutely-continuous-part). The process $`P`$ outside $`F`$ has no announced point of $`X`$ by [the score argument](score.md#5-excluding-announced-times).

Conversely the diffuse points of $`X`$, meaning its actual points off the time atoms of its natural compensator, have predictable intensity bounded by the deterministic full intensity, by [the diffuse compensator theorem](../profile-clocks/diffuse.md#2-the-density-is-invariant-in-time) applied to the natural filtration. This application uses the raw bound, stationarity, rational dilations and the exact pair assumption. The test selecting observed points on $`F`$ is predictable also on original candidate marks in the full filtration. It uses their deterministic projection to $`c`$ and the projected strict past. On the original intensity times the process law its integral in any unit time interval is $`R(F)=0`$. Hence no actual diffuse point of $`X`$ lies on $`F`$ after projection. This proves [Theorem 1](README.md#2-reduced-observations-and-singularity) at lead zero.

## 2. Delaying all observations by a fixed amount

In fact the full likelihood ratio for distinguishing the two measures in (2) is unchanged by any fixed delay. Set

```math
M_H=K_H+R_H,\qquad f_H=\frac{dK_H}{dM_H},\qquad
d_H=\int f_H^2\,dM_H.
```

Treat $`f_H`$ also as a function on the full candidate and strict history by discarding the last $`H`$ units. It is the conditional expectation of $`f_0`$ for that projection under $`M_0`$, so $`d_H\le d_0`$. As $`H\downarrow0`$ we have $`d_H\to d_0`$ by $`L^2`$ martingale convergence, since the increasing earlier histories generate the full strict history.

On the mark gate $`U_q`$, the same transformation $`\Psi_q`$ as in (3) sends the earlier observation with lead $`H`$ to the earlier observation with lead $`H/q`$. For both $`K_H`$ and $`M_H`$ the pushforward is the corresponding measure at $`H/q`$ divided by $`q`$. Therefore $`f_{H/q}\circ\Psi_q`$ is the conditional expectation of $`f_H`$ given this map on $`M_H|_{U_q}`$. By Jensen,

```math
\frac1q d_{H/q}\le\int_{U_q}f_H^2\,dM_H.
```

Sum over $`\mathcal Q`$ and divide by $`T`$. The left side tends to $`d_0`$. The right side tends to $`d_H`$ by (4), since $`f_H\in[0,1]`$ and the mark marginal of $`M_H`$ is $`2\tau`$. Thus $`d_H=d_0`$ and equality of the two $`L^2`$ norms implies $`f_H=f_0`$ almost everywhere on $`M_0`$.

The test $`f_0=1`$ is a singular carrier, since $`dR/dM_0=1-f_0`$. Its complement gives precisely the absolutely continuous part of $`K`$ relative to $`R`$. By §1 the selected points are exactly the announced ones among those observed. Using $`f_H=1`$ gives the very same selection and is a singular carrier at lead $`H`$, proving the theorem.

One may even take a single test unaffected by arbitrary changes in any bounded time strip of the earlier observation. Use the limit superior of the indicators $`f_n=1`$ over the positive integers $`n`$, reading $`f_n`$ with the corresponding cutoff. It agrees with the original test almost everywhere for both measures, and changing a bounded strip affects only finitely many of its terms. This last version concerns recentered earlier histories under the two laws in (2).
