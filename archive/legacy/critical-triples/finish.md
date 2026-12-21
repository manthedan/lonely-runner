# Extracting weighted normals in two ranges

[Theorems](README.md) · [Reduction](reduction.md#3-removing-all-rectangles-of-the-two-kinds) · [Inverse statements](inverse.md)

## 1. A relation at the Fourier scale

Use (13) of [the reduction](reduction.md#3-removing-all-rectangles-of-the-two-kinds) with its fixed cutoffs. We first show that the mass on $`F\cap L`$ with $`\lambda(v)\le N^{1+o(1)}`$ is bounded below by a positive constant, using an appropriate uniform upper threshold.

To include the mixed masks, enlarge each by using the gcd with $`D_N`$ as in [the periodic clipping](cuts.md#3-a-periodic-clipping-for-the-gcd-test). This can only add eligible residues, since the winning mask is decreasing in the divisibility order. Each mask now has period $`m_i=\gcd(v_i,D_N)`$ in the numerator. Its added mean is $`o(1/N)`$ uniformly per label. In the pure case simply use no masks and $`m_i=1`$.

Fix $`0<\epsilon<1/4`$. For an allowed residue $`j\bmod m_i`$, the hit condition in the variable $`v_i t/m_i`$ is a circle interval centered at $`j/m_i`$ of radius $`r_{i,v_i}/(Nm_i)`$. Enlarge its radius by $`\epsilon/(Nm_i)`$ and convolve the indicator with the Fejér kernel

```math
\mathcal K_M(s)=M^{-1}\left|\sum_{k=0}^{M-1}e^{2\pi i k s}\right|^2,
  \qquad M=\lceil C_\epsilon N m_i\rceil.
```

Dividing by $`1-\epsilon`$ gives a majorant, since the tail outside radius $`\epsilon/(Nm_i)`$ is at most $`\epsilon`$ for large fixed $`C_\epsilon`$ by $`\mathcal K_M(s)\le1/(4M\|s\|^2)`$. Sum over allowed residues. The mean differs from the prescribed single mass by $`O(\epsilon/N)+o(1/N)`$, using the true mass of $`\pi`$ before enlargement.

The product of the three majorants integrates to the product of their means if $`\lambda(v)>(C_\epsilon+1)N D_N`$. Indeed any contributing nonconstant combination gives $`\sum_i k_i v_i/m_i=0`$ with $`|k_i|\le (C_\epsilon+1)N m_i`$. Multiplying by $`D_N`$ gives a forbidden relation. This proves an upper bound $`\pi(v)+O(\epsilon/N^3)+o(1/N^3)`$ for the expected score at such a triple. With small enough fixed $`\epsilon`$ it follows from (13) that

```math
\sum_{\substack{v\in F\cap L\\\lambda(v)\le (C_\epsilon+1)N D_N}}
\mu(v)\gg1. \tag{22}
```

The smallest relation has no zero entry here by $`L`$. Every restriction retains the two further exclusions in the sense that $`\mu`$ on it is $`o(1)`$ in each [admissible rectangle](reduction.md#3-removing-all-rectangles-of-the-two-kinds).

## 2. Consequences of actual hits

At positive score there is a unique primitive normal $`a`$ with $`a_1>0`$ to the speed and numerator vectors. Indeed

```math
(v/G)\times n=k a,\qquad
0<|k|h\le 2D/N \tag{23}
```

for an integer $`k`$, and every coordinate is nonzero by the distinct centers. Integer changes of lift preserve this vector product. If $`\lambda(v)\le N/4`$, every shortest relation $`c`$ has $`|c\cdot n|\le 3/4`$ and hence $`c\cdot n=0`$. It follows that $`h=\lambda(v)`$ and $`a`$ is unique for the triple with our sign convention.

We may discard $`o(1)`$ mass of scores to ensure

```math
|a_i|=h N^{o(1)}
```

uniformly, with no lower bound on $`h`$ needed. For any pair put

```math
d_{jk}=\frac{v_j n_k-v_k n_j}{\gcd(v_j,v_k)},
  \qquad 0<|d_{jk}|\le2H_{jk}/N.
```

For each fixed displacement value its mass in the time integral of the pair is at most $`2/(N H_{jk})`$ by [the displacement formula](../xi/test.md#1-uniform-upper-bound). Thus values below $`\xi H_{jk}/N`$ in absolute value cost at most $`4\xi/N^2`$ per pair before using the completion cap. Take $`\xi`$ tending slowly to zero with $`\xi=N^{-o(1)}`$. By (13) every pair contains a speed within a subpower factor of the largest and $`u_i=N^{o(1)}`$. Hence $`H_{jk}=D N^{o(1)}`$ and $`|k a_i|=u_i |d_{jk}|\ge(D/N)N^{-o(1)}`$ at retained occurrences. This gives the assertion by (23).

For the final scores keep any further restrictions below and split by the actual normal. Put $`w(v,a)=c_*N^2`$ times the integral of the score at this record. The integral at one record is at most $`8/(N^2 h)`$ by the cross product count of [Short relations §2](../short-relations/README.md#2-the-contribution-of-a-triple). The counting part uses just (23), since at most $`4D/(Nh)`$ multipliers occur and for each the numerator triples differ by multiples of $`v/G`$. Thus there are at most $`G`$ choices modulo the whole speed vector, each of length at most $`2/(N G D)`$.

Also $`u_i\mid a_i`$ by the relation on $`v/G`$ and $`\gcd(u_i,v_i/G)=1`$. If $`d\mid a_i/u_i`$ then $`d\mid d_{jk}`$. At most $`4H_{jk}/(d N)`$ nonzero displacement values are available, giving a pair mass at most $`8/(dN^2)`$. The completion cap applies even after splitting by the normal because each occurrence enters just one record. These bounds give (2) for sufficiently small fixed $`c_*`$ whenever the final mass is $`\gg1`$. The total score at fixed time is bounded by the original cutoff.

## 3. Relations below a fixed power

If for some fixed $`\alpha>0`$ the mass in (22) with $`\lambda(v)\le N^{1-\alpha}`$ has positive upper limit, restrict to this part on a subsequence. Each triple has one prescribed normal by §2. Bounded $`h`$ costs $`o(1)`$ mass by sparsity in one role. For a fixed relation with all coefficients nonzero, the number of triples is $`o(N^2)`$ by Cauchy–Schwarz on the pair sum in the first two roles. Its energy is bounded by the geometric mean of their energies by a second Cauchy–Schwarz on differences. Each individual triple costs $`O(1/N^2)`$ by the pair bound. Thus one may impose $`\min h\to\infty`$ sufficiently slowly. Then [the small relation theorem](../rescaled-triples/README.md#1-statement) removes $`\log h\le(\log N)^{1/2000}`$ at cost $`o(1)`$ since $`L`$ gives all its pair heights and the individual bound follows from §2.

Apply [the central estimate with comparable top speeds](../central-unbounded/anchored.md#2-application-to-central-scores). It gives $`o(1)`$ mass at $`D\ge N^b`$ for a fixed $`b<2.702`$ strictly above its threshold, since (13) gives exactly its restrictions on the gcds and speed ratio. Its central relation is the prescribed shortest one. The [short perpendicular vector estimate, Theorem 2](../affine-triples/README.md#2-three-simultaneous-returns) removes at cost $`o(1)`$ every occurrence admitting the vector excluded in (4), after dividing the scores by their fixed completion cap. Together with (23) these are the conclusions of the shorter range for any sufficiently small fixed $`\delta>0`$.

## 4. Quadratic height

Otherwise there is a restriction of (22) of mass $`\gg1`$ with $`\lambda(v)=N^{1+o(1)}`$ uniformly, by sending $`\alpha`$ to zero slowly. Here

```math
\mu(v)\le N^{-3+o(1)},\qquad D\ge N^{2-o(1)}.
```

Indeed if $`\lambda(v)\le N/4`$ use (23) and the single-record bound with the unique normal. For larger $`\lambda(v)`$ the Fejér majorant in [Short relations (3)](../short-relations/README.md#2-the-contribution-of-a-triple) gives $`\mu(v)\ll N^{-3}`$. The lower bound on $`D`$ follows from (23) and $`h\ge\lambda(v)`$.

Apply [Theorem 2](inverse.md#1-statement) to the weights $`c_*N^2\mu(v)`$, using only the scores still under consideration. If a positive mass persists at $`D\ge N^{2+\epsilon}`$ for any fixed $`\epsilon>0`$, case 1 of that theorem gives a rational plane with positive mass. This contradicts the further exclusions from (22), since we may split into the finitely many possible shifted statuses. Hence we may impose $`D=N^{2+o(1)}`$ uniformly. Then (23) gives $`h=N^{1+o(1)}`$. The number of possible normals per triple is subpower, since they lie in a sup norm ball of radius $`2D/N`$ and two distinct ones differ by a nonzero integral relation of norm at least $`\lambda(v)`$.

There exists a fixed $`\delta>0`$ such that excluding all triples admitting (6) with a nonzero relation of norm at most $`N^{1+\delta}`$ leaves mass bounded below along a subsequence. Otherwise one could let $`\delta`$ tend to zero slowly and retain mass $`\gg1`$ on triples admitting just such data. This is case 2 of Theorem 2 and gives the same contradiction. Decrease $`\delta`$ if necessary to be below $`\beta`$. This proves (5)–(6).

Finally if the surviving mass at $`\lambda(v)\ge c N`$ has positive upper limit for some $`c>0`$, use that part. The mass per triple is then $`O_c(N^{-3})`$ by the same two bounds. Discarding all triples below a sufficiently small fixed multiple of $`N^{-3}`$ in mass leaves $`\gg N^3`$ triples with the asserted lower bound on the sum of their weights. Otherwise impose $`\lambda(v)=o(N)`$ slowly, keeping a shortest normal on each triple. In either case there are at least $`N^{3-o(1)}`$ triples.

For both ranges, all the recorded hits and inequalities scale back to the original list by taking the scores at time $`gt`$ for the common multiplier $`g`$ of the reduction. The weights and normals are unchanged, and the three pair heights, gcd ratios and $`D`$ are invariant. This completes Theorem 1.
