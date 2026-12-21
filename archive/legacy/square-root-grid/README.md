# One grid below the square root

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

We extend the one-grid comparison for triple hit scores to every fixed positive step exponent below $`1/2`$. The argument uses a prime divisor on one multiplier. After this averaging, a large contribution requires many paths of rational approximations through several scales. Their endpoints give more common denominators than a character estimate permits.

## 1. Theorem

**Theorem.** All conclusions of [Witness grids §1](../witness-grids/README.md#1-result) hold with its step range replaced by

```math
N^\epsilon\le b\le N^{1/2-\epsilon} \tag{1}
```

for fixed $`\epsilon>0`$.

We recall the hypotheses for clarity. Use the [marked score setting](../one-grid/README.md#1-the-estimate). Each of three positions has at most $`N`$ distinct positive integer labels $`v\le N^C`$ with $`C`$ fixed. At uniform time $`t`$ a hit uses $`N(vt-n)\in I_v`$ with a fixed interval per label in $`[-R,R]`$, $`R`$ bounded. Its mark $`p_v((n,v))\in[0,1]`$ is nonincreasing in divisibility. Scores are nonnegative, measurable and periodic, bounded by products of marks, zero unless all three centers $`n/v`$ are distinct, and of bounded sum over the third label at any fixed pair and time, in all three orders. Require uniform integrability of the total score.

Let $`\mu`$ be the expected measure of the scores on triples and $`\pi`$ the product measure of the single means $`|I_v|\mathbb E_{n\bmod v}p_v((n,v))/N`$. Use the set $`\mathcal L`$ of triples with

```math
\max(v_i,v_j)/(v_i,v_j)>N^{1+\delta}
```

on every pair for fixed $`\delta>0`$.

Suppose $`\mathcal P`$ is the union of $`N^{o(1)}`$ disjoint products of sublists. In each product, after choosing its ordering of the positions, use positive integers $`G,b`$ satisfying (1) on $`b`$, with

```math
G X\times G Y\times G b Z,\qquad
x=bN^{1+o(1)},\quad y\le b N^{1+o(1)},\quad
z\le N^{1+o(1)},\quad (x,b),(y,b)\le N^{o(1)}.
```

The bounds are uniform. If no residue modulo $`b`$ contains more than $`N^{1-\epsilon}`$ labels of $`X`$ in its product, then

```math
\mu(\mathcal P\cap\mathcal L)
  \le\pi(\mathcal P)+o(1).
```

Without the residue bound, this estimate holds if the left side is further restricted to triples where either $`y\le bN^{1-\lambda}`$ or

```math
i x+j y\equiv0\bmod b,\qquad |i|,|j|\le N^\lambda
  \quad\Longrightarrow\quad i=j=0
```

for fixed $`\lambda>0`$. The [disjoint accounting of exceptions](../grid-offsets/README.md#1-setup-and-marked-estimates) and [centered and mixed estimates](../grid-offsets/README.md#2-two-consequences) also hold with (1), under their stated additional assumptions.

## 2. Proof guide

Take $`H=b`$ and subsequences with $`N=H^{\nu+o(1)}`$. The exponents $`\nu`$ belong to a fixed compact subinterval of $`(2,\infty)`$.

1. [The additive dual](gram.md) gives a restricted multiplier estimate. Transposing on the unit group allows us to use all residue classes in the Poisson sum. The new estimate proves [the rational assignment obstruction](assignment.md) through the whole range $`\nu>2`$.
2. [Occupancy](occupancy.md) bounds the number of pairs of sampled points with a common approximating denominator. Here the allowable count depends both on the rational approximation scale and on the number of samples.
3. [Paths](paths.md) rules out many active multipliers at several scales by counting integer relations at their endpoints. It also handles repetition of one short range by separating frequent divisors at the vertices.
4. [The factorization argument](factors.md) produces these graphs from large exponential sums. [Sampling](sampling.md) uses a prime to add one more step. A random coloring ensures disjoint prime factors and a fourth moment keeps many points large at the same coloring.
5. [The tensor calculation](tensor.md) obtains the original continuous main term under prime weighting. [The transfer](transfer.md) inserts the weight by the pair cap, proves both product estimates and obtains the rest of the theorem by the previous packing argument.

## 3. Checks

Run the finite checks with assertions enabled in Python 3.10 or later.

~~~sh
python3 -IB check.py
~~~

The script checks finite identities used in the transpose argument, the character averages, path construction, coloring and prime transfer. The asymptotic assertions use the proofs above.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
