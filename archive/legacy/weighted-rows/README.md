# A third moment bound below the endpoint for arbitrary reduced rows

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Give each positive integer denominator a radius, used on all its reduced numerators. The radii may depend arbitrarily on the denominator, with no cap even on a single radius. We count all real translates. The tail at a large count has exponent three up to an arbitrarily small loss. This extends [Distinct Tails](../distinct-tails/README.md#1-the-bound) to a class of counts which need not arise from any small list of speeds.

## 1. Statement

Let $`\psi`$ be any nonnegative function on the positive integers of finite nonempty support. For uniform $`t\in[0,1)`$ count

```math
X(t)=\sum_{q:\psi(q)>0}
\sum_{\substack{n\in\mathbb Z\\(n,q)=1}}
1_{\{|qt-n|\le\psi(q)\}},
  \qquad M=\mathbb E X=2\sum_q\frac{\varphi(q)}q\psi(q).
```

We call the terms with a given denominator a row, and $`n/q`$ the center of this term. Distinct terms have distinct centers on the real line, allowing distinct integer translates above the same circle point. Write $`B_M=1+\log^+(1/M)`$.

**Theorem 1.** For every $`\epsilon>0`$ and $`K\ge\max(2,2M)`$,

```math
\mathbb E[X^2 1_{\{X\ge K\}}]
  \ll_\epsilon B_M M^2 K^{-1+\epsilon}. \tag{1}
```

Tests deleting arbitrary terms of this count satisfy the same bound using the original $`M`$.

The proof first bounds the displacement on a pair of different terms. In particular we will have the following estimate at any $`P\ge2`$, writing $`\omega_P`$ for the number of distinct prime factors in $`[P,2P]`$.

**Theorem 2.** For two counted centers $`n/q,m/r`$ put

```math
D=\frac{qm-rn}{(q,r)}.
```

For each fixed integer $`j\ge0`$,

```math
\mathbb E\sum_{\mathrm{ordered\ distinct\ terms}}
(1+\omega_P(D))^j
  \ll_j M^2\log(2+B_M). \tag{2}
```

More precisely for any $`V\ge2`$, outside pairs of denominators contributing at most $`O_j(e^{-V} M^{3/2})`$ to this sum, the contribution for each $`q,r`$ is at most

```math
O_j(\log(2V))\, m_q m_r,\qquad
m_q=2\psi(q)\varphi(q)/q. \tag{3}
```

Ordered distinct terms may use the same denominator.

## 2. Plan

* [The pair estimate](pairs.md) uses [Koukoulopoulos, Maynard and Yang, Proposition 7.2](https://arxiv.org/pdf/2404.14628#page=10) to control denominators with a large sum of reciprocals of exceptional primes.
* [Projecting the count](projection.md) allows nonprimitive numerators at one prime. This larger count is adapted to a sequence of observations and gives a small-bound contribution when no valuation class is heavily occupied.
* [Dilation](dilation.md) takes the large classes back to reduced rows with the **same** denominators. Estimate (2) removes the weight from the prime dividing the displacement there.

For bounded $`M`$, (1) gives uniform bounds for all moments below three. No uniform bound for the third moment over this class holds. Indeed use [Distinct Tails, Theorem 2](../distinct-tails/README.md#1-the-bound), with $`N`$ speeds and radius $`1/N`$ in the speed coordinate. For each denominator dividing a speed, use radius $`1/(Nv)`$ in the time coordinate for the smallest multiple $`v`$ of that denominator in the list. Then $`M\le2`$ and the count is exactly the distinct-center count of the example, since each such center contributes at most one lift.

## 3. Exact checks

With Python 3.10 or later and assertions enabled run

~~~sh
python3 -IB check.py
~~~

The [script](check.py) verifies the local displacement bound in 64,664 residue classes, of which 11,519 use denominators with a common factor and 300 have equal denominators. It counts 32,400 primitive pairs in 90,000 solutions. The projection tests check 174 unions, 2,732 raw hits, 336 duplicates, 8,752 numerator shifts with 2,732 reductions, and 2,732 translations. Dilation tests 1,438 images including 292 with unreduced source and 198 where the image differs from time by at least one. They check 3,240 pair displacements and 15,916 inverse choices, with 6,668 passing the residue condition. These diagnostics do not verify the estimates.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
