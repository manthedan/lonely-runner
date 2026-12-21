# The obstruction to bounded denominators

[Main results and proof index](README.md)

Take the hypotheses of [Theorem 2](README.md) and a minimal sublist $`U`$ as in [the cut argument](cut.md). Suppose that on $`U`$ the denominators $`b_v`$ fail tightness, meaning

```math
\lim_{D\to\infty}\limsup_N N^{-1}\#\{v\in U:b_v>D\}>0.
```

We show that the two parts described in [§3 of the introduction](README.md#3-polynomial-images-and-the-obstruction-at-shared-centers) must then exist. We can require every label in the parts to have a retained fraction bounded below by a common positive constant.

## 1. Partition by the largest prime power

Use $`P_v`$ as in [the proof of (11)](cut.md#2-an-empty-strip). For fixed $`Y`$, $`P_v\le Y`$ implies $`b_v\mid\operatorname{lcm}(1,\dots,\lfloor Y\rfloor)`$, so $`P_v`$ also fails tightness. Take a subsequence on which $`|U|/N`$ and all fractions

```math
N^{-1}\#\{v\in U:P_v\le Y\}
```

converge for fixed positive integers $`Y`$, and the limiting fractions tend as $`Y\to\infty`$ to $`\sigma<\lim |U|/N`$. This is possible by first retaining a positive tail at a growing threshold and then using a diagonal subsequence.

Choose integers $`Y_N\to\infty`$ sufficiently slowly that the same fractions at $`Y_N`$ and $`Y_N^2`$ both tend to $`\sigma`$. Discard $`o(N)`$ labels in the intervening strip, obtaining

```math
S=\{v\in U:P_v\le Y_N\},\qquad R=\{v\in U:P_v>Y_N^2\}.
```

The $`b_v`$ are tight on $`S`$. Indeed the fraction with $`P_v>K`$ there tends to zero as $`K`$ grows, in the double limit above, and for $`P_v\le K`$ use the same lcm bound.

As in [the cut argument](cut.md), use

```math
Q=G/\gcd\big(G,\operatorname{lcm}(1,\ldots,Y_N)\big).
```

The labels in $`S`$ are its multiples. On $`R`$ each $`q_w=Q/\gcd(Q,w)`$ exceeds $`Y_N`$, because a deficient prime power $`p^e>Y_N^2`$ loses a factor at most $`Y_N`$ under the lcm cut. Each individual prime-power failure count is $`o(N)`$ uniformly by [the proof in §3 there](cut.md#3-the-individual-errors-and-the-conclusion), so $`\delta\to0`$ in (1).

We have $`|R|\gg N`$, and hence $`\liminf d(S)>0`$ by minimality, which holds also on further subsequences. As $`d(S\cup R)\to0`$, (1) now forces $`C(S,R)`$ bounded below by a positive constant.

## 2. The part with large denominators

For every fixed $`A,d,k`$ we have

```math
\sup_f |R\cap \operatorname{image}(f)|=o(N), \tag{17}
```

where the supremum uses all polynomials and boxes of [the proposition](polynomial.md) with those constants.

Otherwise choose a violating sequence of images on a further subsequence, keeping at least $`\epsilon N`$ selected labels. Passing again to a subsequence, each of the $`k`$ side lengths is constant or tends to infinity. Freeze the constant sides to get a bounded number of layers, and take a layer with $`\gg N`$ selected labels. Let $`g`$ be the positive gcd of the coefficients on that layer. Choose $`K_N\to\infty`$ so slowly that $`K_N\delta=o(1)`$. The number of labels with $`q_w`$ divisible by some prime at most $`K_N`$ is $`o(N)`$. Thus among the selected labels on the layer some $`w`$ has a prime $`p>K_N`$ dividing $`q_w`$. Since $`g\mid w`$, this implies $`\nu_p(Q)>\nu_p(g)`$.

All but at most $`\delta N`$ selected labels meet the condition $`p^{\nu_p(Q)}\mid v`$, so their tuples are zeros modulo $`p`$ of the layer polynomial divided by $`g`$. This is a nonzero polynomial over the field with $`p`$ elements. The [zero bound](polynomial.md#2-bounding-the-extra-factor) gives a proportion at most $`d(1/p+1/L_{\min})=o(1)`$, with $`L_{\min}`$ the shortest remaining side. A layer giving $`\gg N`$ labels has at least one remaining side. The volume bound then gives only $`o(N)`$ labels, proving (17).

## 3. A bounded-denominator part with the same sparsity

Fix $`\lambda>0`$ such that $`C(S,R)>8\lambda`$ eventually. By tightness on $`S`$ discard at most $`\lambda N`$ labels there to impose $`b_v\le D`$ for a fixed $`D`$. Also, for a sufficiently small fixed $`a>0`$ at most $`\lambda N`$ labels in $`U`$ have $`\alpha_v<a`$ eventually. Otherwise on some subsequence at least $`\lambda N`$ labels with uniformly vanishing fractions could be deleted, contradicting minimality. Discard those with $`\alpha_v<a`$ on both sides. Call the resulting sides $`S',R_0`$. The loss in overlap is at most $`4\lambda`$, so $`C(S',R_0)>4\lambda`$.

At each shared center choose the label in $`S'`$ of maximum length there. Charge to this label the smaller of the two maximum lengths, using the other maximum in $`R_0`$. Write $`c_v`$ for the total charge on $`v`$. Each $`c_v\le2/N`$. Set

```math
S_0=\{v\in S': c_v\ge\lambda/N\}.
```

Then $`C(S_0,R_0)>3\lambda`$, ensuring both sizes are $`\gg N`$. For every $`f`$ as in (17),

```math
\frac{\lambda}{N}|S_0\cap\operatorname{image}(f)|
  \le C(S_0\cap\operatorname{image}(f),R_0)=o(1),
```

uniformly by (12) since $`\min_{R_0}q_w>Y_N`$. The other part $`R_0`$ already has (17). This proves all three assertions.
