# A quantitative lower bound on excess

[Main results and proof index](README.md)

## 1. Statement

Use at most $`N`$ distinct positive integer speeds $`v`$ such that

```math
\#\{(v,w):\max(v,w)/\gcd(v,w)\le JN\}=o_J(N^2)
  \qquad\text{for every fixed }J. \tag{1}
```

For each $`v`$ choose the numerator set $`E_v`$ modulo $`v`$ by a condition on the gcd with $`v`$, with no rational center selected twice. Place intervals of length $`d_v\in[0,\ell_v]`$, $`\ell_v=2/(Nv)`$, at the selected centers $`n/v`$. Write $`X`$ for the count with multiplicity, $`Z=\mathbf1_{X>0}`$ and $`R=X-Z`$ for the excess. Integrate at uniform time $`t`$ modulo one.

**Proposition.** For arbitrary such lengths,

```math
\int X\longrightarrow\mu=\frac{53}{100}
  \quad\Longrightarrow\quad
  \liminf\int R>\frac{461}{100000}. \tag{2}
```

There is no size restriction on the speeds. We will use centered intervals. A common translation of the count is immaterial.

The proof uses observations at consecutive multiples of one displacement. Even if some intervals are much shorter than this displacement, a small random change of the step will give the required second moments. Only a first moment and pair correlation of the centers are used. The same estimates at two masses will be needed. We write the argument with $`0<\mu\le53/100`$ for the limiting mean of $`X`$.

## 2. Counts at a sequence of displacements

Put $`p=2/5`$. Choose $`h>0`$ so the intervals of lengths $`(d_v-h)_+`$ have total mass $`p\int X`$, by continuity. Thus $`h\le2/N`$. Write

```math
a_v=\min(d_v,h),\qquad \lambda=(1-p)\mu.
```

At the right end of each interval take its final piece of length $`a_v`$ and at the left end take its initial piece of the same length. Denote their counts by $`Y_0^+,Y_0^-`$. Both have means tending to $`\lambda`$. Use a random displacement $`u`$ uniform in $`[h,(1+\tau)h]`$, independently of $`t`$, for fixed $`0<\tau<1`$. Set

```math
Y_j^+(t,u)=Y_0^+(t-ju),\qquad
Y_j^-(t,u)=Y_0^-(t+ju),\qquad j\ge0.
```

Thus both sequences of pieces move outward.

For counts in this chapter all scalar products and norms use the joint law of $`(t,u)`$. For any fixed finite number of the following observations the centered counts are asymptotically orthogonal within each list, with variance equal to the limiting mean:

```math
\begin{array}{ll}
  X,\ Y_j^+,Y_j^- & (j\ge1),\\
  Y_j^+,\ Y_{j+1}^- & (j\ge0).
\end{array} \tag{3}
```

Pieces at a common center in distinct observations of a list are disjoint up to endpoints, since $`u\ge a_v`$. Their diagonal contribution to a square is exactly the mean. It remains to show the product rule for distinct centers.

For this use [the marked pair estimate and its prefix formula (7)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers). We give the scaling details. For two speeds let $`A=\max(\ell_v,\ell_w)`$ and $`l=\min(\ell_v,\ell_w)`$. The intersection length of two unshifted pieces as a function of the signed center difference is a translate of a trapezoid. It has supremum and total variation $`O(l)`$, support in $`[-A,A]`$ and integral the product of the two piece lengths. In a square or for $`h\le A`$, allowing the indicated shifts and averaging over $`u`$ preserves these bounds up to fixed factors depending on the indices. Thus (6) of that estimate applies on both sides of zero.

For $`h>A`$ and two different observations, the relative shift is a nonzero integer multiple of $`u`$. Convolution with the corresponding probability density gives a kernel supported on $`[-C h,C h]`$, with supremum and variation at most $`C_\tau A l/h`$. This follows from the supremum and variation of the uniform density times the integral of the original trapezoid. The integral is unchanged. For a direct application of (7) write $`g=\gcd(v,w)`$, $`M=vw/g`$, $`r=\max(v,w)/(Ng)`$. Use $`T_0=C h M`$, admissible since $`h M>A M=2r`$ and $`h=o(1)`$. Partial summation of that prefix estimate gives error

