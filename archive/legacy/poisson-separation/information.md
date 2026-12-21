# Information available from one translated window

[Main results and proof index](README.md)

Use the hypotheses of [Theorem 2](README.md). Split $`Z`$ independently into red and green points with respective probabilities $`\alpha,1-\alpha`$, where $`0<\alpha<1`$ is fixed. Color whole clusters, independently of everything else conditionally on the points. The two processes $`Z_r,Z_g`$ are independent marginally, by Poisson splitting. All required joint symmetries persist.

In $`Y`$ choose a ball $`B=c+p^h\mathbb Z_p`$ for $`\lambda`$. Keep all clusters in that ball meeting

```math
\ell\in\mathcal L_j,\qquad
a_{\ne p}\in d^{-1}\prod_{q\ne p}\mathbb Z_q
```

at some root, for fixed $`j,d`$. Call this process $`Y_B`$, retaining all root marks at the selected times. Write $`\nu`$ for its mean count per real unit of time. This is finite since $`a_p=u\lambda`$ lies in a bounded set on the ball. Increasing these windows exhausts $`Y`$.

## 1. Entropy across translates

For a finite or countable partition $`V`$ of finite Shannon entropy write $`h(V)`$ for its entropy rate under time-one shift. Use natural logarithms. Thus, writing $`V_{[0,n)}`$ for $`n`$ consecutive translates,

```math
h(V)=\lim_n n^{-1} H(V_{[0,n)}).
```

The limit exists by subadditivity. We use only the chain rule, subadditivity, and that conditioning decreases entropy.

For $`m=p^k`$, embed $`B`$ as one of the $`m`$ equal subballs $`B_1,\ldots,B_m`$ of a larger ball $`P`$. These are translates of $`B`$. Let $`Y_i`$ use exactly the same tests apart from replacing $`B`$ by $`B_i`$. For arbitrary finite partitions $`V_i`$ measurable in the respective whole processes $`Y_i`$,

```math
\sum_i h(V_i)-h\left(\bigvee_i V_i\right)\le m\nu\log m. \tag{4}
```

Here the rate of an entire $`Y_i`$ need not be finite.

For completeness we give the argument of the finite-prime entropy bound. Use first a count partition on the unit interval in the parent process $`Y_P`$ on a mesh $`\delta=1/n_0`$. Each cell records the counts according to a fixed finite partition of cluster marks. These count partitions have finite entropy by the finite means of the counts, for instance by comparison with a geometric distribution. Partition marks using some first digits of $`\lambda`$ in the parent ball, and bounded counts of root categories using finitely many label bins and residues of the outside-$`p`$ coordinates in a bounded window. These tests exhaust the marks by refinement, since the label and $`\lambda`$ give $`a_p`$. Denote the rate of the count partition by $`h_\delta`$.

Dilation by $`m`$ and a shear take the parent law to each child law. The outside-$`p`$ window is unchanged and its finite residue bins are permuted. Use the transported mark partitions for the children with time mesh $`\delta`$. Their join refines the parent partition at that mesh, because the child index supplies $`k`$ extra digits of $`\lambda`$. The rate of each child equals $`h_{\delta/m}/m`$, by comparing a word of length $`mn`$ with the parent word of length $`n`$ on the finer mesh. Thus the deficit on the left of (4) is at most

```math
h_{\delta/m}-h_\delta\le m\nu\log m.
```

Indeed given the coarser counts in a word, one symbol from an alphabet of size $`m`$ per parent point suffices to specify the finer counts.

The deficit is nonnegative and increases under refinement in any one coordinate, by the corresponding finite-word statements. Including finitely many time-one translates in each count partition leaves the rates unchanged, since only bounded end portions of the words are added. The finite partitions $`V_i`$ can be approximated simultaneously by such observations and their coarsenings. On a fixed alphabet of size $`a`$, changing symbols with probability $`\epsilon`$ changes the rate by at most the binary entropy of $`\epsilon`$ plus $`\epsilon\log a`$, using the error indicators. The same applies to the join. This proves (4).

## 2. A red symbol with green observations

Let $`W`$ be a countable symbol of finite entropy defined on the red points of $`[0,1)`$. Let $`G`$ be such a symbol on the green points in that interval, and write $`G_\infty`$ for all its integer translates. The red symbols in successive unit intervals are independent and identically distributed. The full sequences of the two colors are independent of each other.

We claim the following bound for mutual information, writing the second argument for the entire indicated observations:

```math
I(W;Y_B,G_\infty)
  \le \frac{H(W)+H(G)}m+\nu\log m,\qquad m=p^k. \tag{5}
```

In particular the green information is charged only once, although it is shared across all $`m`$ windows.

Take $`V_i`$ corresponding under shear to one finite partition of $`Y_B`$. Let $`G'`$ be a finite block of translates of $`G`$. For each $`i`$ and words of length $`n`$, temporarily abbreviate the words of $`W,G',V_i`$ by $`W^n,G^n,V_i^n`$. Then

```math
n I(W;V_i,G')\le I(W^n;V_i^n,G^n)
  \le I(W^n,G^n;V_i^n).
```

The first inequality uses independence of the red symbols and subadditivity of conditional entropy. The second uses $`I(W^n;G^n)=0`$ and the chain rule. Put $`A=(W^n,G^n)`$. Summing over $`i`$ and using conditional subadditivity again gives

```math
\sum_i I(A;V_i^n)\le H(A)+\sum_i H(V_i^n)-H(V_1^n,\ldots,V_m^n).
```

All the terms $`I(W;V_i,G')`$ agree because the shears fix both colors of $`Z`$. Divide by $`mn`$, let $`n\to\infty`$, and use (4) and $`h(G')=h(G)\le H(G)`$. This proves (5) for the finite observations. Exhaustion gives the general case, for instance by conditioning the probabilities of the countable $`W`$ and using finite truncations first.
