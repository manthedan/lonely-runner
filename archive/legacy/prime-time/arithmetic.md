# Removing a part below faster real scales

[Main results and proof index](README.md)

We prove [Theorem 1](README.md#1-speed-lists).

## 1. Compact cuts and joint observations

Deleting $`r`$ labels changes a miss probability and a sum of elected lengths by at most $`2r/N`$ each. The same estimate applies to a miss using the original election when the lists and this election are recomputed consistently after deletion. Indeed any change of coverage at a center where the old winner was deleted is confined to the old winning interval. We may therefore prove the claim after cuts deleting at most $`\epsilon N`$ labels, then let $`\epsilon`$ decrease to zero. The expressions in (2) change by $`O(\epsilon)`$ with an absolute constant, since the gains are in $`[0,2]`$.

By tightness we may assume that $`v/B`$ for $`H,L`$ and $`v/B_i`$ for $`W_i`$ lie in a fixed compact interval in $`(0,\infty)`$, that $`|e_v|\le K`$ there, and $`e_v\ge-K`$ on $`S`$. Use the common uniform compact quotient sample of [the joint root construction](../shared-shear/enrichment.md#2-joint-root-limits). For clarity call the real sample coordinate $`t_0`$ and the finite coordinate $`\beta`$. At scale $`B'`$ equal to $`B`$ or one of the $`B_i`$ use the raw observations

```math
s=NB'(t_0-z),\quad
x_v=v/B',\quad u_v=p^{-a_N}v,\quad a^{\mathrm{full}}=v(\beta-z),
  \qquad z\in\mathbb Q.
```

Keep the type of label as well. At the scale $`B`$ use $`H,L`$ together, and at $`B_i`$ use $`W_i`$.

Positive rational dilations $`D_r`$ multiply the compact quotient sample by $`r`$. To realize shifts in prime time use $`\theta_h`$ subtracting $`h p^{-a_N}`$ in the $`p`$ coordinate of the sample, for $`h\in\mathbb Q_p`$. In particular the tag $`u_v`$ gives

```math
a_p^{\mathrm{full}}\mapsto a_p^{\mathrm{full}}-h u_v.
```

This is the same action for all the speed scales. The quotient law is preserved.

For $`S`$ record a countable binary table $`Q`$ whose entry $`(r,c)`$ is its ordinary miss at the sample $`\theta_c D_r(t_0,\beta)`$, with

```math
r\in\mathbb Q_{>0},\qquad c\in\mathbb Q_p/p^K\mathbb Z_p.
```

The coset suffices since $`e_v\ge-K`$ on $`S`$. Indeed an ordinary root requires integrality of $`a^{\mathrm{full}}`$, unchanged by adding $`p^K u_v`$ times an integer of $`\mathbb Z_p`$ at $`p`$. The corresponding real hit test is unchanged too. Shifting the original sample by $`\theta_h`$ replaces $`c`$ by $`c+rh`$ in the table, and dilation by $`q`$ replaces $`r`$ by $`rq`$. These are compatible measurable actions. For $`U`$ record a table $`J`$ using only the rational dilations, with $`c=0`$. For each fixed $`r,h`$, the original shift changes no entry at $`r`$ in $`J`$ for large $`N`$, by $`\inf_U e_v\to+\infty`$.

Take joint subsequential limits of the root processes and the two tables, in the countable product for the tables. The [joint construction](../shared-shear/enrichment.md#2-joint-root-limits) supplies tightness and convergence of the grouped times on compact windows of each scale. No grouping between different scales is required. Joint dilation and prime-time shift invariance pass to the limit, the latter leaving $`J`$ fixed.

## 2. Reading the prime-time process

At each scale, in a limiting cluster at real coordinate $`s`$, the coordinate

```math
t=a_p^{\mathrm{full}}/u
```

is common to every root. This follows by passing $`t=p^{a_N}(\beta_p-z)`$ to the limit in bounded windows where equal-time grouping converges and the tags are bounded away from zero. Use $`t`$ for time and $`s`$ as the real mark. At each root retain $`x,u`$, its type and $`a=a_{\ne p}^{\mathrm{full}}`$. The original full mark is recovered from $`t`$ and the new marks. The raw reference bound $`ds\,\sigma(d\ell)\,da^{\mathrm{full}}`$ gives a reference bound of the required form with label measure $`|u|_p\,\sigma(d\ell)`$, since $`a_p^{\mathrm{full}}=tu`$. The actions of §1 become precisely the prime-time shifts and dilations. Even when two different real coordinates yield the same prime time, the marks retain both.

At scale $`B`$ enlarge the marks as in [Proposition 3 of the common shear theorem](../shared-shear/enrichment.md#1-the-statement-for-a-joint-limit). Thus $`Z`$ consists of all times carrying an $`H`$ root with all roots of $`H,L`$ then present, and $`Y_0`$ comprises the remaining times of $`L`$. Here the grouping is first made in the original real coordinate, then read in prime time. We claim

```math
Z\text{ is Poisson and independent of }F=(Y_0,Q).
```

Indeed on this marginal the sample translation adding $`\Delta/(NB)`$ to the real coordinate shifts the real observations by $`\Delta`$. It leaves $`Q`$ unchanged in the limit since the probability of a change at fixed $`(r,c)`$ is at most

```math
\frac{2|r\Delta|}{NB}\sum_{v\in S}v=o(1).
```

In computing this bound the transformed sample is uniform and the real translation commutes with the finite translation. Thus the table $`Q`$ is an allowed real-shift-invariant observation in Proposition 3. The tag conditions and (1) hold. This proves the claim first for the real-time processes and then in prime time by the measurable change of coordinates, which preserves the Poisson law by mapping points individually. The marginal $`Z`$ is stationary also in the real coordinate.

Let $`Y_i`$ be the prime-time process on $`W_i`$ for $`i\ge1`$. Apply the original real translation of size $`\Delta/(NB_i)`$ on the marginal for $`W_i,\ldots,W_b,H,L,S`$. At scale $`B_i`$ it adds $`\Delta`$ to $`s`$. At each of the indicated slower scales $`B'`$ the change is $`\Delta B'/B_i=o(1)`$, and the preceding bound on $`Q`$ applies with $`B_i`$ in the denominator. This proves the real translation symmetry required on $`(Y_i,\ldots,Y_b,Z,F)`$. We do not require any such symmetry for $`J`$. Thus all hypotheses of [Theorem 2](README.md#2-a-process-with-prime-time) hold and

```math
Z\ \text{is independent of }(Y_0,Y_1,\ldots,Y_b,Q,J).
\tag{16}
```

## 3. Avoidance and the length gain

At any tested scale an ordinary hit on a root has the form

```math
tu\in\mathbb Z_p,\qquad
a\in\widehat{\mathbb Z}^{(p)},\qquad |s x|\le1.
```

In the original construction these are exactly the hits at the common real time $`t_0`$. They occur in bounded windows by the cuts in §1, and all boundaries have zero raw intensity. Count one hit if any tested root of a cluster hits. The [joint convergence and second moment bound](../shared-shear/enrichment.md#2-joint-root-limits) on each of the finitely many scales therefore give convergence of the void probabilities and the mean counts of distinct hit centers, with grouping made within each scale. Use the entries $`(1,0)`$ of $`Q`$ and $`1`$ of $`J`$ for the ordinary misses on $`S,U`$.

Let $`z`$ be the mean count of ordinary hits on $`Z`$ with both types allowed, and $`z_0`$ the mean when only $`L`$ roots there are used. Put

```math
w=\Pr\big(Q_{1,0}=J_1=1,\
\text{no ordinary hit in }Y_0,Y_1,\ldots,Y_b\big).
```

By (16) and the marginal Poisson law,

```math
p_N(V)\to w e^{-z},\qquad
p_N(V\setminus H)\to w e^{-z_0}.
```

On the scale $`B`$, the processes $`Z,Y_0`$ share no real cluster times by construction. Therefore

```math
m_N(H\cup L)-m_N(L)\longrightarrow z-z_0,\qquad z\le2.
```

Indeed the mean count of distinct hit times is the sum of the longest lengths at the corresponding centers. These limiting assertions use the ordinary tests on the grouped full processes. They do not require a continuity statement for deciding the presence of an $`H`$ mark outside bounded windows.

For two finite lists $`A,D`$ write $`C(A,D)`$ for the sum over common ordinary centers of the shorter of the two longest interval lengths from the respective lists. We have

```math
C(H,S)+C(H,U)+\sum_{i=1}^b C(H,W_i)=o(1). \tag{17}
```

For the slower list $`S`$ each shorter length is at most $`\sup S/\inf H=o(1)`$ times the longer one, and $`m_N(S)\le2`$. For $`W_i`$ use $`\sup H/\inf W_i=o(1)`$ and $`m_N(H)\le2`$. For $`U`$ the valuation gap $`g=\inf_{v\in U}e_v-K`$ tends to infinity. A common center at $`v\in U`$ requires that its numerator be divisible by $`p^g`$ since the reduced denominator divides some speed of $`H`$. This costs at most $`2p^{-g}|U|/N`$ in total interval length. Omit any comparison involving an empty list.

At a center, adding other lists to the base list $`L`$ can reduce the gain of inserting $`H`$ by at most the sum of the shorter lengths in (17) there. This follows by taking maxima of the lengths, with zero for an absent center. Thus $`m_N(V)-m_N(V\setminus H)\to z-z_0`$, proving the first assertion of (2).

## 4. Retaining the original choices

On a miss by all original winners outside $`H`$, any hit on $`S,U,W_i`$ must share its center with a hit on an $`H`$ label. This event of a shared hit has probability $`o(1)`$ by (17). Every hit of $`L`$ must also have an $`H`$ hit at the same center. This latter necessary condition is a joint bounded-window grouping test at scale $`B`$. In the limit it excludes every ordinary hit of $`Y_0`$, since $`Y_0`$ has no $`H`$ root at its real times. Consequently

```math
\limsup_N p_N^{\mathrm{old}}(V\setminus H)\le w.
```

By $`z\le2`$ this proves the second bound of (2). Each subsequence admits the extractions used above, and removing the initial cuts costs $`O(\epsilon)`$. For a countable collection of faster families as in the statement first truncate it at a total cost $`O(\epsilon)`$ by the same deletion estimate, then send $`\epsilon`$ to zero.