```math
o_\tau(g T_0 A l/h)=o_\tau(1/N^2)
```

per nonexceptional ordered pair as $`r\to\infty`$, uniformly for each fixed pair of observations. On all pairs, the crude cost after omitting zero difference is $`O_\tau(1/N^2)`$ by counting grid distances $`D/M`$ up to $`Ch`$, with $`g`$ representations each. Thus bounded $`r`$ and the exceptional pairs cost vanishing error by (1) and the exceptional-pair bound of that reference, first fixing the large threshold for $`r`$ and then sending it to infinity. The main term for the ordered pair is $`|E_v||E_w|`$ times the product of piece lengths. This proves (3) at every fixed $`\tau`$.

Take $`\tau\downarrow0`$ along a diagonal sufficiently slowly to retain (3) for every fixed number of observations. This allows us to use the exact displacement $`u`$ in place of $`h`$ in clipping an end piece, with $`o(1)`$ error in $`L^2`$ for a fixed observation. Indeed the difference at a given $`u`$ is a count of pieces of total mass at most $`\tau\int X`$. After one common translation these pieces lie inside the original intervals. Its second moment is its mass plus the square of its mass plus $`o(1)`$ uniformly in $`u`$, by the ordinary marked pair estimate again.

## 3. A small change in the excess

Pass to a subsequence on which $`\int R\to e=\liminf\int R`$. Write $`X'=X(t+u)`$ and similarly for $`Z',R'`$. Along a further subsequence put $`D=\lim\|R-R'\|_2^2`$. We have

```math
\int R^2\to\mu^2-e,\qquad \int RX\to\mu^2
```

by the identities $`R X=X^2-X`$ and $`R^2=R X-R`$ and the second moment of $`X`$.

Let $`K`$ count intervals hitting both endpoints with a common real lift, and $`U=(K-1)_+`$. The mean of $`K`$ tends to $`p\mu`$ uniformly in $`u`$. By the marked pair estimate,

```math
\int U^2\le\int K(K-1)=p^2\mu^2+o(1),\qquad
\int R K=p\mu^2+o(1).
```

For the last identity use $`RK=XK-K`$ since $`X\ge K`$. The identical-center contribution to $`XK`$ is $`K`$ in the integral. The same holds with $`R'`$ in place of $`R`$ by translating both counts back from the second endpoint. For each endpoint the pieces counted in $`K`$ lie in the corresponding original intervals, so no averaging of the displacement is needed in these estimates.

Use a further subsequence on which $`\int U\to u_0`$ and

```math
\int R1_{\{K=0\}}\to \kappa,\qquad
\int R'1_{\{K=0\}}\to \kappa'.
```

These quantities are nonnegative and bounded. Put $`C=R+R'`$. The preceding moments give

```math
\begin{aligned}
  \int C^2 &\to4(\mu^2-e)-D,\qquad
    \int U^2\to p^2\mu^2-u_0,\\
  \int C U &\to 2p\mu^2-2e+\kappa+\kappa'.
\end{aligned}
```

Here $`U=K-1_{\{K>0\}}`$. Since $`2/p=5`$ is an integer, the pointwise product

```math
(C-5U)(C-5U-1)
```

is nonnegative. Integrating and using $`\int C\to2e`$ cancels the terms in $`\mu^2`$, giving

```math
D+10(\kappa+\kappa')+20u_0\le14e. \tag{4}
```

## 4. Orthogonality and the first cell

Pass further to limits for all the quantities

```math
b_j^\pm=\lim\frac{\langle R,Y_j^\pm-\mathbb E Y_j^\pm\rangle}
{\sqrt\lambda}.
```

Both signs give $`b_0^\pm=\sqrt\lambda(\mu-e)`$, since $`R Y_0^\pm=X Y_0^\pm-Y_0^\pm`$ and the product with $`X`$ has the usual off-diagonal mean and the diagonal mean of $`Y_0^\pm`$.

Apply Bessel's inequality to the first list in (3), normalizing each centered variable by the square root of its limiting mean. The squared norm of centered $`R`$ tends to $`\mu^2-e-e^2`$, and the normalized $`X`$ contributes $`\mu(\mu-e)^2`$. Thus

```math
\sum_{\pm,j\ge1}(b_j^\pm)^2
  \le S(e):=\mu^2-e-e^2-\mu(\mu-e)^2. \tag{5}
```

