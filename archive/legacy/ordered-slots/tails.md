# Prime powers on a sparse graph

[Main results and proof index](README.md)

We sharpen the [common-divisor estimate](../sparse-height/orthogonal.md) by measuring the probabilities of the divisor events on the edges themselves.

Use the notation and hypotheses there for lists of primitive vectors $`(A_i,B_i),(V_j,Q_j)`$ of polynomial height, in two alphabets of dimensions $`r,s\ge2`$ with $`r+s=7`$. The graph has density at least $`N^{-t}`$ for fixed $`t>0`$. Use the rectangle hypothesis with $`\kappa=1/13`$. Thus edge probability on any rectangle of relative product size $`w`$ is at most $`w^{1-\kappa}`$. Use degree $`D=\lceil N^{1.1t}\rceil`$ and suppose each nonzero rational bihomogeneous equation of bidegree $`(D,D)`$ has probability at most $`N^{-3t}`$ on its list, on either side.

**Claim.** For every fixed $`\epsilon>0`$, on at least half of the edges the common divisor

```math
g_{ij}=\gcd(A_i\cdot V_j,B_i\cdot Q_j)
```

is a product of an integer at most $`N^\epsilon`$ and a member of one list of $`N^{o(1)}`$ positive integers. Both dot products are required nonzero on edges. The [content extension](../sparse-height/orthogonal.md) therefore applies with the same loss.

## 1. Rare events

As before write $`\mathcal A_q`$ for the event that both dot products are divisible by the prime power $`q=p^a`$, and $`\mathcal A'_q`$ for this event with both products nonzero. Write $`W'_q`$ for the product probability of the latter and $`\omega_q`$ for the edge probability of either. Restrict to $`q\le N^{C_0}`$, where the fixed exponent $`C_0`$ bounds every nonzero dot product. In particular

```math
\sum_q (W'_q+\omega_q)\log p\le 2C_0\log N. \tag{1}
```

