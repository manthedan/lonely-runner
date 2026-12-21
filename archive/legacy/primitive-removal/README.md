# Repairing almost covers without increasing the height

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

## 1. Exact repair

For a finite set $`V`$ of positive integers define

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
  \left(\|vt\|>1/N\text{ for every }v\in V\right)
```

using uniform time and distance to the nearest integer. A finite number of equality points makes no difference to this probability.

**Theorem 1.** Fix any real $`C\ge1`$. Suppose $`V_N\subseteq[1,CN]\cap\mathbb Z`$ and $`p_N(V_N)\to0`$ as the integers $`N`$ tend to infinity. Then there are $`W_N`$ with

```math
V_N\subseteq W_N\subseteq[1,CN]\cap\mathbb Z,\qquad
|W_N\setminus V_N|=o(N),\qquad
\max_t\min_{w\in W_N}\|wt\|<1/N.
```

The same statement holds on the multiples of any positive integer step, by dividing the speeds by that step and restoring it at the end. Up to $`o(N)`$ speeds outside the grid may be discarded first. Their contribution to hit probability is $`o(1)`$.

Both the original cutoff and strict hits matter here. Even a time missed only by equality must be repaired. No claim is made that a prescribed budget survives the repair. In particular this result does not exclude a strict cover with $`N-1`$ speeds.

For example, the minimum number of speeds for strict coverage within this cutoff differs by $`o(N)`$ from the minimum for $`p_N(V)\le\epsilon_N`$ for *every* choice of nonnegative $`\epsilon_N\to0`$. The minima exist by the pigeonhole principle applied to $`0,t,\ldots,Nt`$ around the circle. The assertion follows by repairing minimizers. Conversely, whenever adding $`o(N)`$ speeds suffices, the original missed probability is $`o(1)`$ by the union bound.

## 2. Counting primitive points

Here is the ingredient for handling masks with no assumptions about any of their correlations. Write $`x=(x_1,x_2)`$ and call an integer vector primitive if $`\gcd(x_1,x_2)=1`$.

**Theorem 2.** Fix a bounded open convex polygon $`D\subset\mathbb R^2`$, finitely many nonzero integral linear forms $`L_i`$ in two variables, at least one, and $`\delta>0`$. For each $`N`$ allow arbitrary sets $`B_{i,N}`$ of integers. Test

```math
x/N\in D,\qquad L_i(x)\in B_{i,N}\quad\text{for all }i.
```

Allow $`x/N`$ in the closure of $`D`$ for the input only, with $`D`$ nonempty. If there are at least $`\delta N`$ primitive solutions with the values of $`L_i`$ distinct across those solutions for each fixed $`i`$, then there are at least $`cN^2`$ primitive solutions for some $`c>0`$ depending only on the fixed data and all sufficiently large $`N`$. More precisely, one can require the counted points to stay at least $`c`$ from the boundary in the scaled coordinates $`x/N`$. **The input points can approach any of the sides arbitrarily closely.** Repeated and proportional forms are allowed.

It follows that $`o(N^2)`$ primitive solutions can be destroyed by deleting $`o(N)`$ integers from each mask. Take a maximal family as in the hypothesis and delete the values it uses. A stronger form with prime restrictions and higher dimensions is in [the counting argument](sieve.md).

## 3. Proof guide

* [Independent variables on faces](faces.md) gives an elementary version of the probability representation used in hypergraph removal. It keeps the real positions and all fixed congruences. The proof uses finite conditional expectations, subsequences and standard probability on countable products.
* [Removal with a sieve and open linear constraints](sieve.md) proves Theorem 2. The prime restriction and the boundary are handled in the same product space. In particular we do not need to compare the error from large primes with a removal constant for a growing modulus.
* [Farey gaps and repair](repair.md) proves Theorem 1. A missed time gives a list of absent labels. Finite linear inequalities on two denominators allow that list to be used in Theorem 2 even when the missed times shrink to single points.

The method is related to [Tao's infinitary hypergraph removal argument](https://arxiv.org/abs/math/0602037), [Towsner's treatment of ordered hypergraphs](https://arxiv.org/abs/2101.09769) and [the linear systems removal theorem of Král', Serra and Vena](https://arxiv.org/abs/0809.1846). We give the particular removal argument in full.

## 4. Checks

Run the following from this directory with Python 3.10 or newer.

```sh
python3 -IB check_repair.py
python3 -IB check_faces.py
```

The checks illustrate the interval elimination, the integer parameterization and the finite probability calculations. The asymptotic statements use the proofs.
