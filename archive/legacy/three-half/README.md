# Three rational directions with more than half the speeds unrestricted

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Write

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
\big(\|vt\|>1/N\text{ for every }v\in V\big)
```

for uniform time $`t`$ and distance $`\|\cdot\|`$ to the nearest integer. A list of at most $`N`$ distinct positive integer speeds is almost covering if $`p_N(V)\to0`$. For a sublist $`S`$ let $`M(S)`$ be the sum of the lengths of the intervals centered at $`n/v`$ modulo one with radii $`1/(Nv)`$, keeping only the widest interval at each actual center within $`S`$. Thus $`M(S)\le2|S|/N`$ and $`M`$ is monotone under inclusion.

## 1. Three directions

**Theorem.** There is an absolute $`\delta>0`$ with the following property. Take an almost cover $`V`$, any $`X\to\infty`$, a real $`\theta`$ and at most three distinct rationals $`r_i`$. Suppose all speeds outside a set $`E\subseteq V`$ with $`M(E)\le1+\delta`$ satisfy

```math
vr_i\in\mathbb Z,\qquad |v(\theta-r_i)|\le1/(NX)
  \quad\text{for some }i. \tag{A}
```

There exist an almost-covering sublist $`W\subseteq V`$ and one of the given rationals $`r_i`$, possibly varying with $`N`$, such that

```math
vr_i=\operatorname{round}(v\theta)
  \qquad(v\in W,\ \|v\theta\|\le1/(NX)). \tag{B}
