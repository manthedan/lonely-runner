# High counts with large multiplier lengths

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Simultaneous large hit counts after removing a most frequent center can attain a cubic upper tail only in a common progression of rank two. In the theorem here the ratio of the multiplier length to the amplitude can approach the list size up to an arbitrarily small fixed power gap. The height condition uses the ratio of the label height to the amplitude. The key step transfers **first moments** through inverse images of prime dilations. This produces many narrower windows, each supporting a complete tripartite family of short integer relations.

## 1. The characterization

Use $`\lesssim,\gtrsim,\asymp_*`$ for comparisons allowing uniform $`N^{o(1)}`$ factors along sequences with $`N\to\infty`$. Fix $`0<\epsilon<.01`$, $`C>1`$ and a positive integer $`k`$. For $`1\le i\le k`$ let

```math
\begin{aligned}
  &1\le h_i\le N^{1-\epsilon},\quad Y_i=N h_i,
    \qquad V_i\subset[Y_i/2,Y_i]\cap\mathbb Z,\quad |V_i|\le N,\\
  &N^\epsilon\le A_i\le M_i\le N^C,\quad
    L_i=M_i/A_i\le N^{1-\epsilon},\quad
    \sigma_i=\frac{L_i}{N A_i^2}.
\end{aligned}
```

Assume for each role at least one line of the following table. Here $`\alpha`$ is the absolute exponent in [Active Lifts](../active-lifts/README.md#1-results), with $`4/11<\alpha<.37`$.

| Bound on $`h_i`$ | Bound on $`h_i/A_i`$ |
| --- | --- |
| $`N^\alpha`$ | $`N^{\alpha-\epsilon}`$ |
| $`N^{5/11}`$ | $`N^{4/11-\epsilon}`$ |
| $`N^{11/14}`$ | $`N^{5/14-\epsilon}`$ |
| $`N^{1-\epsilon}`$ | $`N^{6/17-\epsilon}`$ |

At uniform time $`t`$ modulo one count hits $`(v,n)\in V_i\times\mathbb Z`$ with $`|vt-n|\le1/M_i`$, using a real lift. Write $`T_i(t)`$ for the remaining count after deleting all hits at one most populated center $`n/v`$ in this role. These counts are periodic. Let $`\sigma=(\prod_i\sigma_i)^{1/k}`$ and take $`h,A,M`$ as the respective maxima.

**Theorem 1.** The following conditions are equivalent.

1. There are measurable sets $`E`$ of times such that

```math
|E|\gtrsim\sigma,\qquad
T_i(t)\gtrsim N/L_i\quad(t\in E,\ 1\le i\le k). \tag{1}
```

2. We have $`h_i\asymp_* h,\ A_i\asymp_*A,\ M_i\asymp_*M`$ for all $`i`$, and $`A\lesssim h`$. There exists a single progression

```math
P(a,b;I,J)=\{ax+by:x,y\in\mathbb Z,\ |x|\le I,\ |y|\le J\},
  \quad I\ge J\ge1,\quad I J\asymp_*N,\quad
\max(|a|I,|b|J)\lesssim Nh \tag{2}
```

with nonzero integer steps containing $`\gtrsim N`$ labels of each role represented with $`y\ne0`$. For some $`R\asymp_*A`$ the map $`(x,y)\mapsto ax+by`$ is injective even on the enlarged box with lengths $`R I,R J`$.

For example, at $`h_i=N^{.35}`$ one may take $`L_i=N^{.95}`$ for all roles. This complements [Cluster Heights](../cluster-heights/README.md#1-the-result) and [Low Directions](../low-directions/README.md#1-the-enlarged-range), whose hypotheses can allow $`h_i/A_i`$ larger when $`L_i`$ is small. As usual the absence of a progression in (2) at fixed power tolerances gives a fixed power saving in (1), by taking subsequences. The necessary implication tolerates subpower enlargements of the hit radii.

[Corollary 4](anchor.md#1-additional-lists) shows that only one list needs to satisfy the table, with all other heights allowed up to $`N^C`$. The additional result there treats lists supplying many hits at a single center.

## 2. Narrower windows and short relations

Here use one role $`V`$ with $`Y=N h`$, dropping all subscripts. Assume (1) with the parameter hypotheses above except that **the table is omitted**. We may even allow $`1\le h\le N^C`$. Fix $`0<\gamma<\epsilon/4`$ and set

```math
B=N^\gamma,\qquad Q=N/(LB),\qquad H=Y/(M Q)=hB/A.
```

**Theorem 2.** There exist $`\gtrsim N^2 H/B^3`$ times $`z`$ separated by $`\gtrsim1/(Y M Q)`$, each with three lists of $`\asymp_* B`$ hits in $`V`$ at width $`\lesssim 1/(M Q)`$. The centers within and across the three lists at each time are all distinct. Every triple of these hits gives a relation

```math
m=v\times n,\qquad m\cdot v=0,\qquad 0<|m_i|\lesssim H \tag{3}
```

where $`v,n`$ are the triples of labels and numerators. A fixed opposite pair of labels and corresponding coefficient $`m_i`$ occur at $`\lesssim\gcd(v_j,v_k)`$ times in this family. At each time all but $`o(B^3)`$ triples can be required to have primitive normal height at least $`N^{\gamma/4}`$.

In particular $`A\lesssim h`$, by taking $`\gamma`$ arbitrarily small. In [the relation count](records.md) we obtain, for some $`G_*\ge1`$, at least $`\gtrsim N^2 H/G_*`$ distinct records $`(v,m/G_v)`$ with $`G_v=\gcd(v_1,v_2,v_3)\in[G_*,2G_*)`$, retaining the primitive height condition. This reaches the [raw count](../raw-normals/README.md#1-a-raw-count) at the smaller height. The assertion of Theorem 2 concerns one role. Its three lists are chosen inside that one role and may vary from time to time.

## 3. Proof

* [Pruning and prime lifts](lifts.md) proves Theorem 2. Excessively large counts on the narrower windows cannot carry the required first moment.
* [From records to progressions](records.md) applies [Primitive Harmonics](../primitive-harmonics/README.md#1-the-result) in a range of the table. A lower bound on the primitive height follows from having many completions of the same pair at each time.
* [All the roles](common.md) merges progressions and proves the converse. The planar sieve works even when $`L`$ exceeds the longer side of the progression.
* [One list with a height bound](anchor.md) proves Theorem 3 and Corollary 4.
* [Checks](checks.md) gives finite tests.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
