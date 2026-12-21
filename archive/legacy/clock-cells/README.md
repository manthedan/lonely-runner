# Sparse pairs with shared returns at several rational dilations

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

We extend [the conditional Gram formula](../affine-gram/README.md) by letting each member of a pair record the whole pattern of winners at its center in any fixed number of rationally dilated copies. A winning speed need not be the same in different copies. The product formula for distinct centers remains valid. We also prove the first moment given one arbitrarily marked progression column under a condition on its speed coefficients. Together these results give a bounded covariance kernel on the space of center patterns.

## 1. Counts

Use a list $`W`$ of at most $`N`$ distinct positive integers bounded by a fixed power of $`N`$, with $`E_+(W)=o(N^3)`$. Assume that outside $`o(N^2)`$ pairs,

```math
H(v,w)=\max(v,w)/\gcd(v,w)\ \ge N^{\mu-o(1)},\qquad
\mu>b=2.702762943\ldots.
```

Use the joint ordinary observations $`Z`$ of [conditional pair moments with coefficient data](../marked-pairs/README.md#1-the-result), with polynomial bounds on all fixed windows and all principal levels. We use [the four-omission bound](../four-omissions/README.md#1-weighted-triples) with [its moment applications](../four-branches/README.md#2-applications). Time $`t`$ is uniform modulo $`N!`$, lifted to the real line.

For each positive rational $`q`$ used, call the copy at time $`qt`$ a clock. Its eligible speeds at a real center $`c`$ are those $`v\in W`$ with $`n=qvc\in\mathbb Z`$. The least eligible speed wins. A test at this clock requires a winner and asks for

```math
n\bmod M\in R_v,\qquad N(qvt-n)\in I_v\subset[-K,K],
```

using its winning label. Here $`R_v`$ is an arbitrary set of residues, and $`I_v`$ is an interval, possibly empty. All choices can vary with $`v,N`$, with the number of tests, clocks, modulus $`M`$ and bound $`K`$ fixed.

A **cell** $`A`$ is any Boolean combination of these tests at the same $`c`$ which is false if every test is false. In particular one can insist on no hit of another clock at this center. Count each center satisfying $`A`$ just once. Write $`X_A`$ for this count and $`Y_{A,B}=X_A X_B-X_{A\cap B}`$ for the count at distinct centers. Take joint limits with convergent means $`m_A=\lim_N\mathbb E X_A`$ for the indicated cells and their intersections.

**Theorem 1.** In every such joint limit,

```math
\mathbb E[X_A\mid Z]=m_A,\qquad
\mathbb E[Y_{A,B}\mid Z]=m_A m_B. \tag{1}
```

In particular the conditional covariance of $`X_A,X_B`$ is $`m_{A\cap B}`$.

Use also the [primitive column incidence](../marked-fiber/incidence.md) from one primary factor, with [its affine and polynomial extension](../marked-fiber/extended.md). At layer $`k`$ the speed row on the original horizontal indices $`j`$ is $`s_N j+h_N^Tk`$. Take limits $`s,h`$ of these coefficients in the profinite integers and require

```math
\sum_{p:\ s\equiv0,\ h^Tk\equiv0\bmod p}1/p < \infty. \tag{2}
```

As there, the horizontal dimension can be one.

**Theorem 2.** Choose a primitive extended column at that layer measurably from $`Z`$. Observe the limit of any compact-valued mark on its original horizontal index. The conditional expectation of $`X_A`$ given $`Z`$, the column and this mark is still $`m_A`$.

In particular let $`\omega`$ denote the ordinary incidence, $`r`$ a test of the mark with values in $`[0,1]`$, and $`\gamma_\omega=\mathbb E[r\mid\omega]`$. For the centered counts $`B_A=X_A-m_A`$ we obtain

```math
\left|\mathbb E[(r-\gamma_\omega)B_A B_B\mid\omega]\right|
  \le m_A m_B. \tag{3}
```

[The marked moment proof](mark.md) gives the resulting kernel statement for any countable family. These results need no almost covering hypothesis and no restrictions on how the speeds share centers.

## 2. Proof map

* [Counting and shifts](cells.md) reduces to positive intersections and computes their unweighted pair moments. It treats pairs of greater common divisibility.
* [Lifting the pair](lifts.md) discards winners at the source that lose after multiplication by a prime. This permits an upper bound by averaging translations at the target, even when the other clocks there use different speeds.
* [One arbitrary mark](mark.md) uses the resulting covariances to estimate the deviations of sums at prime dilates on a single column incidence.

## 3. Finite checks

Run the [arithmetic checks](check_cells.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_cells.py
```

These verify 315,392 anchor reductions and 1,792 divisor losses on subsets of the first seven speeds. They also check 990 valuation orbits and 4,953 simultaneous shift counts. An example illustrates the direction of the lifting argument. For speeds $`1,10`$ at center $`1/2`$, clocks $`1,2`$ elect $`10,1`$ respectively. Under multiplication by five the anchor has five preimages, but four lose the companion winner. The limiting results are independent of the tests.
