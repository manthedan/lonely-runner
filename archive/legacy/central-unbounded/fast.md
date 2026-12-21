# A rectangle at one fast speed

[Main results and proof index](README.md)

The [earlier one-fast estimate](../triple-heights/fast.md) uses a dyadic decomposition of polynomially bounded lists. We will only need one rectangle at a time and use [the unrestricted Gál bound](../entropy-slopes/gal.md) to control the sums of gcds. We also give the truncation that avoids a pointwise condition involving the total number of occupied centers.

## 1. Selection

Take the same measures $`\mu,\pi`$ and score conditions as in [the arithmetic rectangle lemma](cuts.md#1-the-objective). Suppose $`\nu\le\mu`$ has mass bounded below and is supported on triples

```math
z>N^\epsilon\max(x,y)
```

for some fixed $`\epsilon>0`$. There is a rectangle $`R`$ with

```math
\nu(R)\gg1,\qquad \mu(R)\le\pi(R)+o(1).
```

To find it sort all the speeds together, with arbitrary tie rules between roles, and divide into blocks of at most $`\delta N`$ consecutive entries, using $`O(1/\delta)`$ blocks for any fixed small $`\delta>0`$. By the pair atom bound, triples on which $`z`$ belongs to the same block as $`x`$ or $`y`$ have mass $`O(\delta)`$. Take $`\delta`$ small so the remainder still has mass bounded below. For any remaining triple some block endpoint $`T`$ lies between $`\max(x,y)`$ and $`z`$, endpoints allowed. With $`B=T`$ or $`B=T N^{-\epsilon/2}`$ we have

```math
x,y\le B,\qquad z\ge N^{\epsilon/2}B.
```

Thus one such rectangle has the required mass. We prove the product upper bound throughout a rectangle of this type, using $`\beta=\epsilon/2`$.

## 2. Cell averages

For any of the lists or their union

```math
\sum_{v,w}\frac{\gcd(v,w)}{\max(v,w)}
  \le \sum_{v,w}\frac{\gcd(v,w)}{\sqrt{vw}}
  \le N^{1+o(1)}
```

by the Gál bound above. A bounded number of copies of a label is harmless. Put $`J=\lceil N^{1+\beta/2}B\rceil`$ and $`\Delta=1/J`$. We may partition the circle into cells of length $`\Delta`$ with the following property for the raw fast count $`Z`$,

```math
\|\mathbb E[Z\mid\text{cell}]-\mathbb E Z\|_2=o(1).
```

Indeed first take the sliding average over an interval of length $`\Delta`$. For a pair of fast speeds $`v,w`$, the real correlation of their individual hit intervals convolved with the autocorrelation of the normalized sliding interval is even and nonincreasing on the positive half-line. This follows by superposition of centered interval indicators. Its integral is $`4r_vr_w/(N^2vw)`$ and it is bounded by this quantity divided by $`\Delta`$. Sum on the mesh of step $`1/\operatorname{lcm}(v,w)`$ with multiplicity $`\gcd(v,w)`$ as in [the projected calculation](projected.md#1-three-projected-counts). The nonzero terms cost at most $`4r_vr_w/N^2`$ and the zero terms total

```math
\ll_K\frac{N^{1+o(1)}}{\Delta N^2 N^\beta B}=o(1).
```

This proves the required variance bound on sliding averages. Average over the origin of the partition to obtain the asserted choice of cells.

Let $`A`$ count all endpoints of the slower tested intervals within distance $`\Delta`$ of the time, with multiplicity. Its second moment is bounded by

```math
\ll\sum_{v,w\le B}\big(\Delta^2vw+\Delta\gcd(v,w)\big)=o(1)
```

where the sum uses just labels of the two slow lists. Indeed for each pair of endpoint signs there is the same mesh with a translation, and at most $`1+4\Delta\operatorname{lcm}(v,w)`$ terms of length at most $`2\Delta`$ contribute. Then apply the Gál bound also to the slow labels.

## 3. Completion

Drop scores where either slow hit interval fails to contain the whole cell. The loss at a time is at most $`K_1 A(X_1+X_2)`$ by the pair cap, using for $`X_1,X_2`$ the counts of occupied slower centers at that time. Indeed fix the failed label and the contributing label at each center of the other slow role. These counts have bounded second moments, so the integrated loss is $`o(1)`$.

In each cell count in each slow role all centers with a tested hit containing the whole cell. Write $`V`$ for the sum of the two counts and $`P`$ for the number of pairs of such centers from opposite roles at distinct locations. We have

```math
\|V\|_2=O(1),\qquad
\mathbb E P\le m_1m_2
```

by domination by the actual occupied centers and by the distinct-center estimate on individual pairs of labels. Here $`m_i`$ are raw means as in [the projected calculation](projected.md#1-three-projected-counts).

The remaining score is bounded pointwise both by $`PZ`$ and by $`K_1 VZ`$, since each slower center supplies at most one contributing label in its role at the given time. Use the first bound on $`V\le L`$ and the second on $`V>L`$. For fixed $`L`$, replacing $`Z`$ by its mean $`m_3`$ costs $`o(1)`$ by §2 against these cell tests of bounded second moment. The upper bound becomes $`m_1m_2m_3+O(1/L)+o(1)`$. Sending $`L`$ to infinity finishes the proof.