```

In particular there may be $`(1/2+\delta/2)N`$ unrestricted speeds. This improves the [three-direction result](../three-directions/README.md) with $`(1/4+o(1))N`$ exceptions. No speed bound or lower rate of growth for $`X`$ is required. For two directions the [earlier theorem](../period-many/pair.md) already handles slightly over half by cardinality.

In (A) one may replace integrality by $`D_N vr_i\in\mathbb Z`$ for a single positive integer $`D_N=o(X)`$ shared across the list. Apply the theorem to $`D_N\theta,D_Nr_i`$ and $`X/D_N`$. Every original near speed remains near, with nearest integer multiplied by $`D_N`$, so (B) follows by division.

[The grid consequence](grid.md) gives fixed constants at all sufficiently small return radii, under the integral hypothesis.

## 2. Reductions

We prove the theorem by induction on the maximum number $`k`$ of directions, allowing the absolute constant to decrease at each step. The [consecutive-count theorem](../uniform-turnover/README.md#3-the-number-of-occupied-intervals) gives an absolute $`\tau>0`$ with $`M(V)\ge1+\tau`$ eventually for almost covers, since retained counts zero have negligible probability and counts two have probability bounded below. Thus at zero directions the hypotheses are impossible for small $`\delta`$.

At one direction take the nonempty core $`U=V\setminus E`$, its maximal speed $`B`$ and $`s=\operatorname{den}(r_1)`$. Use [simultaneous restrictions by winning mass](../projection-cuts/README.md#2-simultaneous-restrictions-by-winning-mass) for the divisor $`s`$ and the cutoff $`B`$. Indeed the mass of winning centers of either exceptional list, with winners taken in $`V`$, is at most $`M(E)`$. We obtain an almost-covering sublist of speeds at most $`LB`$ and divisible by $`s/\gcd(s,L)`$ for a factorial $`L`$ tending to infinity slowly with $`L^2\le X`$. On a near speed there the denominator of $`vr_1`$ divides $`L`$ and its distance to $`\operatorname{round}(v\theta)`$ is at most $`(L+1)/(NX)<1/L`$. This proves (B).

Now take $`k=2`$ or $`3`$. If no positive allowance $`\delta`$ works, take failed sequences with $`\delta\downarrow0`$. In each such sequence we can pass to a subsequence on which every admissible sublist and choice in (B) has missed probability bounded below by a positive constant, which can depend on the sequence. By [fixed height, Theorem 1](../fixed-height/README.md) pass to an almost-covering sublist with speeds at most $`N^C`$ after division by its gcd $`g`$, with $`C`$ fixed. Keep $`N`$ unchanged and multiply $`\theta,r_i`$ by $`g`$. This preserves (A) and (B) on the surviving speeds. For every surviving sublist its retained count before division pulls back from that after division by $`t\mapsto gt`$, so $`M(E)`$ cannot increase under the reduction.

Assign the surviving speeds outside $`E`$ to cores $`U_i`$ according to (A). For each sufficiently small $`\delta`$, every one of the $`k`$ cores must have at least $`cN`$ speeds eventually, where $`c>0`$ is independent of the failed sequence. Indeed moving a smaller core into $`E`$ adds at most $`2c`$ to $`M(E)`$, so the induction hypothesis would apply on the corresponding subsequence. Choose $`c`$ small enough in terms of the previous allowance. If the total core size exceeds $`\lfloor N/2\rfloor`$, move speeds into $`E`$ until equality holds, keeping at least $`cN/2`$ per core by decreasing $`c`$ if necessary. The new $`M(E)`$ is at most $`1+1/N`$ by cardinality. We now have

```math
|U_i|\gg N,\qquad \sum_i |U_i|\le N/2,\qquad
M\Big(V\setminus\bigcup_i U_i\Big)\le 1+\delta+o(1).
```

## 3. Limits

Use [the preparation and core estimates](comparison.md) in each failed sequence. For each group its expansion $`W_i`$ satisfies (B). Furthermore, with $`\kappa>0`$ the absolute constant of [the separated group result](../period-many/individual.md#2-a-separated-group), we must eventually have

```math
2|W_i|/N\le1-\kappa.
```

Otherwise there are at most $`(1/2+\kappa/2)N`$ speeds outside $`W_i`$ on a subsequence, and the gap in $`D_i`$ allows the separated group result with $`\epsilon=\kappa/2`$. This would give $`p_N(W_i)\to0`$ on that subsequence. In particular the [common-start measure bound](../torus-lines/README.md#the-direction-that-almost-covers) gives a uniform positive lower bound on all $`p_N(W_i)`$.

Take a diagonal with $`\delta\to0`$ on which the list and count estimates hold in the limit. More precisely, in each sequence take $`N`$ sufficiently large to make the miss probability, deletion fraction and the errors in (14), (15) of [the comparison](comparison.md) and the mixed moments tend to zero along the diagonal. For (15) use the uniform estimate in the displacement. The required bounded tests for the mixed moments form a countable list, so use increasing finite prefixes. All estimates are applied within the original sequences before this selection. Pass to subsequences as necessary to obtain limits for bounded expectations and the expectations involving at most two unbounded counts.

Write $`\mathbb E`$ for limiting expectation, and $`C_i,R_i,Z`$ for the counts of [the comparison](comparison.md#2-the-counts). Put

```math
u_i^0=\lim 2|U_i|/N,\qquad \gamma_i^0=\lim 2|W_i|/N,
  \qquad \mu_i=\mathbb E C_i,\quad
\ell_i=\mathbb E(R_i-C_i),\quad\beta=\mathbb E Z.
```

By (14), the raw sizes and the count bounds,

```math
\begin{aligned}
  &0<u_i^0\le\gamma_i^0\le1-\kappa,\quad
    \mu_i\le u_i^0,\quad 0\le\ell_i\le\gamma_i^0-u_i^0,\\
  &\sum_i u_i^0\le1,\qquad
    \sum_i\gamma_i^0+\beta\le2,\qquad \sum_i\ell_i+\beta\le1.
\end{aligned} \tag{C}
```

If $`\beta=1`$, then $`\sum_i\ell_i=0`$. This is impossible by [the endpoint comparison](comparison.md#4-the-upper-endpoint).

## 4. Three groups

For $`k=3`$ and $`\beta<1/2`$ the [three-group surplus lemma](../three-directions/scalar.md#1-hypotheses-and-notation) applies directly to $`R_i,Z`$ with bounds $`\gamma_i^0`$. Its exceptional case requires $`\beta=1/2`$, contradicting positivity of all three expanded miss probabilities in the present range.

For $`1/2\le\beta<1`$, enlarge $`\gamma_i^0`$ to numbers $`\gamma_i<1`$ with sum $`2-\beta`$. This is possible by (C) since the target sum is less than three. Choose

```math
u_i^0\le u_i\le \gamma_i-\ell_i,
  \qquad \sum_i u_i=1,\qquad h_i=\gamma_i-u_i.