We will use the following form of [the small neighborhood calculation](../sparse-height/orthogonal.md#4-very-small-neighborhood-probabilities). For each $`q`$ choose any subevent $`\mathcal B_q`$ of $`\mathcal A'_q`$ having fraction below $`N^{-2.1t}`$ among the columns at **each** row, measured against the whole column list. Then

```math
\sum_q\mathbb P_{\mathrm{edges}}(\mathcal B_q)\log p
  \ll N^{-0.05t}\log N. \tag{2}
```

Indeed with $`K=\lfloor N^{2.1t}/2\rfloor`$ sampled columns the cited integral-ideal construction gives a nonzero polynomial of bidegree $`(D',D')`$, $`D'=O(\sqrt K)<D`$, of height $`N^{O(D')}`$. At every row all powers detected by the selected subevents divide the value. Nonzero values allow total log cost $`O(D'\log N)`$ per row, counting each power once with cost $`\log p`$. At zero values this costs $`O(K\log N)`$ since the subevents require nonzero dot products, and their fraction is at most $`N^{-3t}`$ by padding the degree. The expected cost per row is therefore $`O(D'\log N)`$. Detection probability of the chosen subevent at a row is at least $`K/2`$ times its one-draw probability. Divide by $`K/2`$ and then by the edge density to get (2). The same holds with sides exchanged.

All powers with $`\omega_q<N^{-6t}`$ together contribute $`o(\log N)`$ to the edge sum in (1). First, when $`W'_q\ge N^{-5.5t}`$ this follows from $`\omega_q\le N^{-0.5t}W'_q`$. Otherwise remove hits where at least one endpoint has a fraction below $`N^{-2.1t}`$ of restricted hits, using (2) in both directions. For the others both endpoints are in classes of relative sizes at most $`N^{2.1t}W'_q`$ each. Their edge probability is bounded by

```math
N^{5.2t}(W'_q)^2\le N^{-0.3t}W'_q,
```

which proves the assertion.

## 2. A rectangle for each power

Consider $`N^{-6t}\le\omega=\omega_q<\xi_0`$, where $`\xi_0`$ is a sufficiently small fixed positive constant. All proportions below are relative to the whole lists. On a rectangle of size $`u`$ by $`v`$ let $`w`$ be its product mass of hits of $`\mathcal A_q`$, allowing zeros. Then

```math
\mathbb P_{\mathrm{edges}}(\text{rectangle and }\mathcal A_q)
  \ll w^{7/13}(uv)^{5/13}. \tag{3}
```

In fact apply the [nested span covers](../sparse-height/orthogonal.md#1-density-and-covers) on the two restricted lists. In the increment at sample size $`m`$ there are $`O(m^5)`$ rectangles of expected total mass $`O(\min(w,uv/m))`$. By concavity and the rectangle hypothesis their expected edge mass is at most

```math
O(m^{5/13}\min(w,uv/m)^{12/13}).
```

Sum over dyadic $`m`$, splitting at $`uv/w`$, to obtain (3). The zero cases are immediate.

Write $`f`$ for the largest row hit fraction into the indicated column class, and $`g`$ for the largest column hit fraction into the row class, using their entire opposite lists as denominators. We can find a rectangle capturing at least $`c\omega`$ edge mass of hits, for an absolute constant $`c>0`$, with

```math
w/u\ge\omega^{0.001} f,\qquad
w/v\ge\omega^{0.001} g. \tag{4}
```

Start with the entire product. Stop on a part where $`w=0`$, where any of $`u,v,f,g`$ is below $`\omega^4`$ or where (4) holds. Otherwise if the first inequality fails, split the row class according to whether the row fraction exceeds $`\omega^{0.0005} f`$. On the high side $`u`$ falls by at least the factor $`\omega^{0.0005}`$ in the sense that its new value is at most this factor times its old value. On the low side $`f`$ falls by this factor. The second failure is treated by exchanging sides. All four parameters never increase, so the depth is at most $`4\cdot8001`$. A stopped part with any tiny parameter has $`w\le\omega^4`$, costing $`O(\omega^{28/13})`$ by (3). Their total cost is at most $`\omega/2`$ for small enough $`\xi_0`$ because the number of parts is bounded by an absolute constant. This proves the assertion.

Orient the chosen rectangle so $`v\ge u`$. If $`f<N^{-2.1t}`$, use the restricted hits there as the selected subevent in (2), splitting by orientation, with empty events on all other powers. This controls the sum of $`\omega_q\log p`$ on this case by $`o(\log N)`$ since the chosen rectangle captures at least $`c\omega_q`$.

## 3. Tests and the simultaneous estimate

For the remaining powers in this range take $`K=\lceil u/g\rceil\le2u/g`$ independent rows uniformly in the row class. A column in the column class with hit fraction $`h`$ from that row class is detected with probability at least $`1-\exp(-Kh/u)\ge (1-e^{-1})h/g`$. Choose a sample covering at least the fraction $`\delta=(1-e^{-1})w/g`$ of the entire column list. By (4) and $`f\ge N^{-2.1t}`$,

```math
\delta\ge\delta/K\gg w/u\ge\omega^{0.001} f\ge N^{-2.106t}.
```

Also

```math
\begin{aligned}
  \frac{\delta^{3/2}}{\sqrt K}
  &\gg \frac{w^{3/2}}{g\sqrt u}
    \ge\omega^{0.001}\sqrt w\,\frac{v}{\sqrt u}
    \ge\omega^{0.001}\sqrt w\,(uv)^{1/4}\\
  &\gg\omega^{0.001+13/14}\ge \omega^{0.94}.
\end{aligned}
```

Indeed $`c\omega\ll w^{7/13}(uv)^{5/13}`$ by (3), and $`5/14>1/4`$.

We obtain for these powers

```math
\sum_p M_p\log p\ll\log N,\qquad
M_p=\max_{a} a\omega_{p^a}^{0.94}, \tag{5}
```

with zero for an empty maximum. Choose a maximizing power per prime, grouping by orientation. In [the simultaneous congruence argument](../sparse-height/orthogonal.md#3-a-simultaneous-congruence-calculation) take $`L_p=\lfloor c_1 D\sqrt{\delta_p/K_p}\rfloor`$ for sufficiently small fixed $`c_1>0`$, using the just constructed $`\delta_p,K_p`$. The quantity in the floor tends to infinity uniformly since $`2(1.1)>2.106`$. On the side carrying the polynomial, a fraction at most $`N^{-3t}<\delta_p/2`$ are zeros. The same pigeonhole bound therefore gives $`\sum_p a\delta_p L_p\log p\ll D\log N`$. Divide by $`D`$ and use the preceding lower estimate to prove (5).

For any fixed $`0<\xi<\xi_0`$, the powers in (5) with $`\omega_{p^a}<\xi`$ satisfy

```math
\sum_a \omega_{p^a}\le
  \sum_{a\ge1}\min(\xi,(M_p/a)^{1/0.94})\ll \xi^{0.06}M_p
```

by the integral from zero to infinity. Thus on choosing $`\xi`$ sufficiently small and then $`N`$ large, the expected sum of $`\log p`$ over all divisors $`p^a`$ with $`\omega_{p^a}<\xi`$ is less than $`(\epsilon/2)\log N`$. The product of one factor $`p`$ for each remaining power with $`\omega_{p^a}\ge\xi`$ has logarithm at most $`C_0(\log N)/\xi`$ by (1). Its divisors give the desired common list by the divisor bound. Markov's inequality finishes the proof.
