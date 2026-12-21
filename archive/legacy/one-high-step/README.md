# A product estimate from one large divisor

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Consider three lists of integer speeds with one list on grids of arbitrary length. Suppose the part of the grid step left after removing its common gcd with the other two speeds is larger than $`N`$ by a fixed power. We prove an upper bound with the independent product constant for centered intervals, assuming additive sparsity on one list. For general intervals and marks we give the product bound outside an explicit exceptional set. It requires concentration of two lists on translated progressions and the third on a grid.

## 1. Setting

Take three lists $`X,Y,Z`$ of at most $`N`$ distinct positive integers each, all at most $`N^C`$ with $`C`$ fixed. Overlap is allowed. Use uniform time $`t`$ modulo one. A hit at label $`v`$ requires

```math
N(vt-n_v)\in I_v
```

with $`n_v`$ an integer, using a common real lift near $`t`$. Each $`I_v`$ is an interval in $`[-K,K]`$, $`K`$ fixed. Take a mark $`p_v(\gcd(v,n_v))`$ in $`[0,1]`$. Marks and intervals may vary with role and label. Write

```math
m_v=\frac{|I_v|}{N}\,\mathbb E_{n\bmod v}p_v(\gcd(v,n)).
```

A periodic, measurable score $`S(x,y,z;t)`$ on ordered triples of hits is nonnegative and bounded by the product of their marks. It requires distinct centers $`n_v/v`$ and has a fixed **pair cap**. That is, at every time and every pair of labels in fixed roles the sum of scores over the remaining role is bounded by a fixed constant. Scores can use arbitrary additional data at that time.

Take any family $`\mathcal T\subset X\times Y\times Z`$ of triples. A fixed $`\delta>0`$ and a set of $`N^{o(1)}`$ positive integers are given. For each $`(x,y,z)\in\mathcal T`$ assume there is a member $`c`$ of the set satisfying

```math
c\mid z,\qquad
  \frac c{\gcd(c,x,y)}\ge N^{1+\delta}. \tag{1}
```

Fix a choice for each triple. The position of this label can also vary by splitting the triples into three families. The bound to be proved is

```math
\sum_{\mathcal T}\mathbb E S(x,y,z;t)
  \le\sum_{\mathcal T}m_xm_y m_z+o(1). \tag{2}
```

In particular both sides use the **same** family. Boundedly many subdivisions allow lists of size $`O(N)`$, keeping all marks, scores and the parameter $`N`$ unchanged.

## 2. Centered intervals

**Theorem 1.** Let $`I_v=[-r_v,r_v]`$ and $`p_v=1`$ everywhere. Assume at least one list has additive energy $`o(N^3)`$, counting ordered solutions to $`v_1+v_2=v_3+v_4`$ within that list. Then (2) holds.

The same bound applies to the [scores that restore discarded hits](centered.md#4-scores-with-one-discarded-hit) under the stated retention hypothesis there. There is no separate pair-height condition in this theorem.

The proof on [centered intervals](centered.md) uses a congruence at the divisor $`c`$ to show that only subpower relation heights can contribute a central excess. A large common divisor of the first two coefficients would also divide the third hit numerator. Once these factors are removed, [paths of short relations](../freeze/README.md#1-the-setting) and the small-coefficient bounds apply.

## 3. Marked intervals

Use $`H(x,y)=\max(x,y)/\gcd(x,y)`$, with the analogous notation for the other pairs. In this section assume

```math
\min(H(x,y),H(x,z),H(y,z))\ge N^{1+\delta}
  \quad\text{on }\mathcal T. \tag{3}
```

There is no energy or monotonicity hypothesis here.

**Theorem 2.** For arbitrary intervals and marks (2) holds provided the following exceptional configuration is absent on $`\mathcal T`$ for some fixed $`\eta>0`$. Its parameters can vary over the triples.

```math
\begin{gathered}
q\mid z,\qquad c/\gcd(c,q)\le N^\eta,\qquad z/q\le N^{1+\eta},\\
a x+b y=k q,\qquad
1\le |a|,|b|\le N^\eta,\qquad 1\le |k|\le N^{1+\eta}.
\end{gathered} \tag{4}
```

Here $`q`$ is positive and the remaining parameters are integers.

**Corollary.** Under (1) and (3), assume also that one list has additive energy $`o(N^3)`$. The marked bound holds if any of the following conditions holds, with any fixed $`\epsilon>0`$. One may interchange $`X,Y`$.

1. Each triple satisfies $`g/\gcd(g,y,z)\ge N^\epsilon`$ for some divisor $`g`$ of $`x`$ taken from a set of $`N^{o(1)}`$ choices.
2. The labels $`x`$ in use lie on $`N^{o(1)}`$ grids of the form $`g[1,N^{2+o(1)}]`$ with arbitrary positive integer steps $`g`$. Here and below an interval multiplied by a step denotes the integer indices in that interval multiplied by the step.
3. Every progression $`b+g[-N^{1+\epsilon},N^{1+\epsilon}]`$ with integers $`b`$ and $`g\ge N^{1+\delta/2}`$ contains at most $`N^{1-\epsilon}`$ elements of $`X`$.
4. Every grid $`g[1,N^{1+\epsilon}]`$ with integer $`g\ge N^{1+\delta/2}`$ contains at most $`N^{1-\epsilon}`$ elements of $`Z`$.

In case 2 the added energy assumption may be omitted. These conditions may also be imposed on the participating labels themselves. For instance (2) holds on the triples for which $`z`$ belongs to no such grid carrying more than $`N^{1-\epsilon}`$ labels of $`Z`$. One may take finite unions by assigning each triple to its first applicable condition, then summing on disjoint families.

See [the marked proof](marked.md). The exceptional configuration in (4) comes from frequencies on a single line in a two-dimensional congruence lattice. Each of its low-density portions costs $`o(1)`$ by Theorem 1 on enclosing centered intervals, without any need to bound the Fourier mass there.

## 4. Scope and checks

Condition (1) requires a collection of divisors specified in advance with a subpower bound on its size. Taking $`c=z`$ separately at every third label generally violates this requirement. The results do not address every triple of steps and do not assume almost coverage.

For example the energy assumption matters in case 1 of the marked corollary. Take coprime $`c=N^3`$ and $`g=N^3+1`$ and use the labels

```math
x=g+i g c,\qquad z=c+j g c,\qquad y=g+c+k g c,
```

for $`1\le i,j\le\lfloor N/2\rfloor`$ and $`2\le k\le N`$. Keep the triples with $`k=i+j`$. They have $`y=x+z`$, pair heights at least $`N^3`$ since $`(x,z)`$ is coprime to $`gc`$, and the divisor quotients in (1) and case 1 are $`c`$ and $`g`$. Use unit marks and radius $`1/N`$. Scoring every such triple of hits at three distinct centers has pair cap one. At $`x,z`$ hits with distinct centers at half this radius have probability $`\gg N^{-2}`$. Indeed count nonzero displacements up to $`H(x,z)/(4N)`$, with $`(x,z)`$ lifts each and the middle half of the shorter interval included in both intervals. These hits yield a hit of $`y`$ whose center lies strictly between the two centers. Thus the left side of (2) is bounded below by a positive constant, while the right side would tend to zero.

Run `python3 -IB check.py` here for finite checks of the arithmetic in the two proofs. These checks supplement the asymptotic arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