```

Indeed the lower endpoints sum to at most one and the upper endpoints to at least one by (C). This gives exactly the bounds (8) in [the probabilistic lemma](groups.md#1-a-probabilistic-lemma), including the factorial moments by the separate count bounds. Its mixed estimates (6) and (7) follow from [the comparison](comparison.md). The contradiction proves the induction step for three groups.

## 5. Two groups

For completeness we justify the weighted induction step at $`k=2`$. Use $`A_i=\mathbf1_{\{R_i=0\}}`$, $`B_i=\mathbf1_{\{C_i=0\}}`$, $`E_i=(C_i-1)_+`$, with respective limiting means $`p_i,b_i,e_i`$. Thus $`b_i=1-\mu_i+e_i`$. Put $`M_{ij}=\mathbb E[A_i E_j]`$ for $`i\ne j`$ and $`D_j=(1-\beta)(1-\mu_j)-\ell_j`$.

The [two-group deduction](../period-two/two.md#3-the-deduction) gives

```math
\begin{aligned}
  (b_i-\ell_i)e_j &\le M_{ij}\le p_i(1-\mu_i-\ell_i),\\
  p_i D_j &\le \beta b_i e_j-M_{ij}.
\end{aligned} \tag{D}
```

To see this directly, use $`A_i\ge B_i-(R_i-C_i)`$ with (6) and (7) of [the probabilistic argument](groups.md#1-a-probabilistic-lemma) on two indices for the lower bound. On $`A_i B_j=1`$ some interval is counted by $`R_j-C_j`$ or $`Z`$ except on a set of vanishing measure. Therefore

```math
\mathbb E[A_i B_j]\le p_i(\ell_j+\beta),\qquad
\mathbb E[A_i B_j(1-Z)]\le p_i\ell_j.
```

Substitute $`B_j=1-C_j+E_j`$ and use (C) for the first inequality. For the second use $`\mathbb E[A_i E_j Z]\le\mathbb E[B_i E_j Z]=b_i e_j\beta`$, by expanding $`E_j`$ and using (6) and the two-core versions of (7). This proves (D).

We have $`b_i-\ell_i\ge\kappa`$ and

```math
D_1+D_2=\beta(1-\beta-\ell_1-\ell_2)
  +(1-\beta)\Big(2-\beta-\sum_i(\mu_i+\ell_i)\Big)\ge0.
```

If the second parenthesis vanishes, then $`e_1,e_2>0`$. Indeed equality in the total bound forces zero limiting retention loss on each core by (C). The [packing gap](../torus-lines/packing.md#1-statement) at a fixed smaller total length on each positive-density core then forces retained excess bounded away from zero.

If some $`D_j>0`$, then (D) forces $`e_j>0`$ and $`\beta b_i>b_i-\ell_i`$. Hence

```math
D_j\le (1-\mu_i-\ell_i)\left(\frac{\beta b_i}{b_i-\ell_i}-1\right)
  \le \ell_i-(1-\beta)b_i=-D_i-(1-\beta)e_i.
```

This forces both the second parenthesis above and $`e_i`$ to vanish, which is impossible. Thus both $`D_j=0`$, again forcing that parenthesis to vanish. Now $`e_1,e_2>0`$ and $`b_i-\ell_i=\beta b_i+(1-\beta)e_i>\beta b_i`$, contradicting (D). This completes the proof.

## 6. Exact calculation

The only new finite calculation is the [polynomial lemma](pressure.md). The proof enumerates a cone decomposition, then checks homogeneous coefficients by integer differences. Run the [verifier](check_pressure.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_pressure.py
```
