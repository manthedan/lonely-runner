# Making the limit affine-invariant

[Theorems](README.md) · [Limits](limits.md) · [Minimization](minimum.md)

## 1. A sampling lemma

It will help to allow a finite multiset $`C`$ of marks at a position even in the input. The input is still simple on positions and has product ordered factorial pairs with its entire mark $`C`$. Flattening a configuration means writing all its member marks $`x\in C`$ at their common position, retaining multiplicities. For a measure $`\eta`$ on nonempty finite multisets put

```math
b(\eta)=\int\sum_{x\in C}\delta_x\,d\eta(C).
```

In this chapter suppose $`\eta`$ is the input mark measure and $`\alpha=b(\eta)`$ is finite. The mean coverage using all members is finite. Compute the selections $`Y,Z`$ on positions with their entire marks. Write $`\eta_Z`$ for the invariant rate of $`Z`$ and $`\beta=b(\eta_Z)\le\alpha`$. Starting with singleton marks gives exactly the setting in the [statement](README.md#1-coverings).

**Lemma 4.** For almost every value $`\beta_0`$ of $`\beta`$ there is a law of locally finite point measures on $`G\times S`$, allowing multiplicity, with these properties.

1. The law is affine-invariant and satisfies the same covering requirement.
2. Its first intensity is at most $`dg\,\beta_0(dx)`$.
3. Its ordered pair intensity on **distinct real times** is at most
   $`(dg\,\beta_0(dx))^{\otimes2}`$.

We will also use the version with no choice of $`\beta_0`$, giving the bounds $`dg\,\mathbb E\beta`$ and $`\mathbb E[(dg\,\beta)^{\otimes2}]`$. The pair statement excludes all coincidences of times, whatever the finite labels.

Use a Borel realization of $`S`$ as a Borel subset of a compact metric space $`S'`$, extending the shapes by the empty set. All intensity bounds are extended by zero. In the first version take $`\beta_0`$ in the support of the distribution of $`\beta`$ for weak convergence of finite measures on $`S'`$. In particular $`\beta_0\le\alpha`$. Use the positive invariant events $`E_n`$ where $`\beta`$ is within $`1/n`$ of $`\beta_0`$ in a compatible metric. In the second version take the whole space for every $`E_n`$.

## 2. Finite sets of maps

At stage $`n\ge2`$ draw

```math
D=\prod_{p\le n}p^{e_p},\qquad
e_p\text{ independent uniform on }\{n,\ldots,2n\}.
```

Put $`D_{\max}=\prod_{p\le n}p^{2n}`$, $`B=nD_{\max}`$. Independently take $`t`$ uniform on $`[0,B)\cap (n!)^{-1}\mathbb Z`$ and $`j`$ uniform on the integers of $`[0,B)`$. Use the map

```math
g\longmapsto (g-(t,j))/D. \tag{4}
```

Here $`j`$ denotes the diagonal integer in $`K`$. These maps preserve Haar measure. They have two useful properties.

* For each fixed compact subset of $`G`$ all the inverse images under (4) have finite coordinates in $`K`$ for $`n`$ large. Indeed the original compact has finite coordinates in some $`r^{-1}K`$ with $`r`$ a positive integer, and eventually $`r\mid D`$ for every choice.
* Postcomposition by any fixed translation from $`\mathbb Q\times\mathbb Z`$ changes the law of the map by $`o(1)`$ in total variation. For each $`D`$ the two intervals of choices shift by $`O(D)`$ in their original units with the same meshes, so the error is $`O(D_{\max}/B)`$. Postcomposition by division by any fixed prime just shifts one exponent by one for large $`n`$, at cost $`1/(n+1)`$.

## 3. Testing before changing coordinates

Take a countable determining list $`f_i\ge0`$ of continuous compactly supported tests of two points of $`G\times S'`$ on distinct real times. Choose the list uniformly dense on compact exhaustions with support in slightly larger compact sets still off the time diagonal. Each test has a fixed positive lower cutoff on the time gap.

Apply [Aligned Pairs, Theorem 1](../aligned-pairs/README.md#1-finite-tests) on $`E_n`$. Use an error of $`1/n`$, truncation $`n`$ and tests $`f_i`$, $`i\le n`$, pulled back by **every** choice (4). Omit any test whose position support does not yet pull back into finite coordinates in $`K`$ for all choices. This omits each fixed test only at finitely many stages. Sum each pulled-back test over members of the two marks and truncate the resulting function at $`n`$ to make it bounded. This leaves the sum clipped at $`n`$ unchanged. The integral on the upper side can only increase on removing this inner truncation, so it is at most

```math
\mathbb E_{E_n}\int f_i\,d(dg\,\beta)^{\otimes2}.
```

Indeed (4) preserves the position measure. The time gaps in the input are multiplied by $`D`$ from those on the test support. Use one box $`[-A_n,A_n]\times K`$ large enough to include all these input position supports and the preimages of $`[-n,n]\times(n!)^{-1}K`$. All the requirements at stage $`n`$ are finite.

Let $`Q_n`$ be the probability so obtained. Sample under this law, independently apply (4), keep only $`Z`$ and flatten. Write $`\Xi_n`$ for this point measure. For each fixed $`i`$ and all sufficiently large $`n`$ we have

```math
\mathbb E\min\left(n,\int f_i\,d\Xi_n^{\otimes2}\right)
  \le \mathbb E_{E_n}\int f_i\,d(dg\,\beta)^{\otimes2}+1/n. \tag{5}
```

Pairs within a single position make no contribution. The first intensity of $`\Xi_n`$ is $`dg\,\mathbb E_{Q_n}\beta`$ by the exact conditional first intensity of Aligned Pairs. In particular it is at most $`dg\,\alpha`$. The mark measure in it differs from $`\mathbb E_{E_n}\beta`$ by $`o(1)`$ in total variation because the laws on the invariant data differ by at most $`1/n`$ and $`\beta\le\alpha`$.

By the postcomposition estimates of §2 the law of $`\Xi_n`$ is asymptotically invariant in total variation under the listed translations and divisions. The common choice of $`Q_n`$ for all the maps is essential here.

## 4. Coverage before the limit

The entire input, flattened after the same map, covers zero at least $`k`$ times almost surely. In fact the original law is affine-invariant, $`Q_n`$ is absolutely continuous with respect to it, and there are only finitely many maps in use. We apply the original covering test to the **new positions**, without rescaling the sets $`D_x`$. The transformed full input has first intensity $`dg\,\alpha`$ by the same first moment argument.

With probability at least $`1-1/n`$ no removed point is in $`[-n,n]\times(n!)^{-1}K`$, by our choice of the box in Aligned Pairs. The expected number of individual marks of the entire input covering zero from outside that region tends to zero by integrability of $`|D_x|`$ against $`\alpha`$. Thus

```math
\Pr\left(\int 1_{\{-g\in D_x\}}\,d\Xi_n(g,x)\ge k\right)
  \longrightarrow1. \tag{6}
```

[Limits §1](limits.md#1-weak-convergence) finishes the proof of Lemma 4.
