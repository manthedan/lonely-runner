# Local predictions with uniform label errors

[Results](README.md) · [Ordering](order.md) · [Common primes](agreement.md)

Work with a real coset $`R`$ from [the ordered process](order.md#1-the-selections) and the ordinary cell. Use its positive-rate event and, when needed, disintegrate by its rate $`w>0`$. All Palm probabilities in this chapter are at a typical member of $`R`$ in a real component. They use roots in unit time divided by $`w`$.

## 1. The best simultaneous prediction

Use [the hidden coordinates](../prime-hidden/README.md#2-the-result) of $`R`$. Write $`U=U_R`$, $`r=\dim U`$ and take a rational basis. The real drift $`u`$ has rationally independent coordinates. The hidden position $`Y`$ of a typical member has an absolutely continuous law on

```math
(U_\mathbb R/\mathbb R u)\times F^r.
```

The finite label $`z\in K`$ is Haar. At any two members of $`R`$ in the stationary lift, the difference of their hidden positions equals the image of their time gap $`h\in U`$ in the real quotient and its diagonal image in $`F^r`$. The lift is unique up to translation. Under each residue projection the typical point law restricts to that residue and the hidden position divides by the modulus, up to a change of coordinates, by [the residue partition](../prime-hidden/partitions.md#1-a-partition-by-residues).

For each prime $`p`$ use the following countable family of rules for guessing $`z\bmod p`$ from $`Y_p\in\mathbb Q_p^r`$.

* Choose an affine coset $`D`$ of a compact open subgroup $`B`$.
* Choose a subgroup $`B_0\subset B`$ of index $`p`$ and assign the $`p`$ cosets of $`B_0`$ in $`D`$ bijectively to the labels modulo $`p`$. Outside $`D`$ the guess fails.

These are countable choices since all the subgroups contain a sufficiently small integral ball and are contained in a sufficiently large one. Indeed $`pB\subset B_0`$. The family is unchanged by affine coordinate changes and permutations of the labels.

For each rule let $`s_j`$ be its conditional success probability given label $`j\bmod p`$. Use the three quantities

```math
\mathcal S_p=\{(s_j)_{j\bmod p}:\text{all rules}\},\qquad
T_p(b)=\sup_{s\in\mathcal S_p} b\cdot s,\qquad
m_p=\sup_{s\in\operatorname{conv}\mathcal S_p}\min_j s_j.
```

The last quantity allows randomization among a finite list of rules. It is the minimum of $`T_p(b)`$ over probability vectors $`b`$, by finite-dimensional minimax on the closed convex hull. Equivalently, a vector with every coordinate at least $`t`$ lies in that hull unless a separating linear functional gives $`T_p(b)<t`$ for some probability vector, by separation from the translated positive orthant. These statistics are measurable. In particular rational probability vectors suffice for the infimum.

**Lemma 1.** The value of $`m_p`$ is unchanged under every projection of modulus coprime to $`p`$.

**Proof.** Fix the modulus $`d`$. In each of the $`d`$ projected components restore the old names of the $`p`$ labels by their induced permutation. Every original success vector is the average of success vectors in these components. The chosen rule transports by the local affine maps, and Haar labels make the $`d`$ alternatives uniform even conditionally on each $`p`$ label. Consequently $`T_p(b)`$ is at most the average of the projected values with names restored.

Square the inequality and use Jensen up to the average of squares. Sum over all permutations of a given rational probability vector $`b`$, and take expectation over components. The two extremes agree by stationarity under every projection. This forces equality throughout, so all restored projected values coincide with the original. Take the countable family of rational tests and then the infimum. $`\square`$

## 2. Frequency of poor predictions

Fix $`0<\epsilon<1`$ and let $`e_p=1_{\{m_p<1-\epsilon\}}`$. Almost surely

```math
\sum_p\frac{e_p}{p}<\infty. \tag{4}
```

Indeed the [linear label theorem](../prime-channels/README.md#1-result) supplies rules on $`\mathbb Z_p^r`$ outside a set $`E`$ of primes of finite reciprocal sum. At a typical point only finitely many of those rules fail almost surely. Fix the real component. At each prime outside $`E`$ with $`e_p=1`$ choose one label where the supplied rule has conditional error at least $`\epsilon`$. If these primes have divergent reciprocal sum, take successively longer finite initial sets of them with reciprocal sum $`H'`$ tending to infinity.

The number of chosen labels seen at the random point, divided by $`H'`$, tends to one in mean square by independence of Haar residues. The same normalized count requiring also a prediction failure tends to zero almost surely, hence in mean by uniform integrability. Its expectation is at least $`\epsilon`$, a contradiction.

We need the error with pairs sampled at the primes where they agree. Put $`H(P)=\sum_{p\le P}1/p`$. For a pair $`i,j`$ in the ordinary cell put

```math
E_{ij}=\{p:p\mid z_j-z_i\}.
```

**Lemma 2.** For any fixed compact interval $`I\subset(0,\infty)`$,

```math
\frac1{H(P)}\ \mathbb E
\sum_{\substack{i,j\in R,\ z_i,z_j\in K\\
s_i\in[0,1),\ s_j-s_i\in I}}
\sum_{\substack{p\le P\\p\in E_{ij}}}e_p
\ \longrightarrow\ 0. \tag{5}
```

**Proof.** We can condition on the rate $`w`$. Fix $`p`$ and weight pairs of $`R`$ in the ordinary cell by $`e_p1_{\{p\in E_{ij}\}}`$. Their mean density per unit root time at positive gap $`s`$ is bounded by $`w^2`$. It is constant in $`s`$ by [the real rescaling argument](../prime-atoms/frequencies.md#3-real-rescaling).

In detail, the weight survives every common-residue projection at a prime $`l\ne p`$ by Lemma 1. Insert the number of agreeing primes $`l\le L`$ other than $`p`$ divided by $`H(L)`$ into the pair average. The error tends to zero by mean square convergence to one under the unweighted product law. Projecting at each such agreement and summing over root residues gives the relation for the density $`b`$

```math
\int g(s)b(s)\,ds=
  \lim_{L\to\infty}\frac1{H(L)}
\sum_{\substack{l\le L\\ l\ne p}}\frac1l\int g(s)b(s/l)\,ds
```

for continuous compactly supported tests on the positive half-line. This is the logarithmic averaging identity of the cited argument.

For the constant, average the correlations of counts on two unit time intervals over increasing positive separations, with both labels in one fixed residue modulo $`p`$. The component rate is $`w/p`$ by [Ordering §1](order.md#1-the-selections). Since $`e_p`$ is a component weight, summing over the $`p`$ residues gives $`b=w^2\mathbb E[e_p\mid w]/p`$ by the mean ergodic theorem. Now (4) and dominated convergence yield (5), including the averaging over the bounded rate. $`\square`$
