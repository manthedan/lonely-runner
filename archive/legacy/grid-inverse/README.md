# Common grids, simultaneous returns and short integer relations

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

When many runners return close to the origin at once, how often can this happen? At radius $`1/N`$ the times when $`N^{1-o(1)}`$ of at most $`N`$ runners return have measure at most $`N^{-2+o(1)}`$. Attaining this exponent forces $`N^{1-o(1)}`$ speeds to be multiples of a single integer with quotients at most $`N^{1+o(1)}`$. The same structure characterizes a raw third moment of order $`N^{1+o(1)}`$ and a large number of triples with integer relations of size at most $`N^{1/2+o(1)}`$. No upper bound on the speeds is required.

## The equivalence

Let $`V=V_N`$ be a set of at most $`N`$ distinct positive integers. Take any fixed $`\lambda>0`$ and positive integers $`T=N^{\lambda+o(1)}`$. Write

```math
X_T(t)=\#\{v\in V:\ \|vt\|\le1/T\}
```

for the number of returns at a uniform time $`t\in\mathbb R/\mathbb Z`$, using distance to the nearest integer. Also write

```math
r_+(x)=\#\{(a,v):1\le a\le T,\ v\in V,\ av=x\},\qquad
r(x)=r_+(x)+r_+(-x).
```

For a finitely supported function $`f`$ on the integers let its additive energy be

```math
E(f)=\sum_{x_1+x_2=x_3+x_4}\prod_{i=1}^4 f(x_i).
```

**Theorem.** Fix a real $`p>\max(2,1+1/\lambda)`$ and an integer $`k\ge3`$. The following statements are equivalent along any sequence $`N\to\infty`$.

1. **Common grid.** For positive integers $`g,L`$ depending on $`N`$ with $`L\le N^{1+o(1)}`$, at least $`N^{1-o(1)}`$ speeds belong to $`g\{1,\ldots,L\}`$.
2. **Product energy.** $`E(r_+)\ge (NT)^3N^{-o(1)}`$. One may replace $`r_+`$ by $`r`$.
3. **Simultaneous returns.** There is a sequence $`\eta_N\ge0`$ tending to zero such that $`\Pr(X_T\ge N^{1-\eta_N})\ge (NT)^{-1}N^{-o(1)}`$.
4. **Raw moment.** $`\mathbb E X_T^p\ge N^{p-1-o(1)}/T`$.
5. **Short relations.** At least $`N^{k-o(1)}`$ ordered $`k`$-tuples of distinct speeds admit a nonzero integer relation $`\sum_i a_i v_i=0`$ with $`\max_i |a_i|\le N^{1/(k-1)+o(1)}`$. Zero coefficients are allowed.

If one condition holds for one admissible choice of the parameters, all conditions hold for every admissible choice. The exponents in the analytic lower bounds are maximal. Universally,

```math
E(r)\le (NT)^3N^{o(1)},\quad
\Pr(X_T\ge N^{1-o(1)})\le (NT)^{-1}N^{o(1)},\quad
\mathbb E X_T^p\le N^{p-1+o(1)}/T.
```

## Proof and quantitative bounds

A grid as in condition 1 supplies at least $`TN^{1-o(1)}`$ positive products counted with multiplicity. Their pair sums lie in $`g\{1,\ldots,2TL\}`$, giving condition 2 by Cauchy. Whenever $`\|gt\|\le1/(TL)`$ all these grid speeds return, proving condition 3, which implies condition 4 by restriction to this event.

For any $`k`$ grid speeds, divide each by $`g`$ and put $`A=\lceil(2kL)^{1/(k-1)}\rceil`$. The $`(A+1)^k>kAL+1`$ coefficient vectors in $`\{0,\ldots,A\}^k`$ give two with the same sum against these quotients. Subtraction proves condition 5 since there are at least $`N^{k-o(1)}`$ distinct ordered choices.

