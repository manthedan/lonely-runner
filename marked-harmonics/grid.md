# A comparison retaining the signs

[Main theorem](README.md) · [One central term](single.md)

Suppose (10)–(12) of the preceding chapter hold. We use the same notation, including (7)–(8) of [Expansion](expansion.md#2-individual-scales). All summations in this chapter concern individual weights, in the diagonal with $`e_i=N^{o(1)}`$.

## 1. Two short cutoffs

On arcs $`\mathcal A`$ let $`S_i`$ be the full sum $`G_i`$ restricted to

```math
|m_i|\asymp M_i,\qquad M_i/(|m_i|,q)\le N^{\alpha_i}
\tag{13}
```

for $`i=1,2`$. The first comparison uses exactly the profile support. We claim (12) holds with $`R_i`$ replaced by $`S_i`$, for arbitrarily small fixed positive $`\alpha_2`$ and then suitably small fixed positive $`\alpha_1`$.

Indeed, at each fixed sufficiently small $`0<\alpha_i<\kappa/4`$ there is $`c_i>0`$ such that

```math
|R_i-S_i|\le N^{-c_i}
  \quad\text{except on measure at most }N^{-c_i} H/N
\text{ in }\mathcal A.
\tag{14}
```

Here and below the $`c_i`$ may be decreased. This is the ordinary estimate before the final diagonal in [Rational Products, Ordinary §§1–3](../rational-products/ordinary.md#3-long-remaining-multipliers). We justify all its inputs, using $`l=1`$ there. The arcs have cost $`\lesssim H/N`$ and offsets at most $`\lesssim1/(L_3 M_3)`$. For each $`R_i`$ there must be a subset of measure $`\gtrsim H/N`$ where $`|R_i|\gtrsim1`$: otherwise (12) fails by the high-level estimate, or by selecting dyadic levels as in [One central term §2](single.md#2-ordinary-central-list). Hence $`L_i\gtrsim L_3`$, by the natural width bound in (8) of Rational Products applied to dyadic actual offsets on that subset. In particular $`U_i=L_i M_i|\theta|\gtrsim1`$ whenever $`L_3 M_3|\theta|\asymp_*1`$. This last offset condition holds after passing to a dyadic band on any subset of measure $`\gtrsim H/N`$, by the total cost of those arcs.

The central part $`Z_i`$ is power small off a set of power saving measure as in (10) there. Indeed any counterexample on such a significant dyadic offset band has the same central denominator by disjointness, and $`L_i\asymp_*L_3`$ by the offset. By (11), subpower many $`g_q`$ occur since they divide $`g`$; each has size $`\asymp_* h`$. The $`\gtrsim H`$ contributing denominators then give $`\gtrsim N`$ labels of role $`i`$ on a grid of length $`\lesssim N`$ by the same divisor count as there.

Apply the long remaining multiplier estimate with this input.
 When restoring the temporary gcd restriction in the short pieces of (13), the cost is at most $`N^{\alpha_i-\kappa/2+o(1)}`$ by the ordinary exclusion on the scaled labels, since there are $`\lesssim N^{\alpha_i}`$ possible multipliers per denominator. The sign, gcd split and smooth profile hypotheses are those of the cited estimate, with no product on the multipliers. This proves (14).

We have

```math
\int_{\mathcal A}|S_i|^2\lesssim H/N,\qquad
|S_i|\lesssim N^{\alpha_i}.
\tag{15}
```

The first estimate follows from the [weak square bound in Product Residuals](../product-residuals/reduction.md#3-a-weak-square-bound) at $`W=M_i`$ applied to the sum of absolute Fourier values, which dominates the selected rows up to subpowers. This uses $`M_i^2/N`$ saving a power, measure $`\lesssim H/N`$ and a common ambient $`Y=N^{11/8+o(1)}`$. The second bound is the multiplier count above.

First replace $`R_1`$ in (12), paired with $`R_2`$. The normalized cost off its exceptional set in (14) saves a power by (9), the measure bound and $`|Z_q|\lesssim1`$. On the exceptional set use the squares for both $`R_1,S_1`$ and the cube for $`R_2`$, saving a power by Hölder. Next replace $`R_2`$ paired with $`S_1`$. Outside its exceptional set use (15). On that set bound $`S_1`$ by $`\lesssim N^{\alpha_1}`$ and use the squares for $`R_2,S_2`$, saving a power if $`\alpha_1<c_2/4`$. Thus the claim follows. In particular, we may take $`\alpha_i\to0`$ on a further sufficiently late diagonal, keeping (12) with the replacements and all subpower hypotheses. All choices of multipliers now number $`\lesssim1`$ per denominator and are independent of its numerator and real offset.

## 2. A large common multiplier divisor

We can further require

```math
(m_i,g)\lesssim1\quad (i=1,2)
\tag{16}
```

in the retained lower bound. For any fixed $`\epsilon>0`$ there are at most $`\lesssim H N^{-\epsilon}`$ relevant $`m_i`$ with $`(m_i,g)>N^\epsilon`$, by summing over divisors of $`g`$. The square integral of their portion in $`S_i`$ is $`\lesssim (H/N)N^{-\epsilon}`$ by Cauchy–Schwarz over subpower many allowed multipliers at each point, then Parseval for the individual multipliers. This makes the replacement with fixed $`\epsilon`$ cost a power by (15). Decrease $`\epsilon`$ sufficiently slowly for (16) and the desired lower bound.

Now $`f_i=(|m_i|,q)\asymp_* H`$ and $`q=g_q(q/g_q)`$ with $`q/g_q\asymp_*H`$. Since $`(f_i,g_q)\lesssim1`$, a divisor $`\asymp_*H`$ of each $`f_i`$ divides $`q/g_q`$. These two divisors share a gcd of size $`\asymp_* H`$ by the lcm bound. Therefore we can write

```math
m_i=F r_i,\quad F=(m_1,m_2)\asymp_*H,\quad
0<|r_i|\lesssim1,\qquad(F,g_q)\lesssim1.
\tag{17}
```

## 3. Numerators and real offsets

For fixed $`q,m_1,m_2`$ put $`B=m_1 w_1+m_2 w_2`$ on a label pair. In (12) the absolute value of the numerator sum on this pair is at most

```math
\left|\sum_{a\in\mathcal U_q} e(Ba/q)\right|
  \lesssim(q,B)
```

by Möbius inversion. For the real integral before dividing by $`L_3 M_3`$ the absolute bound is

```math
\left|\int Z_q(w)e(Bw/(L_3 M_3))\,dw\right|
  \lesssim (1+|B|/(L_3M_3))^{-1}
```

by integration by parts. This step uses the original smooth offset weight, since the approximations and multiplier selections now depend only on $`q`$.

There are $`\lesssim H`$ denominators, each accounting for at most $`\lesssim1/N`$ by using the trivial bounds on these two sums and the multiplier count. The two other label weights cost $`\lesssim1/N^2`$ per pair including normalization. Hence for some $`q,m_1,m_2`$ there must be $`\gtrsim N^2`$ label pairs with

```math
(q,B)\asymp_* q,\qquad |B|\lesssim L_3 M_3.
```

This follows by dyadic selection in the two bounds, retaining the possibility $`B=0`$. Fix the value of $`(q,B)`$ by the divisor bound, and let $`g_0`$ be its gcd with $`g_q`$ divided by the gcd of that result with $`F`$. By (11), (16) and (17), $`g_0\mid g`$ and $`g_0\asymp_* g`$. The pairs satisfy

```math
r_1 w_1+r_2 w_2=g_0 j,\qquad |j|\lesssim N.
\tag{18}
```

Choose a label $`w_2^*`$ having $`\gtrsim N`$ neighbors, one of which $`w_1^*`$ has $`\gtrsim N`$ neighbors in turn. Indeed one can first discard vertices of degree less than a quarter of the edge count divided by $`N`$. For the first and second neighbor sets (18) places the labels in one centered progression with steps

```math
\frac{g_0}{r_1 r_2},\qquad \frac{w_2^*}{r_1 r_2}
```

and index bounds $`\lesssim N,\lesssim1`$ respectively. For the second set subtract the relation at $`(w_1^*,w_2^*)`$ to see this. The same progression includes the entire third list since $`g_0\mid g`$ and $`g/g_0\lesssim1`$. It can be made integral with volume $`\lesssim N`$ by the index basis argument of [Cut Harmonics, Expansion §1](../cut-harmonics/expansion.md#1-the-scales).
 This violates the plane exclusion in case G.

We have ruled out (12) and proved the required estimate with one central term. Together with [Expansion](expansion.md) this proves Theorem 1.
