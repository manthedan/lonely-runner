# Passing to the endpoint

[Statement](README.md) · [Projection](projection.md)

## 1. The first reductions

Suppose the graph gives counterexamples for a sequence of $`\alpha`$ decreasing to $`10/27`$ from above. Work inside each sequence separately at first. In this chapter references to numbered formulas use the numbering in Finer Rows. Set

```math
\beta_0=3-1/\alpha,\qquad .30<\beta_0<.301.
```

Apply [Finer Rows, Ranges](../finer-rows/ranges.md). Here are the changes needed.

* In (4) replace $`3.019`$ by $`3.020`$. The second margin stays positive since $`4-k-3\beta>0`$. The alternatives in (5) now have $`t<.102`$ in the first case and the same lower limit $`t\ge1/4`$ and bound on $`\sigma`$ in the second. In (6) use $`.051`$. All tests with an upper threshold $`1/3`$ still have a strict saving, as do the comparisons in the completion argument.
* In (16) and its uses the upper bound for $`\gamma=5\beta_0`$ becomes $`1.505`$, still below 2. In the first four-step count the strict rank comparisons persist since $`4-2\beta-k>0`$ and $`1-3\beta>0`$.
* For $`t<.102`$ the proof in [High degree](../finer-rows/dense.md) and [Lifting](../finer-rows/lift.md) applies with the following thresholds. In (18) we have $`\rho>.699`$. Use $`.69`$ for the large class threshold. The ambiguity cost is then $`\lesssim R P^{.62+2t}P^2`$, saving a power against $`R P^3`$. We still have $`3t<1`$. In (21) the lower bound $`J-2\omega`$ exceeds $`.68`$. After (23) we have $`g'\ge7-23\beta_0>0`$ and $`g'-(2+\beta-k)\ge8-24\beta_0>0`$, with the exponent $`47\beta_0-13<1.15`$ for $`(W')^2/T'`$. Both right exponents exceed $`.699>2(.15)`$. The assignment contradiction is therefore available within each sequence.

We henceforth have $`t\ge1/4`$. In (3) take a fixed $`\xi=10^{-5}`$, uniform in these counterexamples, since $`k<3.1`$ and $`t\ge.05`$ as in [Active Lifts, Normalization §2](../active-lifts/normalize.md#2-pairs-and-classes). The same fixed power exclusion works at (13) for the lifted right vertices.

For reference, write $`P^{o(1)}`$ for the allowed subpower factors. Use

```math
\begin{gathered}
\beta=3-\lim\log_P N,\quad k=2+\lim\log_P h,\quad
t=\lim\log_P(P/\ell),\quad T=PX,\quad R=K(\ell/P)^2,\\
K\asymp_*P^k,\qquad R\asymp_*P^{k-2t},\qquad
Y\asymp_*P^{k+1-\beta},\qquad X=PY.
\end{gathered}
```

Use [the mixed construction](../finer-rows/graphs.md). The estimates in (7)–(14) only use the comparisons just checked. We will specify the choice of system in §3.


## 2. Few right vertices

Here is a strengthening of [Finer Rows, Counts §1](../finer-rows/counts.md#1-few-right-vertices). It works also at a limit of these mixed exponents. Suppose $`d\ge1+\sigma-2t`$, so the unrestricted right degree exponent $`\rho=t-\sigma+c+D`$ is at least $`1`$ by $`D\ge d`$ and $`c\ge t+\sigma`$. For the graph $`U`$ alone we have

```math
g=2(l+\rho)-r\ge 5-3\beta-k>\max(0,3+\beta-k)
```

as in that calculation. The bounds there are

```math
W\lesssim P^{4-g},\qquad W^2/T\lesssim P^{(7\beta_0-2)_+}
  \lesssim P^{.11}.
```

The left degree exponent $`l`$ is positive, and the right multiplicity exponent at one label is at most $`t<\rho`$.

First use [Active Lifts, Candidates §§1–4](../active-lifts/candidates.md) on $`U`$ in both roles. The bound on $`W^2/T`$ suffices since $`.11<1`$. We get an assignment of one rational per vertex so that on $`\gtrsim P^{r+l}`$ edges the branch equation is exact in these rationals. Retain those edges and prune low degrees on both sides, keeping the count and degree exponents by their upper bounds.

Repeat the four-step count on this subgraph. The same rank and size comparisons apply, now for the new scale $`W`$. At every retained endpoint pair with two independent path records, the two assigned endpoint rationals solve both record equations exactly, since the four assigned edge equations on each path are exact. By uniqueness on the rank-two plane they are exactly the approximants from [Candidates (12)](../active-lifts/candidates.md#1-the-records). This observation permits the rest of the argument to count just one approximant per endpoint.

Indeed, use $`J(b,U_0)`$ as in [Counts §1](../finer-rows/counts.md#1-few-right-vertices), counting endpoints with assigned rational of reduced denominator $`b`$ and dyadic error scale $`U_0\asymp\max(1,T|u_*-u_*^\circ|)`$. Then $`\sum J(b,U_0)\lesssim P^r`$ and with $`w_0=2-l-\rho`$,

```math
P^{r-2w_0} W
  \lesssim\sum_{b,U_0}\frac W{b U_0} J(b,U_0)^2.
```

The lower count uses only the rank-two endpoint pairs. The upper count sums over common denominators divisible by the assigned denominators with $`m U_0\lesssim W`$ as there. Thus one band has $`J(b,U_0)\gtrsim b U_0 P^{-2w_0}`$. Multiplication by the other system label returns to the original rows exactly as in Counts, since $`W/X`$ still saves a power. This contradicts (9) by

```math
2w_0-(1-\sigma-c')\le -1+3\beta<0.
```

The earlier loss of $`(7\beta_0-2)_+`$ in this last inequality has been removed.


## 3. Selecting a system and taking the limit

In [Graphs §3](../finer-rows/graphs.md#3-one-system-of-two-primes) choose the system among the $`\asymp_*P^{2-e}`$ systems in the stated dyadic band. We may insist that the $`U`$ left count be at most three times its average. Impose also the [weight condition in Projection §2](projection.md#2-selection-across-systems) by the same averaging at the same step. Both hold for at least a third of these systems.

Choose this system and prune $`U`$ as there. We now have the bounds up to (14), including the full mixed counts, together with the new weight bound. Pass to an outer subsequence where all exponents so far converge. Take one sufficiently late instance per member of this outer subsequence so that the uniform errors in exponents are $`o(1)`$ and all these conclusions persist, with $`\beta_0=.30`$. This is possible since we need only the finitely many count, spacing and parameter bounds already obtained, and the exclusion in (3) is uniform. All uses of the original assignment and minimality were before this passage. Subpower factors from here on are along this one sequence.

By §2 we have $`d<1+\sigma-2t`$ in the limit, so [Finer Rows, Counts §2](../finer-rows/counts.md#2-mixed-four-step-paths) applies up to the use of its final pairing lemma. In particular, select the common band of degrees of $`A`$ and write $`P^s,P^r`$ for the middle and endpoint counts, $`P^j,P^l`$ for their degrees and $`P^\theta,P^\rho`$ for the right degrees, all up to subpower factors. With $`J=j+\rho`$, the conditions are those of [the equality argument](improvement.md).
