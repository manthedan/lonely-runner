# Conditional entropy across child balls

[Main results and proof index](README.md)

Use the hypotheses of [Theorem 1](README.md#1-independence-from-a-common-shear).

## 1. Information fixed by the shear

In the marginal law of $`(Z,F)`$ the two variables are independent. Indeed the action of shears on $`Z`$ alone is mixing as $`|c|_p\to\infty`$. To see this first take events determined on bounded $`\lambda`$ balls. A sufficiently large shear separates their supporting balls. The Poisson restrictions to disjoint balls are independent. These events exhaust the process since all $`\lambda`$ values are finite. Thus any bounded function of $`Z`$ invariant almost surely under each of the shears $`c=p^{-j}`$ is constant, by taking its scalar product with its own translates. Apply this to the conditional expectation given $`Z`$ of any bounded test of $`F`$, using joint invariance under those shears fixing $`F`$.

Split $`Z`$ independently into red and green processes $`Z_r,Z_g`$ with probabilities $`\alpha,1-\alpha`$ for fixed $`0<\alpha<1`$. Use one coin per cluster independent of everything else. The two processes are independent marginally, and the pair is independent of $`F`$.

## 2. Conditional rates

Fix a parent ball $`B=p^{-b}\mathbb Z_p`$ and divide it into $`m=p^k`$ equal subballs $`B_1,\ldots,B_m`$. For each of $`Y,Z_r,Z_g`$ keep the points with $`\lambda\in B`$ meeting a fixed root window

```math
\ell\in\mathcal L_j,\qquad |u|_p\le p^j,\qquad
a_{\ne p}\in d^{-1}\prod_{q\ne p}\mathbb Z_q. \tag{4}
```

Here $`d`$ is a positive integer. Keep whole marks at the selected times. The different windows can be chosen separately. Their counts have finite mean on bounded time intervals since $`|a_p|_p\le p^{j+b}`$ for a witnessing root. Write $`\nu`$ for the total mean number per time unit, summing the three observations with their types. Let $`X_i`$ be the triple of restricted processes in child $`B_i`$.

Put $`\mathcal F=\sigma(F)`$. This field is preserved as a whole under shifts and dilations, and is fixed by shears when working on the marginal excluding $`J`$. For a partition $`V`$ of finite Shannon entropy use the conditional entropy rate

```math
h_\mathcal F(V)=\lim_{n\to\infty}\frac1n H(V_{[0,n)}\mid\mathcal F),
```

where the word consists of the first $`n`$ consecutive time-one translates. The limit exists by subadditivity.

For arbitrary finite partitions $`V_i`$ measurable on the whole observations $`X_i`$,

```math
\sum_{i=1}^m h_\mathcal F(V_i)-
  h_\mathcal F\left(\bigvee_{i=1}^m V_i\right)
  \le \nu\log m. \tag{5}
```

This is the conditional version of [the entropy comparison](../poisson-separation/information.md#1-entropy-across-translates). We give the details since the extra observation need not have finite entropy.

Use first a count partition on the parent in the unit interval with mesh $`\delta=1/n_0`$ and a finite partition of the marks in each type. The counts have finite entropy by their finite means. Test finitely many initial digits of $`\lambda`$ in the parent and bounded counts of roots by label sets and residue classes on bounded outside-$`p`$ windows. Include all residue classes at the chosen levels, so scaling by the $`p`$-power $`m`$ permutes those bins. These partitions generate the marks by refinement since the label and $`\lambda`$ supply $`a_p`$.

Write $`h_\delta`$ for the conditional rate on the parent. The dilation by $`m`$ followed by a shear transports the parent to each child, preserving the outside-$`p`$ windows. Use the transported mark partition in each child with the same time mesh $`\delta`$. Their joint partition refines that on the parent, using the additional $`k`$ digits of $`\lambda`$. Each child rate is $`h_{\delta/m}/m`$ since a word of length $`mn`$ in the child corresponds to a word of length $`n`$ on the parent at the finer mesh. This equality holds with conditioning on $`\mathcal F`$ because the full conditioning field is transported bijectively. Thus the deficit is at most

```math
h_{\delta/m}-h_\delta\le\nu\log m.
```

Indeed given the coarser counts, one letter from an alphabet of size $`m`$ per point specifies the finer counts. This entropy bound is valid also after conditioning on $`\mathcal F`$.

Conditional entropy deficits of words are nonnegative and increase under refinement of each symbol by the chain rule. Finitely many fixed translates in the partitions add bounded ends to the words, hence leave all rates unchanged. Approximate any finite partitions of the $`X_i`$ by coarsenings of these finite blocks. A change with probability $`\epsilon`$ on a finite alphabet of size $`a`$ costs at most the binary entropy of $`\epsilon`$ plus $`\epsilon\log a`$ in conditional rate by recording the discrepancy indicators. This applies also to the join and proves (5).

## 3. A red point in one child

For each $`i`$ consider the entire red configuration $`W_i`$ in the window of §2 in $`B_i`$ on $`[0,1)`$. Let $`\xi_i`$ comprise

* the $`Y`$ observation over the parent outside $`B_i`$,
* the green observation over the whole parent,
* $`F,J`$.

We claim

```math
I(W_i;\xi_i)\le\nu\log m. \tag{6}
```

In particular the joint law of these observations is absolutely continuous with respect to the product of its marginals.

Use first a finite partition $`W`$ of $`W_i`$ and a finite partition $`G`$ of the green observation in $`B_i`$. For all other children take finite partitions of their $`Y`$ and green observations, with join $`O`$. Use also a finite partition $`J_0`$ of $`J`$. The independence in §1 means that given $`\mathcal F`$ the successive red symbols are independent with their original laws and the entire green process is independent of them. Abbreviating length $`n`$ words by superscripts, we have

```math
\begin{aligned}
  n I(W;G,O,J_0\mid\mathcal F)
  &\le I(W^n;G^n,O^n,J_0\mid\mathcal F)\\
  &\le H(J_0)+I(W^n,G^n;O^n\mid\mathcal F).
\end{aligned}
```

The first step uses conditional subadditivity and the invariance of $`J_0`$ under shifts. The second uses the chain rule and the conditional independence of $`W^n,G^n`$. After division by $`n`$ the last mutual information has upper limit at most $`\nu\log m`$ by (5), taking $`(W,G)`$ in child $`i`$ and using subadditivity on the remaining children. Also $`I(W;\mathcal F)=0`$. This gives (6) on the finite observations and then on their generated fields.

For example to justify absolute continuity, take increasing finite partitions of the two variables generating their fields. Their joint densities against the product law are a nonnegative martingale with uniformly bounded integrals of $`z\log z`$ by (6). Its uniformly integrable limit is a density of the full joint law.
