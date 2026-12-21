# Comparing speed scales by real time shifts

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

A small time shift can move lattice points while leaving slow runners almost fixed. It can also move the fast runners while leaving the observed lattices almost fixed. We use both effects on the problem of counting sparse pairs after one progression index has been marked. A failure of the conditional formula would require two comparable speeds at the largest scale, with at least one coming from the sparse list.

## 1. The conditional pair problem

Use the [setting of affine clock cells](../valuation-profiles/README.md#1-the-setting), with the [weighted estimate at $`2.702`$](../ordered-slots/README.md#1-weighted-triples) and its [moment consequences](../four-branches/README.md#2-applications). Thus $`W_N`$ consists of at most $`N`$ distinct positive integers bounded by $`N^C`$ for fixed $`C`$. Assume

```math
\begin{gathered}
\#\{(v,w,x,y)\in W_N^4:v+w=x+y\}=o(N^3),\\
\#\{(v,w)\in W_N^2:\max(v,w)/\gcd(v,w)< N^{\mu-\eta_N}\}
  =o(N^2)
\end{gathered}
```

for some fixed $`\mu>2.702`$ and $`\eta_N\to0`$. At each rational center elect the least speed of $`W_N`$ giving that center. At uniform time $`t`$ modulo $`N!`$, let $`X_I`$ count the winning hits with $`N(vt-n)\in I_v`$, where the intervals $`I_v`$ lie in a fixed compact window. For two such families use $`Y_{I,J}=X_I X_J-X_{I\cap J}`$, counting ordered pairs at different centers.

Take the [ordinary observations](../pair-incidence/README.md#1-presentations-and-observations) $`Z`$ of a finite family of pairwise noncomparable lattice presentations, at all principal levels. Allow their polynomial coefficient data with the stated independence condition. Require the usual polynomial bounds on all observed speeds in fixed windows. In one primary factor fix a layer $`k`$ with $`k\ne0`$ or horizontal dimension at least two. Choose a primitive extended column $`c`$ on this layer measurably from $`Z`$, on the event of choice. Observe the limit $`r`$ of an arbitrary mark in a compact metrizable space depending only on the original horizontal index. Take joint weak limits with convergent single means $`m_I,m_J`$.

The question is when

```math
\mathbb E[Y_{I,J}\mid Z,c,r]=m_I m_J. \tag{1}
```

Without $`r`$ the answer is affirmative by the [ordinary pair formula](../valuation-profiles/README.md#2-a-first-moment-with-a-mark). With $`r`$ the same is known under a [condition on the prime divisors of the primary coefficients](../bounded-tilt/README.md#1-conditional-pairs). This paper imposes no such condition.

## 2. A necessary comparison

Use the [minimal system reduction](../valuation-profiles/profiles.md#1-a-compact-witness). In a factor write the speed as $`a_N x+h_N^T k'`$ for physical horizontal coordinate $`x`$ and layer $`k'`$. Write $`*`$ for the primary factor. Put

```math
\begin{aligned}
  B_N&=\max_{\mathrm{factors}}(1,\|a_N\|,\|h_N\|),\\
  R_N&=\max(1,\|a_{*,N}\|,|h_{*,N}^T k|).
\end{aligned}
```

**Theorem.** Suppose (1) fails. On a subsequence in a minimal system, one can retain a failure with interval tests restricted respectively to two sublists $`U_N,V_N`$ of $`W_N`$, each of size $`\gg N`$, and with scales $`M_N\ge B_N`$ satisfying one of the following alternatives.

* If $`R_N=o(M_N)`$ then all speeds in both sublists satisfy $`v\asymp M_N`$.
* Otherwise $`M_N=B_N\asymp R_N`$, all speeds in the sublists are $`O(M_N)`$ and all those in at least one sublist satisfy $`v\asymp M_N`$.

All comparisons are uniform over the sublists. The original election is retained. The sublists may be further restricted as in the [valuation profile theorem](../valuation-profiles/README.md#3-a-necessary-divisibility-pattern).

The proof also gives two conditional statements without minimality. At any scale $`M_N\ge B_N`$, include the joint action by shifts $`u/(NM_N)`$ for rational $`u`$ on the limiting observations and counts. Given $`Z`$ and all variables fixed by this action, counts at speeds comparable to $`M_N`$ have their original first moments. When $`R_N\asymp M_N`$, a mark at the chosen column has its original conditional law given $`Z`$ even with these extra invariant variables. They include jointly observed counts at speeds $`o(M_N)`$. In particular (1) holds when $`R_N\asymp B_N`$ and both interval families use only speeds $`o(B_N)`$.

## 3. Proof map

1. [A real average](real.md) separates speeds much larger than the observation scale. It also gives a Fourier description of the conditional operator on a single such band.
2. [Real shears](shears.md) identifies the invariant ordinary observations. It uses the [polynomial coefficient group and its periods](../nil-marks/coefficients.md#1-the-coefficient-group-and-its-lattice), including shifts by an irrational row on the offsets.
3. [The largest scale](velocities.md) proves the theorem. It uses the [first moments and conditional covariances](../valuation-profiles/README.md#2-a-first-moment-with-a-mark) and [independence at two columns](../pair-incidence/README.md#2-conditional-independence). At a primary scale comparable to the largest scale, a nonzero bias against two slow counts would recur at infinitely many columns, contradicting conditional Bessel.
4. [Invariant variables](invariant.md) records the additional conditional conclusions.

## 4. Finite checks

Run with Python 3.10 or later, with assertions enabled.

```sh
python3 -IB check_average.py
python3 -IB check_shears.py
```

[The overlap check](check_average.py) compares direct integration and cubic convolution in 5,988 cases and verifies 324 grid bounds. [The shear check](check_shears.py) verifies 15 kernel dimensions from 1,332 polynomial products, 400 matrix identities in the diagonal limit calculation and 1,818 bounds on returns of one column. These are illustrations. The proof is independent of the calculations.
