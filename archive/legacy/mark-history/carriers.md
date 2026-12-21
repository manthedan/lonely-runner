# Marks at positions known to an observer

[Main statements](README.md) · [Entropy of the recurring process](rates.md)

## 1. The conditional laws

Work on $`G=\mathbb R\times\mathbb A_f`$ with a random background $`B`$ that specifies a countable set $`C`$ of distinct sites, called the carrier. Let $`C_n\uparrow C`$ be an exhaustion known from $`B`$ by simple point processes of finite intensity. At the sites $`a\in C`$ take marks $`M_a`$ in a common standard Borel space. Assume the whole law stationary for translations and invariant under all positive rational dilations, with the carrier and its levels transported and mark values unchanged. Use measurable actions on standard probability spaces, and completed fields. Define

```math
P_a=\mathcal L(M_a\mid B,(M_b)_{b\ne a}). \tag{3}
```

Measurable enumerations from $`B`$ suffice. The kernel viewed as a family over sites transforms naturally under each action element by uniqueness. One may represent the enlarged background by adjoining the marked carriers with these kernels as marks, so the acting maps have their usual composition law.

**Lemma 1.** The family $`P`$ in (3) has zero relative entropy over $`B`$ for the real unit shift. Given $`B,P`$ the marks are independent with laws $`P_a`$.

First, the finite coordinates of distinct sites are almost surely distinct. Within a fixed level, a site having a companion with equal finite coordinate has a nearest such companion in absolute real distance by local finiteness. Break ties toward the right. The mean measure counting these sites and recording the nonzero real difference has the form $`dg\,\gamma(ds)`$ with $`dg`$ Haar measure on $`G`$ and $`\gamma`$ finite by finite intensity. This follows from stationarity.
Dilation by two preserves $`dg`$ and the companion rule, so $`\gamma`$ is invariant under doubling, impossible for a nonzero finite measure off zero by dyadic annuli. Exhaust the levels.

## 2. Entropy in residue classes

We use [the usual entropy rate for a partition given a factor](../prime-entropy/entropy.md#1-rates), with $`B`$ observed at all times. Relative entropy of an extension is the supremum of these rates on its finite partitions. For stationary words $`E,F`$ of finite one-step entropy,

```math
\begin{aligned}
  h(E\mid B)&=H(E_0\mid B,E_{<0}),\\
  h(E,F\mid B)&=h(F\mid B)+h(E\mid B,F).
\end{aligned} \tag{4}
```

Here an unindexed process in the conditioning means its whole path. For the first identity use the chain rule and decreasing conditional entropies. For the second, expand $`H(E_{[1,n]}\mid B,F_{[1,n]})`$ by the chain rule. Each term is bounded below by the entropy with infinite past and all of $`F`$. For fixed $`m`$ all but $`2m`$ terms are bounded above by the corresponding entropy using the previous $`m`$ letters of $`E`$ and $`F`$ on the surrounding $`2m+1`$ positions. Exhaust $`m`$, using convergence of conditional distributions and approximation by finite partitions.

Fix a level, a finite color partition of the marks and an integer $`b\ge1`$. Use just its sites with finite position in $`b^{-1}K`$. Record the colors in each real unit block in order known from $`B`$, for instance by real time with ties ordered by finite coordinates. Denote this word process by $`W`$. Its one-step entropy is finite. The count has finite mean, hence finite entropy by comparison with a geometric law, and the color list costs at most its length times the log alphabet size.

Split those sites into $`d`$ residue classes by $`b\lambda\equiv i\bmod d`$, with $`\lambda`$ their finite coordinate. Denote the corresponding subwords by $`W^i`$. Then

```math
h(W^i\mid B)=h(W\mid B)/d. \tag{5}
```

Indeed subtract $`i/b`$ in the finite coordinates and divide the whole position by $`d`$. The selected cell becomes $`b^{-1}K`$, and a block of length $`d`$ becomes a unit block. The transformed background contains exactly the same information since the change is invertible. The lists in the original and the transformed coordinates can be put in bijection given that background, including their division into the smaller blocks. This proves the identity by comparing finite word entropies first.

Fix one class and put $`E=W^i`$, with $`F`$ all the other subwords together. By (5) the relative rates of all classes sum to the joint rate. Subadditivity and (4) therefore give

```math
h(E\mid B,F)=h(E\mid B).
```

It follows by (4) and equality in conditioning that the conditional law of $`E_0`$ given $`B,E_{<0}`$ is unchanged on adding all of $`F`$. The same holds at every integer time. By iteration, given $`B`$ and the $`E`$ past before any integer cutoff, the whole $`E`$ future is conditionally independent of $`F`$. Indeed the successive conditional laws of future words can be taken to depend on $`B`$ and the preceding $`E`$ words alone.

## 3. The past of every word process

For each site of $`W`$ take its conditional color law $`P_a^W`$ given $`B`$ and all other colors in this word process. We claim that the entire family of these laws is measurable from $`B`$ and $`W_{<m}`$ for every integer $`m`$.

For a specified site $`a`$ of nonnegative time relative to the cutoff $`m`$, take $`E`$ to be its class and $`d=n!`$. The prediction given $`B,E_{<m},F`$ uses only $`B,E_{<m}`$ by §2, hence is measurable from $`B,W_{<m}`$. One may choose the site from $`B`$, as the assertion uses countably many block identities. As $`n`$ increases, the fields with $`F`$ included increase to the one with all colors except the color at $`a`$. Indeed each other site is eventually in a different residue class by §1. Martingale convergence gives the claim at $`a`$. Using earlier cutoffs handles every site simultaneously.

It follows that $`P^W`$ has zero relative entropy over $`B`$. For any stationary finite-alphabet word $`V`$ formed from $`B,P^W`$ we have $`h(W\mid B,V)=h(W\mid B)`$ since every letter of $`V`$ is already in the past of $`W`$ given $`B`$. Also $`h(V\mid B,W)=0`$. Apply (4) in both orders to obtain $`h(V\mid B)=0`$.

Now increase the level, take $`b=n!`$ and use increasing color partitions generating the mark space. Each one-site prediction in (3) tested on a fixed earlier color is a martingale limit of the $`P_a^W`$ evaluated on that color. The join of the corresponding zero relative entropy extensions has zero relative entropy by subadditivity on finite joins and finite-partition approximation. Thus $`P`$ has zero relative entropy over $`B`$.

For any site $`a`$ chosen from $`B`$, every prediction in the limiting family $`P`$ is measurable given $`B`$ and all marks except $`M_a`$. Indeed the remote past property holds already at each finite stage. One can partition by the integer block of $`a`$ to use a cutoff before it. Consequently the conditional law of $`M_a`$ given $`B,P`$ and all other marks is $`P_a`$. In a finite product of bounded one-site tests, integrate out one factor at a time given $`B,P`$. This gives conditional independence and proves Lemma 1.
