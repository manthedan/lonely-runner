# Two shift estimates

[Main results and proof index](README.md)

## 1. High labels

Use the [count setup](README.md#1-counts-and-profiles) on any cylinder rectangle. Fix a prime $`p\ge3`$ with $`p\nmid m`$, and an integer $`g=g_N\ge1`$. Call a sparse label high if $`p^g\mid w`$, low otherwise. At finite $`N`$ let $`P`$ average over shifts

```math
t\mapsto t+s m/p^g,\qquad 0\le s<p^g.
```

On the functions we average, integer translation by $`m`$ acts trivially. Thus $`P`$ is a projection to invariant functions and is self-adjoint in the time integral. Allow $`g`$ to vary arbitrarily.

For a sparse count on high labels and for a pair count where both positions are high, respectively,

```math
P X\ge(1-1/p)X,\qquad
P Y\ge(1-2/p)Y. \tag{4}
```

For each original winning hit, the translated numerator $`n+s m w/p^g`$ preserves its error and all divisibilities relevant to the election away from $`p`$. Indeed a competitor $`w'`$ can give that center exactly when $`w/\gcd(w,w')`$ divides the numerator. At $`p`$ the valuation can increase only on a fraction at most $`1/p`$ of the shifts. If $`\nu_p(n)<\nu_p(w)-g`$ it cannot increase at all, and otherwise an increase requires one prescribed residue of $`s`$ modulo $`p`$. Translation preserves distinctness of centers. Summing these bounds gives (4).

## 2. Two high labels and a unit after normalization

Assume $`g=e_{N,p}+1`$, both sparse positions high and the progression cylinder restricted by $`u_p=0`$. Then

```math
|\Delta(A,B,C)|\ll p^{-c},\qquad c=1/(32(d+1)^2). \tag{5}
```

All constants here and below are uniform in the cylinders. Write $`T^*`$ for the unselected count on the progression cylinder with the original conditions on the vertical interval and numerator.

For such progression labels $`v=p^{g-1}v'`$ with $`v'`$ a unit at $`p`$. Hence at finite size

```math
P T = T_p/p, \tag{6}
```

where $`T_p`$ uses the same horizontal bits and cylinder in the presentation with **all** speeds and offsets multiplied by $`p`$, with error interval $`pJ`$ and the same condition $`m\mid n`$. Indeed for a shifted hit at $`v`$ with integer $`n`$ the new numerator is $`n'=p n-s m v'`$. It is divisible by $`m`$. Conversely any such $`n'`$ arises for exactly one residue $`s\bmod p`$, and hence for $`p^{g-1}`$ shifts. This gives (6), including multiplicities.

In the limiting law,

```math
(1-2/p)\mathbb E[YT]
  \le \mathbb E[Y T_p]/p. \tag{7}
```

For clarity, at finite size truncate $`T`$ by its minimum with a fixed integer $`B_0`$. By (4) we can replace $`Y`$ on the left by $`P Y`$ while removing the factor $`1-2/p`$. Move $`P`$ to the truncated count. The result is bounded above by $`\min(B_0,T_p/p)`$ by (6). Both resulting products pass to the joint limit, since $`Y`$ is uniformly integrable by [the conditional moments](../slope-colors/README.md#1-statement). Increase $`B_0`$ to infinity. This argument avoids a passage with uncapped products at finite size.

The multiplied presentation still satisfies all the hypotheses at fixed $`p`$. Its selected mean is $`p\,\mathbb E T`$ by (6) and uniform integrability. By [the broad interval bound](broad.md#1-statement) with scale $`p`$, the right side of (7) differs from $`m_1m_2\mathbb E T`$ by $`O(p^{-c})`$. Apply the resulting upper bound also to $`T^*-T`$. The unselected count has exact product mean against $`Y`$ in the limiting law, giving the lower bound and (5).

## 3. One high label and one low label

Suppose the progression cylinder uses only labels divisible by $`p^g`$ and that the sparse positions are high and low in either order. We use this for $`g=e_{N,p}+1`$ with $`u_p=1`$, and for $`g=f_{N,p}`$ in [the lower tests](README.md#2-the-restriction) regardless of $`u_p`$. If $`f_{N,p}=0`$, the opposite-bit case is empty for that $`N`$. We claim

```math
|\Delta(A,B,C)|\ll p^{-1/2}\theta(C). \tag{8}
```

Write $`H,L`$ for the high and low counts, with limiting means $`m_H,m_L`$. Since the sublists are disjoint and retain one election, $`Y=H L`$. Let $`L'`$ count hits at speeds $`p w`$ on the low list with the original numerator masks at $`w`$, using the scaled intervals $`p I_w`$. Its limiting mean and conditional variance given the ordinary data are $`p m_L`$ by [the conditional moments](../slope-colors/README.md#1-statement) with a fixed dilation. For every nonnegative invariant multiplier $`G`$ at finite size we have [the one-digit bound](../pair-sparse/shifts.md#1-labels-of-lower-valuation)

```math
\mathbb E[G L]\le p^{-1}\mathbb E[G(L+L')].
\tag{9}
```

Indeed at $`w=p^h z`$ with $`p\nmid z`$, $`h<g`$, use only the shifts $`s m/p^{h+1}`$, $`0\le s<p`$, in the integral for this label. The zero digit gives its term of $`L`$. At a nonzero digit the new numerator $`p n-s m z`$ at $`p w`$ preserves all election tests away from $`p`$ and is a unit at $`p`$. Its residue determines the digit, so that together these terms are bounded by the contribution to $`L'`$.

The counts $`T,T^*`$ are invariant under all the shifts since $`p^g\mid v`$ and the numerator changes by a multiple of $`m`$. Put

```math
V=1_{\{T^*\le B_0\}},\qquad T_0=VT,\qquad B=VT^*
```

at a fixed integer cutoff $`B_0`$. By (4) and (9),

```math
\begin{aligned}
  (1-1/p)\mathbb E[H L T_0]
  &\le p^{-1}\mathbb E[(P H)(L+L')T_0]\\
  &\le m_L \mathbb E[H T_0]+
    \frac1p \sqrt{\mathbb E[H^2 B]}\,
    \left(\sqrt{\mathbb E[L^2 B]}
    +\sqrt{\mathbb E[(L'-p m_L)^2 B]}\right).
\end{aligned}
```

Here $`m_L`$ may already be taken to be the limiting number. We used invariance to omit $`P`$ in the main term and Jensen to bound $`\mathbb E[(PH)^2 B]`$ by $`\mathbb E[H^2 B]`$.

Now pass to the limiting law. The displayed products with bounded weights and no $`P`$ pass by uniform integrability of the sparse squares. There $`B`$ is ordinary, so the three expressions under square roots are respectively $`O(\mathbb E B)`$, $`O(\mathbb E B)`$ and $`p m_L\mathbb E B`$. The main term is $`m_Lm_H\mathbb E T_0`$ by [the first moment given one line](../free-colors/README.md#1-substitution-lemma). Indeed the cutoff is ordinary and each selected column uses only its own line. Sum over columns on countable charts. Thus the upper error is $`O(p^{-1/2}\mathbb E T^*)`$, uniformly in the cutoff. Increase $`B_0`$ to infinity, and apply the same argument to the complementary selection in $`T^*`$. As in §2 this gives both bounds. Since $`\mathbb E T^*\ll\theta(C)`$, it proves (8).
