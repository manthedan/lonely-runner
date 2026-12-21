# Choosing the groups and the scale with two pair bounds

[Main results and proof index](README.md)

Argue by contradiction to the [main theorem](README.md). Thus along a sequence the weights $`w`$ sum to at least a fixed positive constant times $`N^2`$. Use a common normalization so that $`w\le1/h`$ and the pairs $`x,y`$ and $`x,z`$ each have pointwise completion bound one. The integrated weight at either such pair is then at most one after a fixed rescaling, by the [pair calculation](../rescaled-triples/congruences.md#1-residues-of-the-numerators). We call these pairs capped. The third pair $`y,z`$ has no such bound in this chapter.

Use indices $`1,2,3`$ for $`x,y,z`$ and $`a,b,c`$ respectively, with $`g=\gcd(|b|,|c|)`$. Throughout,

```math
H_*=\exp((\log N)^{1/2000}),\qquad h\le H_*,\qquad \min h\longrightarrow\infty.
```

## 1. Relative weights at a pair of groups

Use exactly the [optimizing groups](../rescaled-triples/classes.md#1-groups-and-ratios), independently in the three positions. In one position a group $`I`$ has size $`m_I`$ and rational center $`u_I>0`$. Each label $`v`$ in that group has

```math
\lambda_v=u_I/v=b_v/d_v,\quad (b_v,d_v)=1,\quad
H(\lambda_v)=\max(b_v,d_v)\le H_*.
```

Here $`H`$ uses absolute numerator and positive denominator on signed rationals. Put

```math
F(\lambda_v)=\log b_v+2\log d_v,\qquad
q_v=\log m_I-\theta F(\lambda_v),\qquad \theta=1-10^{-8}.
```

Maximize the sum of $`q_v`$ over the partition and its centers. Centers within each position are distinct, $`m_I\le H_*^2`$, and the [group move](../rescaled-triples/classes.md#1-groups-and-ratios) gives

```math
\sum_{v\in S}(q_v+1)\ge |S|\log |S|-\theta\sum_{v\in S}F(u/v)
\tag{1}
```

for any nonempty subset $`S`$ in that position and rational $`u>0`$ with $`H(u/v)\le H_*`$ on $`S`$.

Write $`I_i,m_i,b_i,d_i`$ for the group, size, numerator and denominator at label $`x_i`$ on an edge. Thus the $`b_i`$ are group data, separate from the coefficient $`b`$. Put $`\rho_i=a_i/\lambda_{x_i}`$ so that $`\sum_i \rho_i u_{I_i}=0`$. For each $`i`$ order the two other positions $`j,k`$ and use the adjusted slope $`\beta_i=\rho_j/\rho_k`$. Define

```math
p_i(I,J,\beta)=\frac{\sum_{I_j=I,\,I_k=J,\,\beta_i=\beta}w}{m_I m_J},
  \qquad L=\max_i(-\log p_i(I_j,I_k,\beta_i)).
```

Use these full loads throughout, even after restricting the family. The capped pairs ensure $`L\ge0`$. For $`i=1`$, $`p_i`$ can exceed one, but

```math
\sum_{I,J,\beta}m_I m_J p_i(I,J,\beta)=\sum w\le N^2
```

still holds.

Take any subfamily of weight $`N^2 e^{-D}`$ and use expectation proportional to this weight. Then

```math
\mathbb E\!\left(\log g+\sum_i
  \left(\log H(\beta_i)+|\log(m_i/h)|+
  |F(\lambda_{x_i})-\log m_i|+\log d_i+
  |\log(b_i/m_i)|+\log(h/|a_i|)\right)\right)
  \ll 1+D+\mathbb E L .\tag{2}
```

Indeed [Lemma 2 and (7), (14), (19) of the slope argument](../short-span/slopes.md#3-proof-of-lemma-2-the-original-coefficients) already allow one uncapped pair. In particular (7) includes $`\log g`$. The proof of (9) there uses the total weight identity above for every pair. The later steps using capped pairs apply to $`x,y`$ and $`x,z`$, together meeting every role. The [changes for separate positions, the restriction on heights in (1) and the choice of penalty parameter](../rescaled-triples/classes.md#1-groups-and-ratios) work without further change.

## 2. Finding the scale

The weight where $`L`$ is bounded by any fixed constant is $`o(N^2)`$. Otherwise apply (2) on that subfamily and keep positive mass where $`\lvert\log(m_1/h)\rvert+\log(h/|c|)`$ is bounded. At each capped pair $`x,y`$ there are only boundedly many choices of $`\beta_3`$ since $`\sum_\beta p_3(I_1,I_2,\beta)\le1`$. Each fixes $`a/b`$. Now $`\log|c|=\log m_1+O(1)`$ and $`m_1\to\infty`$ uniformly, so the [fixed-slope divisor estimate](../rescaled-triples/congruences.md#1-residues-of-the-numerators) with $`U=\log m_1`$ contradicts the retained mass.

Edges with $`L>20\log H_*`$ also cost $`o(N^2)`$. Each adjusted slope has height at most $`H_*^3`$, leaving $`O(H_*^6)`$ choices. For each of the three indices, sum the defining small load times $`m_{I_j}m_{I_k}`$ over slopes and pairs of groups.

Thus we can pass to a subsequence with

```math
T\to\infty,\qquad T<L\le2T,\qquad T\le20\log H_*,
  \qquad B=\log T,\qquad J=T^{1.1},
```

where the indicated range of $`L`$ has weight at least $`N^2 B^{-2}`$. Use dyadic $`T`$ and the summability of $`1/(\log T)^2`$ along these values. In particular $`N\ge\exp(T^{1000})`$ eventually. On this range the right side of (2) is $`O(T)`$. By Markov we may require every nonnegative quantity in the expectation there, including $`\log g`$, to be at most $`J`$ with loss of a vanishing proportion. Choose one common index attaining the maximum in $`L`$, retaining at least a third of the remaining weight. For each pair of groups opposite that index and each adjusted slope the remaining weight is at most $`e^{-T}`$ times the product of the two group sizes.

In each role bin the logarithms of group sizes into intervals $`[kJ,(k+1)J)`$. On an edge the bin indices differ by at most three. In the $`x`$ role discard the bins containing fewer than $`N B^{-4}`$ labels each. Their aggregate cost is at most $`7N^2 B^{-4}`$, by fixing a label $`y`$ first and using the cap at $`x,y`$. At most $`B^4`$ bins remain in the $`x`$ role. Keep one retaining at least $`N^2 B^{-7}`$ weight and put $`m=\exp(kJ)`$ at its lower endpoint. Thus

```math
\begin{gathered}
1\le m\le H_*^2,\qquad
|\log(m_i/m)|,\ |\log(h/m)|,\ |\log(b_i/m)|\le6J,\\
d_i\le e^J,\qquad H(\beta_i)\le e^J,\qquad \log g\le J.
\end{gathered}\tag{3}
```

These conditions and the small load at the chosen group pair position will be used in [the lift](coordinates.md).
