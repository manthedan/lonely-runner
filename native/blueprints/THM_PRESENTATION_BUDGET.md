# Arbitrary rank at a linear logarithmic cost

[THM_PRESENTATION_BUDGET](../claims.jsonl) · AI-assisted proof for independent review.

Steps 1–14 and the definitions of $`v`$ and $`\delta`$ are in [Coprime Completion](THM_COPRIME_COMPLETION.md).

**Step 15 [OBJ_PRESENTATION_BUDGET].** For $`V`$ a set of $`n`$ pairwise coprime positive speeds, the conclusion of [Coprime Completion Step 1](THM_COPRIME_COMPLETION.md) holds for $`n\ge\exp(2\cdot10^6)`$ under this alternative assumption. Write $`\varepsilon=10^{-300}`$. On at least $`(1-\varepsilon)n`$ speeds the column of speeds lies in the real column space of some integral matrix $`U`$ with $`d`$ columns, satisfying

```math
\sum_{j=1}^d \log\left(n(1+\max_i |U_{ij}|)\right)\le\varepsilon n.
```

In particular this allows growing rank, without any bound on a pivot denominator.

**Step 16 [15].** We match the bounded Fourier modes simultaneously. Restrict $`v`$ to the presented rows. Take a maximal independent subset of the vectors $`hU`$ with integral $`h`$, $`\|h\|_\infty\le n^3`$ and $`hv=0`$. Put them in a matrix $`R`$. The coefficient vector expressing $`v`$ in $`U`$ is in its kernel. By solving for pivot coordinates and multiplying by the pivot minor, choose an integral matrix $`B`$ whose columns span that kernel and whose entries are minors of $`R`$ up to signs (use $`I`$ if empty). Every such minor is bounded by

```math
d!\prod_{j=1}^d n^4(1+\max_i|U_{ij}|)\le e^{5\varepsilon n}
```

since $`d\le n`$. The rows of $`U'=UB`$ have sup norm at most $`e^{7\varepsilon n}`$ and their torus model agrees with the speed circle in all Fourier coefficients with $`\|h\|_\infty\le n^3`$. Indeed $`hv=0`$ implies $`hU'=0`$ there and the converse holds at every height.

**Step 17 [16, THM_VOLUME_ANCHOR, THM_GAIN55].** A direction of at least $`0.51n`$ rows gives Step 6 by the integral multipliers argument in Step 7. Otherwise on each line the merged width at radius $`1/n`$ is at most $`1-10^{-14}`$ by THM_GAIN55 on the distinct integer multipliers, or directly for a singleton. Suppose no plane (linear subspace of dimension at most two) contains $`(1-10^{-80})n`$ rows. Apply the [volume lemma](../../archive/legacy/torus-lines/volume.md#appendix-a-a-lower-bound-on-the-measure-of-avoidance) to the merged widths, one forbidden arc on the primitive character per component of each line union. The sum in every subspace is at most $`\rho=1-10^{-80}`$ times dimension, since every plane has width at most $`2\rho`$ and total width is at most two. Hence torus avoidance is at least $`(1-\rho)^{2/\rho}>10^{-240}`$.

Add independent shifts of Fejér density of order $`n^3`$ to every coordinate in both models. The smoothed laws are identical by Step 16. Each shift has mean distance at most $`4\log(n)/n^3`$ by integrating the bound $`\min(n^3,1/(4n^3\|x\|^2))`$. Each row has uniform marginal in either model, so the total comparison loss is at most $`16\log(n)/n^2`$. Increasing the radius on the circle to $`\delta`$ costs at most $`2n e^{-n/100}`$. Restoring missing labels costs at most $`2\varepsilon n\delta`$. This leaves more than $`e^{-200n}`$.

**Step 18 [1,17].** Otherwise restrict $`U'`$ to the large plane. Its rank is two since rank one was already handled. Two independent columns span the restricted speed column. Cramer's rule on two rows supplies a common denominator at most $`2 e^{14\varepsilon n}`$ and integral pivots with the original two columns as coefficients. These and the number omitted meet Step 1 with $`d=2`$. This proves Step 15.

**Step 19 [exact checks].** verify_coprime_completion tests 10,306 vector CRT suffix laws, 8,277 individual extensions, 5,004 ordered threshold lists including infinite sizes and ties, and 83 simultaneous kernel reductions with 922 nontrivial relation records. These finite diagnostics supplement the proof.
