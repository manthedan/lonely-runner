# Extracting families with one common rank

[Main result](README.md) · [Joining the vertices](links.md) · [Growth by contraction](growth.md)

Work in a countable simple matroid $`W`$ with events $`A_x`$ such that, for a fixed $`a\in(0,1)`$,

```math
\Pr(E_S)=a^{r(S)},\qquad E_S=\bigcap_{x\in S}A_x \tag{P1}
```

for every finite set $`S`$. Write $`r(S\mid B)=r(S\cup B)-r(B)`$ for finite sets. We use the [finite closure bound](../divisibility-panels/rank.md#2-the-rank-and-its-moments) for such matroids and their minors. Indeed a finite contraction amounts to conditioning on the contracting events. In rank $`j`$ the bound on the size of a simple restriction is

```math
[j]_q=\frac{q^j-1}{q-1},\qquad q=1/a.
```

## 1. Extraction from disjoint finite sets

Take an infinite sequence of pairwise disjoint independent sets $`X_i`$ of the same positive size $`h`$, and a fixed finite set $`A`$. Choose a finite $`B\supseteq A`$ minimizing

```math
t=\limsup_i r(X_i\mid B).
```

After deleting finitely many terms the displayed ranks are at most $`t`$. For every finite enlargement of $`B`$ the limsup is still $`t`$. Hence we can take a subsequence such that for every nonempty finite set of indices $`J`$,

```math
r\Big(\bigcup_{i\in J}X_i\ \Big|\ B\Big)=t|J|. \tag{P2}
```

Choose the next term with rank $`t`$ even upon adjoining all preceding terms to $`B`$. The closure bound gives $`t>0`$. When $`t=h`$ the sets are jointly independent even over $`A`$.

Suppose $`t<h`$. For each $`i`$ choose $`P_i\subset X_i`$ of size $`t`$ spanning $`X_i`$ over $`B`$, and $`x_i\in X_i\setminus P_i`$. We claim that after a further extraction the sets $`S_i=P_i\cup\{x_i\}`$ satisfy

```math
r\Big(\bigcup_{i\in J}S_i\Big)=t|J|+1. \tag{P3}
```

Indeed contract all the $`P_i`$. Ranks on finite sets here mean the eventual ranks after contracting increasing finite initial unions, which stabilize since they are nonincreasing nonnegative integers. Thus the closure bound still holds for simple restrictions of bounded rank. All $`x_i`$ belong to the closure of $`B`$ in this contraction, and none is a loop. To check the latter, $`x_i`$ is independent over $`P_i`$ and by (P2) the other $`P_j`$ are jointly independent over $`B\cup X_i`$. So infinitely many $`x_i`$ are parallel. Keep this subsequence. On a finite set $`J`$ the same parallelism holds in the contraction by just the $`P_i`$ for $`i\in J`$, since the remaining $`P_j`$ are jointly independent over $`B\cup\bigcup_{i\in J}X_i`$. This proves (P3).

A family of **petals of size $`b`$** here means pairwise disjoint independent $`b`$-sets $`F_i`$, infinitely many, satisfying

```math
r\Big(\bigcup_{i\in J}F_i\Big)=(b-1)|J|+1,\qquad
F_i\cup F_j\text{ is a circuit for every }i\ne j. \tag{P4}
```

Rank formulas for a family always refer to nonempty finite $`J`$. One can trim the $`S_i`$ in (P3) to get (P4) with $`2\le b\le t+1`$. Indeed after contracting all other $`S_j`$, the set $`S_i`$ has rank $`t`$ and hence one unique circuit $`F_i`$. Contracting just one other $`S_j`$ gives the same circuit, since the rank on $`S_i`$ is unchanged. For clarity, if further contraction does not lower the rank of a set, it cannot lower the rank of any subset, by submodularity. Thus the unique circuit of $`S_i\cup S_j`$ is $`F_i\cup F_j`$. Pass to an infinite subsequence with common size $`b`$, which cannot be one by simplicity. Removing $`t+1-b`$ elements per set from (P3) gives the required lower rank bound. The upper bound follows by adding the sets one at a time and using the circuit with the first set.

## 2. Adding an intersection by averaging

The following argument extends [the line construction](../panel-completion/stars.md) to sets of arbitrary fixed size. Suppose $`F_i`$ are independent $`b`$-sets with the rank formula in (P4). The pair-circuit condition is not required here. Then the limit

```math
Y=\lim_{m\to\infty}\frac{1}{m a^{b-1}}
\sum_{i=1}^m 1_{E_{F_i}} \tag{P5}
```

exists in $`L^2`$ and is an indicator of mean $`a`$. Indeed the averages are Cauchy by the constant pair expectations $`a^{2b-1}`$ for different indices. Each fixed positive integral moment of the limit equals $`a`$ by (P4), since repeated indices are negligible and the averages are uniformly bounded. Use $`\mathbb E[Y^2(Y-1)^2]=0`$. Also $`Y=1`$ almost surely on every $`E_{F_i}`$, by taking its conditional mean there.

We can adjoin this event as a point with (P1), identifying duplicates. For any finite tuple $`D`$ of previous points consider $`r(F_i\mid D)`$. Only finitely many values are below $`b-1`$, since $`m`$ such indices would give

```math
1+m(b-1)\le r(D)+m(b-2).
```

If infinitely many values are $`b-1`$, take two such $`i,j`$ with $`r(F_i\cup F_j\mid D)=2(b-1)`$, using the same finite-exception bound at $`D\cup F_i`$. For every $`k`$ outside a finite set we have

```math
r(F_i\cup F_j\cup F_k\mid D)\ge3(b-1),
  \quad
r(F_i\cup F_k\mid D),\ r(F_j\cup F_k\mid D)\le2(b-1).
```

The lower bound again uses finite exceptions and the upper bounds use $`r(F_k\mid F_i)=r(F_k\mid F_j)=b-1`$. Submodularity gives $`r(F_k\mid D)\le b-1`$. Thus the conditional ranks are eventually constant, either $`b-1`$ or $`b`$. Taking (P5) conditional on $`E_D`$ gives probability one or $`a`$ accordingly. This proves the increment property. As in [the simultaneous extension argument](../panel-completion/stars.md#3-simultaneous-extension), increments of zero persist by event containment. The old increments still lie in $`\{0,1\}`$ by monotonicity of probabilities and the diminishing new increment. The rank axioms follow. The proof works with earlier added points in $`D`$, so any countable selection of such additions is possible simultaneously.

In particular suppose a finite independent set $`F`$ satisfies

```math
r(F_i\mid F)=b-1,\qquad r(F_i\mid D)=b
  \quad\text{for all }D\subsetneq F.
```

Then the new point is in the closure of $`F`$ and of no proper subset, by the conditional calculation. We say it has support $`F`$ in that independent set.

## 3. The minimal size

Say a finite independent $`b`$-set $`F`$ is **active** if there are arbitrarily many pairwise disjoint $`b`$-sets $`G_i`$ disjoint from $`F`$ such that $`F\cup G_i`$ is a circuit for each $`i`$. This is a measurable condition on countable incidence data, using only finite witnesses at each prescribed number. One may choose infinitely many such $`G_i`$ disjointly by a greedy selection, since previously chosen points hit only boundedly many members of any disjoint family.

Suppose some active sets exist and use the least possible size $`b`$. By simplicity $`b\ge2`$. Every infinite collection of disjoint independent sets of size $`h<b`$ admits an infinite jointly independent subsequence even over any prescribed finite set. Otherwise §1 gives (P4) at size at most $`h`$, contradicting minimality since each member of (P4) is active.

For an active $`F`$ of minimal size $`b`$, apply §1 to its chosen $`G_i`$ over $`A=F`$. The circuit condition gives $`t\le b-1`$. By minimality $`t=b-1`$ and a subsequence of the $`G_i`$ themselves satisfies (P4), since any trimming would lower the size. By §2 one can adjoin a point of support $`F`$ using these $`G_i`$. Indeed the circuit $`F\cup G_i`$ gives exactly the last conditional-rank conditions in §2. Thus we can make this addition for every active $`b`$-set simultaneously. No invariance of the choices of auxiliary points will be needed.

More generally for **any** disjoint sequence of independent $`b`$-sets, §1 gives a subsequence that is jointly independent or a subsequence that itself satisfies (P4), by the same minimality argument.