Here $`S(e)`$ decreases in $`e\ge0`$, since $`2\mu^2-1<0`$. Bessel here uses only a finite sum before taking the limit, since the Gram matrices tend to the identity. Then let the number of terms grow.

The same argument applied to $`R-R'`$ and the second list gives

```math
\sum_{\pm,j\ge0}(b_j^\pm-b_{j+1}^\pm)^2\le D. \tag{6}
```

Indeed the map $`(t,u)\mapsto(t+u,u)`$ preserves the joint law. In the scalar product with $`R'`$ it takes the test $`Y_j^+`$ to $`Y_{j+1}^+`$ after changing variables, and $`Y_{j+1}^-`$ to $`Y_j^-`$.

At the first displacement we also know

```math
D/2\le\sqrt\lambda(b_0^\pm-b_1^\pm)\le D/2+\kappa+\kappa'. \tag{7}
```

For the minus sign, $`X-X'=Y_0^+-Y_1^-+o_{L^2}(1)`$ by clipping the end pieces at $`u`$ instead of $`h`$. Taking the scalar product with $`R`$ gives the middle term of (7) in the limit. But

```math
\langle R,X-X'\rangle
  =\tfrac12\|R-R'\|_2^2+\int R(1-Z'),
```

since $`R Z=R`$. The last summand is at most $`\int R1_{\{K=0\}}`$ since $`K\le X'`$. The plus sign follows by reversing the displacement, with the same $`D`$ by translation invariance and using $`\int R'1_{\{K=0\}}`$ for the error.

## 5. The numerical gap

Put

```math
A=(b_1^+)^2+(b_1^-)^2,\qquad
D_1=\sum_{\pm,j\ge1}(b_j^\pm-b_{j+1}^\pm)^2.
```

By (5) the sequences tend to zero. Telescoping their squares and applying Cauchy gives

```math
\begin{aligned}
  A^2&\le D_1\sum_{\pm,j\ge1}(b_j^\pm+b_{j+1}^\pm)^2\\
  &\le D_1(4S(e)-2A-D_1),\qquad A\le 2\sqrt{S(e) D_1}-D_1.
\end{aligned} \tag{8}
```

Suppose $`r\le e\le t`$ and $`u_0\ge v`$. Put

```math
D_0=14t-20v,\quad
d=D_0-D_0^2/(2\lambda),\quad
B=\lambda(\mu-t)-D_0/2.
```

By (4) we have $`D\le D_0`$ and $`D/2+\kappa+\kappa'\le D_0/2`$. When $`0<D_0<\lambda`$, (6) and the lower bound in (7) give

```math
D_1\le D-D^2/(2\lambda)\le d.
```

By the upper bound in (7) we have $`\sqrt\lambda\, b_1^\pm\ge B`$. Hence if $`B>0`$ and $`d<S(r)`$, (8) requires

```math
2B^2/\lambda\le 2\sqrt{S(r)d}-d
```

by monotonicity of $`2\sqrt{S(r)x}-x`$ for $`0\le x\le d`$.

The three rows below each have $`0<D_0<\lambda`$, $`B>0`$, $`d<S(r)`$, and by substitution

```math
(2B^2/\lambda+d)^2-4S(r)d>1/200000.
```

This contradicts the preceding requirement. The [exact calculation](check_bessel.py) uses rational arithmetic.

| $`\mu`$ | $`10^5r`$ | $`10^5t`$ | $`10^5v`$ |
| --- | ---: | ---: | ---: |
| $`53/250`$ | 0 | 7 | 0 |
| $`53/100`$ | 0 | 450 | 7 |
| $`53/100`$ | 450 | 461 | 7 |

The first row proves the strict lower bound $`7/10^5`$ for the limiting inferior excess when the mean tends to $`53/250`$. At $`\mu=53/100`$ the common count $`K`$ has this smaller limiting mean. For each fixed value of the displacement $`u`$ it is a common translate of a count with the same centers, masks and lengths $`(d_v-u)_+`$. The smaller-mean lower bound applies uniformly over the displacement choices along our diagonal, by taking a violating sequence otherwise. Thus $`u_0\ge7/10^5`$. The last two rows rule out $`e\le461/10^5`$, proving (2).
