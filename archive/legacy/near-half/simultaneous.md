# Keeping the speed and divisor conditions together

[Main results and proof index](README.md)

Continue with the assumptions and notation of [the divisor proposition](divisor.md). Suppose at most $`.53N`$ labels exceed $`B=B_N>0`$. Let $`R_N\to\infty`$ arbitrarily slowly.

## 1. The speed cutoff

The list $`V\cap[1,R_N B]`$ still almost covers. This follows from the [marked mass argument](../scale-mass/README.md#6-one-scale-must-carry-a-majority). Apply [the pruning lemma](../scale-mass/README.md#2-reduction-to-large-reduced-ratios) at the original scale to achieve

```math
\#\{(v,w):H(v,w)\le AN\}=o_A(N^2)
```

for all fixed $`A`$. Let $`j\to\infty`$ slowly enough that $`j^j\le R_N`$. Of the $`j`$ bands $`(j^k B,j^{k+1}B]`$, $`0\le k<j`$, delete a least populated one. This costs $`o(1)`$ in covered length. Call the labels below the band slow and those above it fast. Within each list retain the least speed at each rational center. The two unions are unchanged.

Suppose the slow list has uncovered length tending to $`P>0`$ along a subsequence. Take limits $`m_s,m_f`$ of the two retained masses on a further subsequence. Then

```math
m_s+m_f\le2,\qquad m_f\le1.06,\qquad
P\ge G(m_s),\qquad m_f\ge1+P/2.
```

The last two inequalities use [the uncovered length estimates (10) and (11)](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion), first on the whole circle and then on the set missed by the slow labels. The product of the maximum fast interval length with the number of boundary points there is at most $`4/j`$ by the separation.

Writing $`m_f=1+u`$ gives $`0<u\le .06`$, hence

```math
2u\ge G(1-u)=1/2-\log(3/2)+u\log(3/2)+u^2/2.
```

This is impossible on the stated range by [the numerical comparison](../scale-mass/README.md#6-one-scale-must-carry-a-majority). The slow list therefore almost covers, proving the speed cutoff by inclusion.

## 2. All divisors

Set

```math
\mathcal G=\{g\in\mathbb N:\#\{v\in V:g\nmid v\}\le.50023N\},
  \qquad Q=\operatorname{lcm}_{g\in\mathcal G}g.
```

This is a finite family for large $`N`$ since $`|V|\ge(3/4-o(1))N`$ by [the retained mass bound](../scale-mass/README.md#6-one-scale-must-carry-a-majority). In particular each $`g`$ divides at least one label.

Apply [the prime ordering argument](../tight-divisor/strength.md#2-arbitrarily-many-divisors) after the speed cutoff of §1, with the following change. In the initial cuts for individual prime powers $`p^{\nu_p(Q)}`$, use [the divisor proposition](divisor.md) above with the admissible relaxation $`k!`$ chosen there. These powers belong to $`\mathcal G`$. At most $`.50023N`$ of the current labels fail each such condition before relaxation. All subsequent prefix cuts in the cited argument have at most $`4N/9`$ failures, so the original single divisor argument applies to them as well. The number of cuts is bounded, the progressions hypothesis is inherited by each sublist, and the level selection from the prime ordering is simultaneous on all sublists. Thus for every admissible $`L_N`$ we obtain

```math
p_N(\{v\in V:v\le R_N B,\quad (Q:L_N)\mid v\})\to0. \tag{1}
```

This holds also with $`Q`$ formed from any subfamily of $`\mathcal G`$.

In particular if $`g\in\mathcal G`$ has least prime factor tending to infinity, the exact multiples of $`g`$ still almost cover. Use the single divisor proposition with factorials increasing sufficiently slowly to stay coprime to $`g`$. Hence these multiples number at least $`(3/4-o(1))N`$.

## 3. Bounded ratios

Fix $`0<\epsilon<1/4`$ and take $`m=\lceil(3/4-\epsilon)N\rceil`$. Put

```math
B_{\min}=\text{the }(|V|-\lfloor .53N\rfloor)\text{-th smallest speed},
  \qquad B_*=\text{the }m\text{-th smallest speed}.
```

Let $`g_*`$ be the largest integer dividing at least $`m`$ speeds. Both ranks exist for all large $`N`$, and $`g_*\mid Q`$. Then

```math
B_*/B_{\min}=O_\epsilon(1),\qquad Q/g_*=O_\epsilon(1). \tag{2}
```

In fact, if the larger ratio diverges on a subsequence, take $`R_N=L_N=k_N!`$ growing to infinity more slowly than that ratio. The output of (1) with $`B=B_{\min}`$ still almost covers and satisfies the progression hypothesis, so has at least $`(3/4-o(1))N\ge m`$ speeds. Thus $`B_*\le L_N B_{\min}`$ and $`Q:L_N\le g_*`$. Both ratios are at most $`L_N`$, a contradiction. The bounds are uniform in the limiting sense over sequences, since otherwise one could select a single sequence with the larger ratio unbounded, uncovered length tending to zero and the progression hypothesis holding for every fixed length factor by diagonalization.

Finally $`B_{\min}/Q\le N^{C_0}`$ for some absolute $`C_0`$ for large $`N`$. The first [polynomial-height theorem](../polynomial-height/README.md) at fixed tolerance gives a sublist of more than $`.51N`$ labels with maximum divided by common gcd at most $`N^{C_0}`$. Its gcd is in $`\mathcal G`$, and its maximum is at least $`B_{\min}`$. This gives the claim and proves that (1) with $`B=B_{\min}`$, $`R_N=\log N`$ and an admissible $`L_N=N^{o(1)}`$ produces a polynomial-height almost cover after division by a common factor.
