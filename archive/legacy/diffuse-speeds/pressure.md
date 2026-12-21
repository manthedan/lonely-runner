# The last speed range

[Main results and proof index](README.md)

We prove [Theorem B](README.md#3-the-general-condition). Suppose that $`V`$ almost covers, satisfies (1), and $`S\subseteq V`$ satisfies (3) and (5). Throughout this chapter the selected intervals use the original winners in $`V`$.

## 1. Choosing the speed range before conditioning

By [the reduction to large reduced ratios](../scale-mass/README.md#2-reduction-to-large-reduced-ratios), there is $`U\subseteq V`$ satisfying (6) with $`M_V(V\setminus U)=o(1)`$. The selected intervals from $`U`$ still miss a set of measure $`o(1)`$. Also $`M_V(U)\ge3/2-o(1)`$ by [the speed-scale theorem](../scale-mass/README.md#6-one-scale-must-carry-a-majority).

Start on any subsequence and pass to further subsequences as needed. Choose $`B`$ a weighted median of the speeds in $`U`$ with weights $`2\omega_v/N`$. Both sides strictly away from the median have mass at most one. We can choose $`R=R_N\to\infty`$ so that the ranges

```math
v<B/R^2,\qquad B/R\le v\le BR,\qquad v>BR^2
```

omit $`o(N)`$ labels of $`U`$, the middle one contains $`o(N)`$ labels of $`S`$, and the middle range is tight in the sense that

```math
\lim_{C\to\infty}\limsup_N
  \frac1N\#\{v\in U:\ B/R\le v\le BR,\ v/B\notin[1/C,C]\}=0. \tag{27}
```

Indeed take a subsequence with limits $`a_i`$ of the normalized label counts in $`[B/i,iB]`$ for every fixed integer $`i\ge2`$. These limits increase to some $`a\le1`$. For fixed $`i`$, the two intervening bands have upper limiting count fraction at most $`a_{i^2}-a_i`$. The number of $`S`$ labels in $`[B/i,iB]`$ is $`o_i(N)`$ by (3). Let $`R`$ tend to infinity through integers sufficiently slowly so that these estimates hold with errors tending to zero, and the middle count fraction tends to $`a`$. This proves (27).

Discard the omitted labels and the $`S`$ labels in the middle range. The cost is $`o(1)`$ in winning mass. Denote the three remaining lists by $`U_-,H,U_+`$ in increasing order of speed. In particular $`H\cap S=\varnothing`$. Pass to limits of their masses and of the missed probabilities after each part. Write $`m=\lim M_V(H)`$.

We recall the consequence of [the span estimate, Theorem 3](../scale-mass/README.md#5-a-lower-bound-on-the-uncovered-portion) for any of these three lists. If the previous lists miss a set of limiting measure $`p>0`$ and the next one leaves only $`o(1)`$ of that set uncovered, its mass in the limit must be at least $`1+p/2`$. The boundary hypothesis there holds because with previous maximum speed $`w`$ there are at most $`2Nw`$ boundary points and the next speeds are at least $`Rw`$. With no previous speeds take the whole circle.

The slow part $`U_-`$ has limiting mass at most one, so it misses a set of limiting measure $`p>0`$. After $`U_-`$ and $`H`$ the limiting miss measure must be zero, because $`U_+`$ also has limiting mass at most one. Thus $`H`$ covers almost all of the set missed by $`U_-`$. In particular $`m\ge1+p/2`$.

## 2. Comparing the two miss sets

Write $`S_0=U_-\cap S`$ and $`W_0=U_-\setminus S`$. Pass to limits

```math
m_0=\lim M_V(W_0)\le1,\qquad p_0=\lim e^{-m(S_0)}\ge e^{-2}.
```

Let $`F`$ be the set of times with $`F_{S_0}=1`$ and no selected hit of $`W_0`$. Here the first condition uses the ordinary miss of $`S_0`$, including every numerator of each label.

This set is contained in the set missed by the selected intervals of $`U_-`$. The difference has measure $`o(1)`$. Indeed, any ordinary hit by $`s\in S_0`$ gives a hit by the original winner $`v\le s`$ at its center. If $`v\in U`$, this speed is in $`U_-`$ and its winning interval has been selected. Otherwise its contribution is covered by the discarded intervals of mass $`M_V(V\setminus U)=o(1)`$. This proves

```math
|F|\to p>0.
```

In particular $`H`$ covers all but $`o(1)`$ of $`F`$. Also $`F`$ has at most $`2N B/R^2`$ boundary points.

By [(11)–(12)](void.md#2-the-void-probability), applied to the diffuse list $`S_0`$ and the selected winner count of $`W_0`$,

```math
p_0(1-m_0)\le p\le p_0. \tag{28}
```

Indeed the portion of the ordinary miss set of $`S_0`$ covered by $`W_0`$ is at most the integral of its selected count there. The independent proof of $`p>0`$ was useful in case $`m_0=1`$.

## 3. Charging spans conditional on the miss

We improve the lower bound on $`m`$ to

```math
m\ge1+\frac{p}{2p_0}. \tag{29}
```

Index all selected centers of $`H`$ by $`i`$, with center $`c_i`$ and length $`\ell_i=2/(Nv)`$ for label $`v`$. For any $`0\le b\le m`$ choose $`b_N\in[0,M_V(H)]`$ tending to $`b`$. Choose a common clipping threshold $`L`$ giving

```math
a_i=\min(\ell_i,L),\qquad\sum_i a_i=b_N,\qquad z_i=(\ell_i-a_i)/2.
```

For $`1\le s\le T\le2`$ expand all intervals to lengths $`s\ell_i`$, with $`T>1`$ fixed. We give the span argument here to specify where we use the condition on $`F`$.

Let $`D_N(s)`$ measure the uncovered part of $`F`$. It is nonincreasing and Lipschitz with constant at most two, and $`D_N(1)=o(1)`$. If $`\mathbb E_s`$ denotes uniform averaging on $`[1,T]`$, integration by parts gives

```math
\mathbb E_s[|F|-D_N(s)+sD_N'(s)]\longrightarrow p.
```

For almost every $`s`$ the expression inside the average is, up to $`o(1)`$, the total length in $`F`$ of the spans between consecutive centers whose intervals overlap, after removing contained intervals. To see this, work on a periodic lift. The remaining intervals have left endpoints, centers and right endpoints in the same order. On a span with a gap the two covered end segments have lengths $`s\ell_i/2,s\ell_j/2`$. The derivative of the gap length in $`F`$ counts each moving endpoint in $`F`$ with velocity $`-\ell_i/2`$ or $`-\ell_j/2`$. Thus the end segments cancel their derivative contributions except where they meet the boundary of $`F`$. Those segments have disjoint interiors, so the total error is $`O(\max_i\ell_i\,\#\partial F)=O(1/R)`$. Changes of endpoint order and boundary crossings involve only finitely many exceptional $`s`$ at each $`N`$. Spans with overlap have no gaps and are entirely covered.

On an overlapping span from $`c_i`$ to $`c_j`$ with forward displacement $`x`$, noncontainment gives

```math
s|\ell_i-\ell_j|/2\le x\le s(\ell_i+\ell_j)/2. \tag{30}
```

Charge the parts of $`F`$ within distances $`sz_i,sz_j`$ of the corresponding ends to the intervals of lengths $`2sz_i,2sz_j`$ about the centers. Each side of a center is charged at most once. By [(9)](void.md#1-three-estimates), since $`H`$ is separated from $`U_-`$, their total charge is bounded by

```math
|F|s(M_V(H)-b_N)+o(1).
```

The length of any remaining portion is at most the integral of $`F_{S_0}(t)`$ over

```math
c_i+sz_i\le t\le c_j-sz_j \tag{31}
```

on the indicated lift. Sum this charge over all ordered pairs of distinct selected centers satisfying (30), ignoring the requirement of consecutiveness. Equal-speed centers cannot satisfy (30) for large $`N`$.

## 4. The pair charge

Fix $`C>1`$. First take labels $`v,w`$ both in $`[B/C,BC]`$. For a given pair of such labels use signed coordinates

```math
e_1=Nv(t-c_i),\qquad e_2=Nw(t-c_j).
```

Conditions (30) and (31) define a polygon in these coordinates, with $`x=e_1/(Nv)-e_2/(Nw)`$. The polygon lies in a fixed box $`[-K_C,K_C]^2`$, since $`0\le t-c_i,c_j-t\le s(\ell_i+\ell_j)/2`$. Distinct winners ensure that when a hit occurs these conditions recover the indicated directed span.

Apply (7) with the observed labels in $`H`$ and missed list $`S_0`$. Conditions (3) and (5) pass to sublists, and (6) holds on $`U`$. To apply the rectangle estimate, cover each polygon from outside by boxes of a mesh $`\epsilon`$ in a fixed larger square. The excess area per pair is $`O_C(\epsilon)`$ since the number of sides and their lengths are bounded. For each mesh box use the family of label pairs for which it occurs. There are only finitely many boxes at fixed $`C,\epsilon`$. The resulting upper bound is $`e^{-m(S_0)}/N^2`$ times the sum of polygon areas weighted by $`\omega_v\omega_w`$, plus $`O_C(\epsilon)+o_{C,\epsilon}(1)`$. It holds uniformly in $`s\in[1,T]`$, since the pair families in (7) can vary arbitrarily with $`N`$.

The area for labels $`v,w`$ is

```math
\begin{aligned}
  &N^2vw\int_{s|\ell_i-\ell_j|/2}^{s(\ell_i+\ell_j)/2}
    (x-s(z_i+z_j))_+\,dx\\
  &\qquad=N^2vw\,s^2 a_i a_j/2.
\end{aligned}
```

The change of variables uses $`x`$ and $`t-c_i`$. For the identity, the shifted upper endpoint is $`s(a_i+a_j)/2`$, and the positive part of the shifted lower endpoint is $`s|a_i-a_j|/2`$ by the common clipping rule. Since there are $`v\omega_v`$ selected centers at a label $`v\in H`$, the charge for the bounded speed ratios is at most

```math
e^{-m(S_0)}s^2b_N^2/2+O_C(\epsilon)+o_{C,\epsilon}(1). \tag{32}
```

For the pairs outside this compact range drop $`F_{S_0}`$ and average in $`s`$. Each such ordered label pair costs $`O_T(1/N^2)`$ uniformly in the speed ratio. In fact put $`A_*=\max(\ell_i,\ell_j)`$ and $`h=\min(\ell_i,\ell_j)`$. The averaged charge at a given displacement is at most $`O_T(h)`$ and vanishes outside $`0<x\le T A_*`$. This is immediate if $`h\ge A_*/2`$. Otherwise (30) restricts $`s`$ to

```math
2x/(A_*+h)\le s\le2x/(A_*-h)
```

of length $`O(h/A_*)`$ on the support, and the charge is at most $`T A_*`$. There are at most $`T A_*vw`$ pairs of centers in this displacement range by the nonzero mesh count, so the claim follows from $`A_*hvw=4/N^2`$. By (27) the number of such label pairs divided by $`N^2`$ has upper limit tending to zero as $`C\to\infty`$.

In the averaged span bound take $`N\to\infty`$, $`\epsilon\downarrow0`$ and $`C\to\infty`$ in that order. By (32) we get

```math
p\le\mathbb E_s[p s(m-b)+p_0 s^2b^2/2].
```

Take $`T\downarrow1`$, then $`b=p/p_0\le1\le m`$. This yields (29).

## 5. Conclusion

The winning mass outside $`S`$ includes those of $`H`$ and $`W_0`$. By (28) and (29), on the chosen subsequence

```math
\liminf_N M_V(V\setminus S)
  \ge m_0+1+\frac{p}{2p_0}
  \ge \frac32+\frac{m_0}2.
```

Any further mass of speeds outside $`S`$ in $`U_+`$ can also be added to the lower bound. The initial subsequence was arbitrary, proving the first conclusion in (2). The second follows from $`M_V(V\setminus S)\le2(N-|S|)/N`$.