For the reverse implications take $`0<\theta\le\min(1/2,\lambda,1/(k-1))`$ and $`\epsilon=\theta^3/256`$. Suppose no grid $`g\{1,\ldots,\lfloor N^{1+0.8\theta}\rfloor\}`$ contains $`N^{1-0.3\theta^2}`$ speeds along a subsequence. The following estimates hold on that subsequence.

- The [energy theorem](energy.md) gives $`E(r)\le(2NT)^3N^{-\epsilon}`$ eventually. Its proof extracts a set of products with small difference set, finds directions in which many multiples belong to it, and counts projected integer lattices to force a common grid. The theorem allows weights and gives a stronger common-divisor conclusion when all magnitudes are $`N^{2+o(1)}`$.
- The [return bounds](returns.md) give $`\Pr(X_T\ge N^{1-\epsilon/8})\le (NT)^{-1}N^{-\epsilon/2+o(1)}`$ and

```math
\mathbb E X_T^p\ll_p (N/T)^p+\frac{N^{p-1}}T N^{-\epsilon\min(1,(p-2)/2)+o(1)}.
```

- The [tuple bounds](returns.md#2-a-quantitative-bound-for-tuples-with-a-short-relation) give at most $`N^{k-\epsilon/4+o(1)}`$ tuples with a relation of size at most $`N^{(1+\epsilon/4)/(k-1)}`$, even allowing repeated speeds.

These contradict each of conditions 2–5, respectively, since $`(N/T)^p`$ is smaller by a fixed power than $`N^{p-1}/T`$ when $`\lambda(p-1)>1`$. The same chapters prove the universal upper bounds. Thus if any condition 2–5 holds, a grid with the stated bounds exists for every fixed admissible $`\theta`$ for all large $`N`$. Taking $`\theta`$ to zero sufficiently slowly gives condition 1.

## Scope and examples

The theorem allows losses tending to zero arbitrarily slowly. For example, the interval $`\lceil N\log N\rceil+\{1,\ldots,N\}`$ satisfies condition 1 with $`g=1`$. Every grid of length $`O(N)`$ meeting this interval has step $`\gg\log N`$, hence contains at most $`O(N/\log N)`$ speeds. The return counts include all speeds at coincident centers. The theorem leaves open whether an almost cover in a runner problem forces any of these conditions.

- A translated interval $`V=N^2+\{1,\ldots,N\}`$ has ordinary additive energy $`\asymp N^3`$. A grid of length $`N^{1+o(1)}`$ meeting it has step at least $`N^{1-o(1)}`$, hence contains at most $`N^{o(1)}`$ of its speeds.
- Condition 5 would fail as a criterion at $`k=2`$. Let $`P=\operatorname{lcm}(1,\ldots,N)`$ and $`V=\{P/i:1\le i\le N\}`$. Every pair has a relation of size at most $`N`$. If $`P/i=gm`$ with $`1\le m\le N^{1+o(1)}`$, then $`P/g=im`$ is an integer of size at most $`N^{2+o(1)}`$. It has only $`N^{o(1)}`$ possible divisors $`i`$.
- The moment range matters. When $`|V|=N`$, Jensen gives $`\mathbb E X_T^p\ge (2N/T)^p`$ eventually for $`p\ge1`$. This reaches the exponent of condition 4 for $`p\le1+1/\lambda`$, independently of the speeds. Also $`\mathbb E X_T^2\ge\mathbb E X_T=2N/T`$, so the second moment always reaches its stated scale.

## Exact finite checks

Run [the standalone Python script](check.py) in this directory with the standard library.

```sh
python3 -IB check.py
```

The script uses integer and rational arithmetic. It checks the uniform numerical margins for both choices of $`d`$ and the relation exponents for $`3\le k\le1002`$. Finite examples include 140 return distributions, 420 product measures, 560 Fourier comparisons, 150 weighted graphs, 800 planar sumset tests and 6,096 grid calculations. It also tests both quotient lattices in 72 cases where the rank drops, checks counts by exact support for weighted tuples, finds relations for 582 grid tuples and examines 7,289 grids in the reciprocal example. These checks illustrate the proof and the examples. The asymptotic arguments are in the two chapters above.
