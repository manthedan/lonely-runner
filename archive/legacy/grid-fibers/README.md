# Mixing three narrow grids through common phase fibers

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Consider grids $`a_i[1,N^{1+o(1)}]`$ whose three steps have pairwise gcds $`N^{o(1)}`$. Suppose the largest two steps both have size $`N^{\alpha+o(1)}`$ for a fixed $`0<\alpha<1/2`$. We prove a product upper bound for marked hits at distinct centers, including pair caps and common multipliers of arbitrary size. At the level of smooth tests we obtain an asymptotic formula with a power saving. This is a result on three separated grid directions. It does not give the same conclusion for arbitrary lists of speeds in this height range.

The main estimate concerns simultaneous large values of Fourier sums. For two large comparable steps with small gcd, a large overlap forces high conditional density on many lifts to a common phase. A one-step incidence count puts these lifts near rational points. Their denominators share most of a large modulus. Spacing on these fractions and a character estimate then rule out the overlap.

## 1. Marked hits

In each of three roles take a list of at most $`N`$ distinct positive integer speeds $`v`$. A hit at uniform time $`t\bmod 1`$ means $`N(vt-m)\in I_v`$ for some integer numerator $`m`$, with arbitrary interval $`I_v\subseteq[-C_0,C_0]`$ for fixed $`C_0`$. A mark $`p_v((v,m))`$ takes values in $`[0,1]`$, nonincreasing in the divisibility order of the gcd. These data may differ by role. For any sublist $`U`$ in one role write

```math
\mu(U)=\frac1N\sum_{v\in U}|I_v|\,\mathbb E_{m\bmod v}p_v((v,m)).
```

A score is nonnegative on ordered triples of hits, requires three distinct centers $`m_i/v_i`$ and is at most the product of the marks. For every two positions and every choice of labels in them, require the sum over remaining labels to be bounded pointwise by a fixed constant. Also suppose the total score is uniformly integrable. This holds, for example, when two roles count only the first label at each center in speed order, by [the uniform square theorem](../cluster-pairs/README.md#1-the-theorems) on the enclosing centered intervals and the cap. The score may depend on all other hits at that time.

**Theorem.** Consider $`N^{o(1)}`$ pairwise disjoint products of three sublists $`U_1\times U_2\times U_3`$. For each product suppose there are positive integers $`G,a_1,a_2,a_3`$ and a real $`H`$ satisfying, for a fixed $`\delta>0`$,

```math
\begin{gathered}
N^\delta\le H\le N^{1/2-\delta},\qquad
U_i\subseteq G a_i [1,N^{1+o(1)}],\\
a_i\le H N^{o(1)},\qquad (a_i,a_j)=N^{o(1)}\quad (i\ne j),\qquad
\text{at least two }a_i\ge H N^{-o(1)}.
\end{gathered}
```

Use uniform subpower bounds over the products. There is no size condition on $`G`$. Then the expected total score on these products is

```math
\le \sum_{U_1\times U_2\times U_3}
\mu(U_1)\mu(U_2)\mu(U_3)+o(1).
```

If all $`G`$ are one the uniform integrability assumption can be dropped.

**Proof.** Take $`B=N^{o(1)}`$ tending to infinity, at least the square of one plus the number of products. In each product remove all labels $`G a_i u`$ with $`u<N/B`$. By the cap at that role and any other and the $`O_{C_0}(N^{-2})`$ probability of distinct-center hits at a fixed pair, the total cost is $`o(1)`$. Split the remaining lists into dyadic inner bands $`Nh_i/2<u\le Nh_i`$ with $`h_i^{\pm1}=N^{o(1)}`$. There are still subpower many products. Apply [Transfer §3](transfer.md#3-large-common-factors-and-pair-caps) to these products and sum their single means. All $`H`$ here satisfy $`H^{2+\epsilon}\le N\le H^C`$ for some fixed $`\epsilon>0,C>2`$, as needed there.

## 2. Fourier estimate and proof guide

For $`H^{2+\epsilon}\le N\le H^C`$ with fixed $`\epsilon>0,C>2`$, take at most $`N`$ distinct integer labels $`u\in(Nh/2,Nh]`$ with $`h^{\pm1}=H^{o(1)}`$. Put

```math
F(\theta)=N^{-1}\sum_{u}f(u)e(u\theta),\qquad
B(\theta)=\sum_{m\ge1}\psi(m/H)F(m\theta)
```

for arbitrary subpower weights and a smooth test of compact support in $`(0,\infty)`$. If $`d=H^{1+o(1)}`$ is an integer then for some $`c>0`$

```math
\left|\left\{x:\#\{0\le j<d:|B((x+j)/d)|\ge H^{-c}\}\ge d H^{-c}
\right\}\right|< H^{1-c}/N.
```

1. [Projected incidences](graph.md) proves the rational assignment under the analogous many-lift hypothesis with absolute values inside the sum over multipliers.
2. [Signed sums](signed.md) proves the displayed estimate, also allowing a coprimality restriction on the multipliers. It uses the [character estimate](../prime-window/operator.md#3-a-character-estimate).
3. [Trilinear estimate](trilinear.md) excludes a common high level using two roles and gives a continuum approximation for primitive label triples with a power-saving error.
4. [Transfer](transfer.md) handles mark expansions, geometry, pair caps and common multipliers. It uses [the local projection estimate](../relative-grid/lifts.md#2-the-local-product-estimate) for unrestricted common multipliers.

## 3. Finite checks

Run `python3 check_fibers.py` here for exact tests of the common-lift counting, character-free congruence identities, central summation, gcd masks and determinant reconstruction. These tests only check finite identities used in the proof.
