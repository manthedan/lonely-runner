# Triple scores outside a common progression

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We bound the contribution of three distinct interval hits at large pair heights. The structural test needs no common centered progression of rank two carrying large subsets of all three lists. It also asks for two lists avoiding short grids starting at zero. The remaining list may be arbitrary. We permit all three speeds to have a large common divisor, possibly varying with the triple.

## 1. The estimate

Use the interval notation of [Two Grids](../two-grids/README.md#1-the-estimate). Fix $`0<\alpha_0<\alpha`$ with $`\alpha>4/11`$ as in [Active Lifts](../active-lifts/README.md#1-results), $`\alpha<.37`$. Let $`N\to\infty`$ and take three lists $`V_i`$ of $`O(N)`$ distinct positive integers each of size at most $`N^{1+\alpha_0}`$. A hit on a common lift of uniform time $`t\bmod1`$ uses

```math
N(vt-n)\in I_{i,v}\subset[-R,R],
```

where $`n\in\mathbb Z`$, $`R`$ is fixed and $`I_{i,v}`$ is an interval. Give the hit a mark $`p_{i,v}((v,n))\in[0,1]`$ nonincreasing in the divisibility order, and write

```math
m_{i,v}=\frac{|I_{i,v}|}N
\mathbb E_{n\bmod v}p_{i,v}((v,n)).
```

Parentheses on integers in this notation denote gcd.

Use nonnegative measurable periodic scores on ordered triples of hits, bounded by the product of marks. Require the centers $`n_i/v_i`$ distinct modulo one and

```math
H(v_i,v_j)=\frac{\max(v_i,v_j)}{(v_i,v_j)}
  >N^{1+\epsilon}\qquad(i\ne j) \tag{1}
```

on positive scores, for fixed $`\epsilon>0`$.
For every pair of positions and fixed labels in them, require a fixed bound on the total score over the other position at each time. Assume uniform integrability of the total score. This last assumption holds, for example, if two positions require winners in a common election, by the pair cap and [uniform integrability of the square](../cluster-pairs/README.md#1-the-theorems) on the enclosing intervals.

At least one full list must satisfy

```math
E_+(V_i)=\#\{a,b,c,d\in V_i:a+b=c+d\}=o(N^3).
```

Take pairwise disjoint products $`X_1\times X_2\times X_3`$, $`X_i\subset V_i`$, in number $`N^{o(1)}`$. For fixed $`\kappa>0`$ impose on each product, after any permutation of the positions specific to that product, the following exclusions.

* Neither of $`X_1,X_2`$ has $`N^{1-\kappa}`$ labels on a grid $`b[1,N^{1+\kappa}]`$ with $`b`$ a positive integer.
* No progression

```math
\{a x+b y: |x|\le I,\ |y|\le J\},\qquad
(2I+1)(2J+1)\le N^{1+\kappa}
```

has at least $`N^{1-\kappa}`$ labels of every $`X_i`$. Steps, side lengths and indices here and in the grids are integral, with $`I,J\ge0`$.

**Theorem 1.** The expected total score on the products is at most

```math
\sum_{X_1\times X_2\times X_3}\prod_{i=1}^3
  \left(\sum_{v\in X_i}m_{i,v}\right)+o(1).
\tag{2}
```

One may include further disjoint products in the same count of $`N^{o(1)}`$, each having two positions in grids of lengths $`N^{1+o(1)}`$, without any exclusions on those products. This follows by applying [Two Grids](../two-grids/README.md#1-the-estimate) separately to that whole family. All estimates allow uniform subpower factors, denoted by $`\lesssim`$ or $`\asymp_*`$ for one-sided or two-sided comparisons, in the intermediate calculations. The fixed bounds in the statement remain fixed.

## 2. Proof

* [Pair gcds](divisors.md) sorts the triples by three gcds, keeping the products of means disjoint. A large pair gcd compared with the triple gcd permits projection. The other triples can be divided by most of their common factor.
* [Displacements](normals.md) gives a common factor cutoff on the integer normals by the short relation theorems. It retains a separate scale for each displacement, needed even when the two largest speeds differ by only a subpower factor.
* [The comparison](integrals.md) uses [Wide Harmonics](../wide-harmonics/README.md#1-the-result) on the remaining terms. The tensor majorant applies also to intervals away from zero as the smallest speed becomes negligible. All divisor expansions are recombined before paying the errors in the majorant.

## 3. Checks

Run with Python 3.10 or later, assertions enabled.

~~~sh
python3 -IB check.py
~~~

The [finite checker](check.py) averages 9,730 sign choices, checks 65,520 changes of period and 20,480 normal vector transformations, and computes 1,000 plane Jacobians with rational arithmetic. These tests concern the finite identities. The power savings and passages to limiting bounds use the proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
