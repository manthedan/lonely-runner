# Obtaining exact grid membership

[Main results and proof index](README.md)

Use the notation of [Common factors](factors.md). We first record the conversion from a deterministic approximation to a common divisor on an event of positive probability.

## 1. A single approximation

Suppose $`u\le N^C`$ is deterministic and, on the support of a triple law satisfying the pair bound and (2),

```math
d_*(F,u)\le\eta. \tag{11}
```

Here $`\eta`$ may also tend to zero. Fix an absolute sufficiently small $`h>0`$. By [the entropy partition for highly frequent powers](../positive-grid/entropy.md#2-a-partition-enforcing-most-of-the-highly-frequent-powers), starting from the trivial partition, there is a cell of probability bounded below with the following conclusion. If $`Q`$ is the lcm of powers dividing each role individually with conditional probability at least $`1-h/2`$, there is a fixed $`g\mid Q`$ with

```math
Q/g=N^{o(1)},\qquad
\Pr(g\nmid X_i\mid\text{cell})<h\quad(i=1,2,3).
```

That argument uses just the pair bound, list sizes and polynomial upper bound, the first test of (2) and the bound on $`M_N`$. In particular no assertion of a nearly linear pair height is needed.

Each prime power of $`u`$ missing from $`Q`$ fails to divide $`F`$ with conditional probability at least $`h/2`$. Summing (11) in this cell therefore gives $`D(u,Q)\le 2\eta/h`$. Thus

```math
D(u,g)\le 2\eta/h+o(1),\qquad
\Pr(g\mid X_i\text{ for all }i)\gg1. \tag{12}
```

Indeed in the cell at most $`3h`$ of the probability is lost. The deterministic $`g`$ can be chosen for any further conditioning on events of probability bounded below where (11) holds, since the original bounds persist there with changed constants.

If (10) holds, restrict to its event and discard a further $`o(1)`$ of conditional probability by Markov's inequality to obtain (11) with $`\eta=o(1)`$ and $`u=b_N`$. By (8) all labels are at most $`uN^{b+o(1)}`$ with probability tending to one there. Since $`u\le gN^{o(1)}`$ by (12), the common grid (4) follows.

## 2. A strict gain by resampling

Keep the chosen position $`i`$ in [the resampling](factors.md#3-conditional-resampling). Suppose (9) fails. Pass to a subsequence where the expected distance is bounded below. Because the two copies have exchangeable joint law and all distances are bounded by $`2C`$, there are fixed $`\gamma,\rho>0`$ such that

```math
\Pr(D(F',F)\ge\gamma)\ge \rho.
```

Choose $`\eta<\rho/4`$ so small that $`6\eta/h<\gamma/2`$. Use the [bounded coverings by balls](factors.md#1-size-and-approximation) at this precision on both copies. We find deterministic $`u,v\le N^C`$ such that

```math
D(F',F)\ge\gamma,\qquad
d_*(F,u),\ d_*(F',v)\le\eta \tag{13}
```

together with (8) hold with probability bounded below. Indeed before fixing the two balls the covered mass of this event is at least $`\rho-2\eta-o(1)`$.

Condition on this event. Apply (12) to the first triple, obtaining $`g`$, and condition further on success of its three divisibilities. Apply (12) to the second triple to obtain $`g'`$ and require its three divisibilities too. Both applications are valid since each marginal triple retains the required bounds under any joint conditioning of probability bounded below. The final event has probability bounded below.

Set $`G=\operatorname{lcm}(g,g')`$. Our retained label $`X_i`$ is divisible by $`G`$. By (12) and (13),

```math
\begin{aligned}
  D(\operatorname{lcm}(F,F'),G)
  &\le D(F,g)+D(F',g')\\
  &\le 2\eta+4\eta/h+o(1)<\gamma/2.
\end{aligned}
```

But $`\operatorname{lcm}(F,F')=F N^{D(F',F)}\ge F N^\gamma`$. Thus $`G\ge F N^{\gamma/2}`$ throughout this event. By (8) we have

```math
\Pr\big(X_i\in G[N^{b-\gamma/3}]\big)\gg1.
```

The probability here can equally be taken in the original triple law since the assertion about $`X_i`$ uses only the retained label.

## 3. Proof of Theorem 1

In the box case (9) holds in a role other than the box, so (10) and §1 yield (4). Otherwise start with the first position. If (9) holds, again obtain (4) on a subsequence. If it fails, use §2 to find a grid with a strict gain in the first position and condition on its success. Repeat with the second and then the third position. All hypotheses persist under these restrictions. At any stage the common-grid conclusion gives (4) for the original law on the resulting subsequence. If all three gains occur, take the minimum of the three fixed savings. The retained probability is bounded below in the original law and gives (5), completing the proof.
