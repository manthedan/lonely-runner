# Residual costs in the split estimate

[Main results and proof index](README.md)

Keep [the split count](split.md), including its even costs $`E_1,E_2`$ and both additional ranges. We further reduce the residual loss $`\Lambda_s(T_s)`$ by using primitive partners. All terms use the same speed law $`\eta`$, including [active levels](weights.md) where specified.

## 1. Retaining all the lower units

Write $`H[u,v]`$ for the increment $`H(v)-H(u)`$ when $`u<v`$, and zero otherwise. Set

```math
\begin{aligned}
  r_s&=\min(s,1/12-s/4),& a_s&=r_s-|I_s|,\\
  l_s&=(\min(s-1/6,1/2-2s))_+,& b_*&=b_\eta(1/5).
\end{aligned}
```

The probability $`b_*`$ is taken in the current speed law. Its [defining family of masks](partners.md#3-comparing-an-upper-gap-at-the-same-mask) uses the original profile and measure. At a lower gap in $`U_6`$ we have

```math
\boxed{\quad
  \tfrac32s\ge D+B(s)+E(s)-E_1(s)-E_2(s)
  -a_s b_*-H[1/2-s,\min(c,1-3s)].
  \quad} \tag{1}
```

In particular $`\tfrac32s+l_s+a_s b_*\ge D+B(s)`$. Here $`l_s\le1/18`$ and $`l_s=0`$ outside $`(1/6,1/4)`$. Also $`a_s\le13/300`$ by checking its affine pieces at $`0,1/24,1/18,1/15,1/9,1/6,1/3`$.

Indeed the uncovered indices of $`(c,c+s)`$ outside $`I_s\cup T_s\cup J_s`$ are exactly

```math
((c,c+r_s)\setminus I_s)\qquad\text{and}\qquad
(1/2,\min(c+s,1-2s)),
```

up to endpoints. This follows from the definitions since $`5/12-s/4\le1-2s`$. On the latter interval keep the original charge, giving the displayed increment of $`H`$.

In the first part apply the [second row change](rows.md#2-two-changes-to-the-rows) at $`q+h\in U_6`$. Its doubled targets have even smaller position $`2h`$ with

```math
2c<2x\le5/6-s/2<Q/2,
```

hence no collision with any tripled target. There is no other incoming doubling. On the labels whose density is raised at $`x=c+r`$, the primitive-partner test forces full occupancy at almost every upper primitive partner in $`2<Y<2+1/5`$, since $`0<r<r_s\le1/15`$. Thus the mask of $`h`$ lies in $`\mathcal B(1/5)`$. Under the normalized measure the condition $`q+h\in U_6`$ has density one, giving the cost $`a_s b_*`$ in (1).

## 2. Retaining the lower units at five and seven

Now take $`q\in U`$ with any active prime at least eleven. Set

```math
r'_s=\max(r_s,2l_s/3),\qquad a'_s=r'_s-|I_s|.
```

Then

```math
\boxed{\quad
  \tfrac32s+\tfrac12 a'_s b_*+\min\big(l_s/70,\ B_U(s)/192\big)
  \ \ge\ D+B_U(s)+E(s)-E_1(s)-E_2(s).
  \quad} \tag{2}
```

Here $`a'_s\le13/300`$, since $`2l_s/3\le1/27`$, and $`l_s/70\le1/1260`$. One may drop $`E-E_1-E_2`$ without knowing the inactive denominator labels beyond the mask.

Keep the changes on $`I_s,J_s`$. On $`T_s`$ use only the part with $`x>c+r'_s`$. The remaining charges at $`q+h\in U_6`$ are in the following ranges.

```math
\begin{array}{ll}
  \text{Low}  & x=c+r,\quad 0<r<r'_s,\quad x\notin I_s,\\
  \text{High} & x=1/2+r,\quad 0<r<l_s.
\end{array} \tag{3}
```

We have $`r'_s\le1/15`$, $`2r'_s\le c-s`$ and $`r'_s\le s`$. These follow directly for $`r_s`$. For $`2l_s/3`$ use $`l_s\le1/18`$ and $`1/6<s<1/4`$ when $`l_s>0`$.

Apply the second row change in both ranges (3), raising density only on the labels with positive joint absence probability at $`h,2h`$. Every changed row has $`x<c+t`$, where $`t=\min(s,2/3-2s)`$, and thus has its two ordinary vacancies covered by the doubled target. These direct targets are distinct. No tripled target can meet a low doubling since $`2x<1`$ there. For a high doubling, coincidence of the even members would require $`2h=3h'`$ with $`x'=2x/3<c+2l_s/3\le c+r'_s`$. Here $`I_s`$ is empty since $`s>1/6`$, and $`T_s`$ was truncated to exclude just these indices. Thus [the weighted payment](split-weights.md) for the other rows is unchanged.

## 3. Paying for the two ranges

Use the [coupling with primitive partners](partners.md#1-two-basic-tests) on all primes from eleven up, including any active tilt, and choose the classes at the smaller primes as follows. The two source classes $`h\equiv0`$ or $`q\bmod3`$ with $`h`$ even each have density $`1/2`$ in normalized mass.

For a low row with $`3\mid h`$ use the family of §1, costing at most $`a'_s b_*/2`$ since $`c-2r'_s\ge1/5`$. For a low row with $`h\equiv q\bmod3`$ use odd partners divisible by three and prime to $`35`$, at real positions

```math
Y=2+\lambda r,\qquad 3/2<\lambda<2.
```

They are in the primitive range since $`\lambda r<c-2r`$, and $`Y<C-s`$ by $`2r'_s\le c-s`$. These positions are below every unchanged high extra, with odd labels distinct from the changed extras, and are omitted from $`H`$.
Their density is $`12/35`$, so the image density per unit of $`r`$ is $`\lambda\cdot12/35>1/2`$. By the primitive-partner comparison this pays in full at almost every chosen slope.

For high rows take

```math
Y=2-\lambda r,\qquad 3<\lambda<4.
```

Indeed $`2r<\lambda r<1/6+r`$ since $`r<1/18`$. Also $`1/6+r<s`$, so $`Q<Y<2`$. For $`h\equiv q\bmod3`$ use the same odd class divisible by three and prime to $`35`$, which again pays in full.

For $`3\mid h`$ in high rows, use partners in $`U_6`$ with the following assignments at five and seven. The source density includes the restriction to even multiples of three.

| Source mask | Source density | Partner mask | Partner density |
|---|---:|---|---:|
| Empty or seven only | $`14/35`$ | Five only | $`6/35`$ |
| Five only | $`3/35`$ | Seven only | $`4/35`$ |
| Both | $`1/70`$ | Empty | $`24/35`$ |

In the first two lines the target density times $`\lambda`$ exceeds the source density, and these partners were omitted from both $`B_U`$ and $`E`$. The last line costs at most $`l_s/70`$ if paid outright. Alternatively use the fraction

```math
\frac{1/70}{\lambda\cdot24/35}=\frac1{48\lambda}
```

of $`B_U(s)`$ to pay it. Take good slopes approaching four to obtain $`1/192`$. All partner classes used at once are disjoint by their real ranges or compact masks. This proves (2).
