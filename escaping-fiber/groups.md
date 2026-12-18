# The two scales in one group

[Main results and proof index](README.md)

## 1. Common centers

Fix positive integers $`j,k`$ and count sparse winners at $`jt,kt`$ with the respective interval families. By [the conditional Gram formula](../affine-gram/README.md), given $`Z`$ these counts in any joint limit have conditional covariance equal to the limiting unconditional mean number of pairs with equal pulled-back center. Each single count has constant conditional mean. This use of the formula is at zero shifts, with all residues allowed.

We can calculate this last mean by electing separately inside each group and summing the equal-center terms within each group. In fact, suppose two different groups meet at a pulled-back center. If $`v>w`$ and the larger speed belongs to the first copy then $`kn/v`$ is a center for $`w`$, where $`n/v`$ is the first center. The expected number of such possible larger hits before election is $`o(1)`$ by (2) of [the statement](README.md#1-statement). Multiplication by $`k`$ increases the fraction of exceptional residues by at most $`k`$. A reversed order uses $`j`$ instead. A larger winning hit has at most one equal-center partner among the global winners of the other copy. Thus cross-group pairs are negligible. Within a group a suppressed internal winner costs at most one pair and suppression is negligible by (2) itself. These bounds use only a common bound for the radii of the two tests.

Consider a group $`b[1,L]`$. Write $`D`$ for the denominator modulo one of $`bt_0`$ at a possible source center $`t_0`$, and $`g_j=\gcd(D,j)`$. The winning multiplier at $`jt_0`$ is $`D/g_j`$ if this is at most $`L`$, otherwise there is no hit with that center. The corresponding statement holds for $`k`$. There are $`b\varphi(D)`$ source centers modulo one with this denominator. In the coordinate $`u=NbD(t-t_0)`$ the first error is $`ju/g_j`$ and the second is $`ku/g_k`$.

Thus the contribution is $`L/N`$ times

```math
\frac1L\sum_{D\ge1}\frac{\varphi(D)}D
1_{\{D/g_j,D/g_k\le L\}}
\int_{\mathbb R}
1_{I_{b D/g_j}}(ju/g_j)\,1_{J_{b D/g_k}}(ku/g_k)\,du. \tag{4}
```

Only terms with both multiplier tests satisfied are used. Taking $`j=k=1`$ with the same tests computes the single means.

## 2. Limiting coordinates

Use $`v=D/L>0`$. For each prime dividing $`D`$, put $`e_p=-\nu_p(D)`$. At every remaining prime independently take $`e_p\ge0`$ with probabilities $`(1-1/p)p^{-e_p}`$. These extra choices make the action invertible. Under the weights in (4) with the integral $`du`$, the limit on bounded rectangles and finite prime cylinders is

```math
d\lambda=\frac1{\zeta(2)}\,du\,dv\,d\pi,\qquad
\pi=\bigotimes_p\pi_p,\qquad
\pi_p(e)=\frac{p-1}{p+1}p^{-|e|}\quad(e\in\mathbb Z). \tag{5}
```

Indeed expand $`\varphi(D)/D=\sum_{a\mid D}\mu(a)/a`$ with the Möbius function. Truncating the divisor sum at $`A`$ on $`D\le CL`$ costs at most $`C\sum_{a>A}a^{-2}`$ after division by $`L`$. For finite prime conditions use the Chinese remainder theorem, first fixing valuations. At one prime the ordinary natural frequencies $`(1-1/p)p^{-h}`$ for $`\nu_p(D)=h\ge0`$ acquire the weight $`1-1/p`$ for $`h>0`$ and normalization $`1-1/p^2`$. Splitting the event $`h=0`$ by the extra geometric law gives exactly (5). The local laws have total mass one.

Let $`\delta_p`$ be the coordinate unit and define commuting changes of variables

```math
T_p(u,v,e)=
\begin{cases}
  (pu,v,e+\delta_p),& e_p\ge0,\\
  (u,v/p,e+\delta_p),& e_p<0.
\end{cases} \tag{6}
```

These are bijections preserving (5) by the ratios of consecutive weights. They define $`T_q`$ for positive rationals and a unitary representation $`U_q f=f\circ T_q`$ on $`L^2(\lambda)`$. In particular $`T_j`$ sends $`u,v`$ to $`ju/g_j,v/g_j`$, and $`(-e_p)_+`$ to $`\nu_p(D/g_j)`$.

For one fixed group type take the function

```math
f^I=1_{\{v\le1\}}\,1_{\{u\in I(v,e)\}},
```

where the test uses the normalized multiplier and truncated valuations $`(-e_p)_+`$ as in [the statement](README.md#1-statement). Formula (4) tends to $`\langle U_j f^I,U_k f^J\rangle`$. Indeed only bounded rectangles and finitely many prime conditions occur. Thus the normalized errors tend uniformly to zero over all the groups, since the least length tends to infinity. For each type take its copy of the space weighted by the subsequential limit of $`\sum_i L_i/N`$ on that type, omitting types with zero limiting weight. Use the same notation for the direct sum vectors. If all weights vanish the conclusion follows at once from the unmarked formula. For constant intervals (5) gives $`m_I`$ as asserted.

## 3. Rational copies

The Gram formula now extends to the copies $`q(t-r_0)`$ with any positive rationals $`q`$ and a common integer $`r_0`$. For each finite family clear denominators by a common $`D'`$ and take time $`(t-r_0)/D'`$. The observations at $`t`$ are recovered by rational module changes, including the polynomial data by substitution in extended frames. This is exactly the argument in [the conditional Gram calculation](../marked-fiber/proof.md#1-the-conditional-gram-matrix). Integer dilates give the indicated inner products with $`q`$ replaced by $`D'q`$, and the common multiplier cancels by unitarity.

Consequently one can use this space also on the incidence of a chosen primitive column from the ordinary data, with $`r_0`$ representing the recentering coordinate to the required fixed precisions. Each such choice is made by a partition according to ordinary data.
