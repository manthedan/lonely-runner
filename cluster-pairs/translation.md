# Translations in one prime coordinate

[Main results and proof index](README.md)

Use the process of [the preceding chapter](process.md), with the enlarged labels. At each prime $`p`$, we show that the density of $`\Delta`$ is invariant under translations of the two finite coordinates along a primitive line over $`\mathbb Q_p`$. The direction may depend measurably on the two labels. Here a direction is called primitive when represented by two elements of $`\mathbb Z_p`$ at least one of which is a unit.

## 1. Bounded differences of valuations

First note that $`\mu`$ itself is invariant under translation of the finite coordinate at any one prime. Fix $`b\in\mathbb Q_p`$, extended by zero at the other primes. It suffices to prove this for the projection to one root label. We will give that proof in §2 for arbitrary valuations.

For pairs use [the quantile alternatives](process.md#3-valuation-labels). On the first alternative fix $`\alpha`$ and two finite values $`e,e'`$ of the differences. At finite $`N`$ add $`p^{-m_{\alpha,p}} b`$ to the finite input in (3). This preserves the law and changes the root marks in the two indicated classes by

```math
(a_p,a'_p)\mapsto
(a_p+p^e u_p b,\ a'_p+p^{e'}u'_p b).
```

The change on the sublist of the two classes is a fixed continuous transformation with continuous inverse on that part of the marked space, preserving compact support. Restriction to those classes is a clopen label test. This equality in law therefore passes to the limiting process restricted to them, including its ordered pair measure off equal times. This gives invariance under a line with primitive direction after dividing out $`p^{\min(e,e')}`$.

## 2. Widely separated valuations

In the second alternative we prove invariance of the pair measure under $`a_p\mapsto a_p+b`$, leaving the second finite coordinate fixed. Use relatively compact product windows $`A,B`$ for the two roots in disjoint bounded time intervals, with the continuity cuts and compact open finite tests of [the process construction](process.md#2-finite-tests-and-convergence). Write $`A+b`$ for the window translated in the first root's $`p`$ coordinate. We prove

```math
\mathbb E Y(A)Y(B)=\mathbb E Y(A+b)Y(B). \tag{5}
```

Temporarily take finite label cuts guaranteeing

```math
\nu_p(w)-\nu_p(v)\ge L
```

for every speed $`v`$ tested in $`A`$ and $`w`$ in $`B`$, at finite $`N`$. Choose $`L`$ large enough that $`p^L b\mathbb Z_p`$ acts by translations preserving the second finite test. We may assume $`b\ne0`$.

For each $`v`$ separately, translate the input of (3) by $`b/v`$ in the finite coordinate alone. The translated representative need not be in a fundamental domain since simultaneous rational translation reindexes all the centers. This change preserves the law and time coordinates, translates the finite mark of $`v`$ exactly by $`b`$, and leaves the whole count in $`B`$ unchanged. One must justify using these different transformations for different labels even if a cluster contains many roots.

First restrict $`A`$ so that $`\nu_p(a_p+b)\le h`$ for a fixed positive integer $`h`$. Choose an integer $`d\ge0`$ such that every tested finite coordinate in $`A+b`$ has $`p`$-valuation at least $`-d`$. Consider any root at $`v`$ in $`A`$ and the change of input just described. At the same time, if a root of speed $`v'`$ belongs after the change to $`A+b`$, its new finite coordinate at $`p`$ equals

```math
(v'/v)(a_p+b).
```

Consequently $`\nu_p(v'/v)\ge-d-h`$. Its old finite coordinate there had valuation at least $`-d-h+\min(0,\nu_p(b))`$.
All other coordinates are unchanged. Thus one fixed relatively compact product window $`A^*`$ contains $`A`$ and contains every old root at that time which lands in $`A+b`$ by this translation. It suffices to enlarge the $`p`$ coordinate to the ball given by the valuation bound, leaving the time, label and other finite tests unchanged.

Let $`C_M(D;E)`$ count roots in $`D`$ only at times with at most $`M`$ roots in $`E`$, for $`D\subseteq E`$. Use subscripts $`N`$ for the finite processes. We obtain for every fixed $`M,T`$

```math
\begin{aligned}
  \mathbb E C_{M,N}(A;A^*)\min(Y_N(B),T)
    \le
    \mathbb E C_{M,N}(A+b;A+b)\min(Y_N(B),T).
\end{aligned}
```

Indeed apply the translation for each $`v`$ to the part of the left side indexed by $`v`$. A term eligible there gives a translated term of the same speed on the right, by the choice of $`A^*`$. The second factor has the same value. Summing these integrated inequalities uses only measure preservation for each speed separately.

Both expectations converge by [bounded scores at each time](process.md#2-finite-tests-and-convergence). In the limiting process take $`M,T\to\infty`$ by monotone convergence, since all the compact windows are locally finite. Remove the cutoff $`h`$ by the same argument. The omitted point $`a_p+b=0`$ is null by (4). This gives $`\le`$ in (5), and applying the same proof to $`-b`$ gives equality. With the second factor absent this reasoning gives the stated translation invariance of $`\mu`$ on all labels.

For the required restrictions of the ordered pair measure, use first the clopen cuts $`e_{\alpha,p}\le-L`$ and $`e'_{\alpha,p}\ge0`$, then let $`L\to\infty`$. Similarly take $`e_{\alpha,p}\le0`$ and $`e'_{\alpha,p}\ge L`$ and pass to the limit. These cover the second alternative in the displayed order. Reversing the roles covers its other ordering.

## 3. Invariance of the density

The identities for $`\rho_{2,Y}`$ extend to arbitrary Borel tests off equal times by the generating windows, and the same invariances hold for $`\mu^{\otimes2}`$ by the one-root assertion and disintegration over labels. For each pair of labels and each prime take the first applicable case in a countable enumeration, using any default primitive direction on the null exceptional set. These are measurable choices. They preserve $`\mu_0^{\otimes2}`$.

Write the density of $`\Delta`$ relative to $`\mu_0^{\otimes2}`$ as

```math
h_{\ell,\ell'}(s'-s,a,a')\in[0,1]
```

by simultaneous real translation invariance. For almost every label pair, this function is invariant under the chosen primitive lines in the prime coordinates. More precisely the assertion holds almost everywhere for each translation in a fixed countable dense subgroup, simultaneously for all primes. This suffices for full translation invariance as an equivalence class, by continuity of translations on locally integrable functions. The same reasoning justifies the use of the real difference above. Rational dilation invariance also gives

```math
h_{\ell,\ell'}(qy,qa,qa')=h_{\ell,\ell'}(y,a,a')
  \qquad(q\in\mathbb Q_{>0}) \tag{6}
```

almost everywhere. The product reference measure is preserved by this dilation acting on both roots, so there is no extra factor in (6).
