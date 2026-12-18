# Mixed moments for reduced speeds

[Main results and proof index](README.md)

Use the residual groups $`U_i`$ in [the reduction](README.md#2-preparing-a-residual-list), with uniform orders $`\operatorname{den}(v r_i)\le N^{o(1)}`$, the spacing or return hypotheses of Theorem 1, representation (4), and pair bound (5). Write $`B_i=\max U_i`$, $`u_i=2|U_i|/N`$. At each rational center elect the least speed giving it **within each group**. Write $`X_i`$ for the count of its elected intervals containing $`t,t+\tau`$ about the same real center, $`m_i=\mathbb E X_i`$ and $`Z_i=1_{\{X_i>0\}}`$. All estimates allow $`\tau\ge0`$ depending on $`N`$.

We use [the many-direction incidence bound](../period-many/many.md#3-distinct-groups-in-the-third-moment) and [the mixed estimates with a tail](../period-many/growing.md#2-mixed-estimates-with-the-tail). We give the details since the speeds may exceed any fixed power of $`N`$ and the lengths now depend on the speed. Sections 1 and 2 do not need the pair bound in (5).

## 1. Majorants and polynomials

Use the uniform midpoint $`t+\tau/2`$. The tests for numerator $`m`$ are centered with phase radius

```math
\rho_v/N,\qquad \rho_v=(1-Nv\tau/2)_+.
```

A zero radius counts as empty up to null sets. Since $`\rho_v/v`$ decreases with $`v`$ before reaching zero, $`Z_i`$ is also the indicator for the raw union of these midpoint tests.

Assign to group $`i`$ the frequency bounds

```math
|n|\le N^{1+o(1)}B_i,\qquad
\operatorname{den}(n r_i),\ \operatorname{den}(n/S)\le N^{o(1)}. \tag{10}
```

They are stable under sums of boundedly many frequencies of that group. We claim that the following approximations are available.

* For $`Z_i`$ use a polynomial $`P_i`$ with spectrum (10), $`\|P_i\|_\infty\le N^{o(1)}`$, $`\|P_i-Z_i\|_2=o(1)`$.
* For $`X_i`$ there is a nonnegative trigonometric polynomial $`Y_i\ge X_i`$ with spectrum (10) and

```math
\begin{gathered}
\mathbb E Y_i=m_i+o(u_i),\qquad
|\widehat Y_i(n)|\le N^{-1+o(1)}\quad(n\ne0),\qquad
\sum_i\|Y_i\|_2^2\le N^{o(1)}.
\end{gathered} \tag{11}
```

For the first assertion put $`s'_i=\operatorname{lcm}(s_i,S)`$. Then $`s'_i/\gcd(s'_i,v)\le N^{o(1)}`$ by (4). The [logarithmic moment estimate](../period-two/spectral.md#1-a-logarithmic-moment) for $`1/s'_i`$ bounds the Fourier energy weighted by $`\log(s'_i/\gcd(s'_i,n))`$ by $`o(\log N)`$. Indeed in its prime-power shift calculation the mean square change of the indicator is at most $`4|T|/N`$ for the sublist $`T`$ whose center grids may change. At least one of its hits must occur at one of the two arguments. This proof needs no bound on the speeds. The variation estimate there also applies by counting at most $`2|U_i|B_i`$ endpoints. Use [order projection and Fejér averaging](../period-two/two.md#6-replacing-the-tests) with a subpower order cutoff tending to infinity sufficiently slowly in exponent, and a subpower factor tending to infinity in the frequency cutoff above $`NB_i`$. The sup norm cost is subpower by Möbius inversion of the order projections.

For (11), the election mask on a speed $`v`$ is a zero-one function $`f(g)`$ of $`g=\gcd(v,m)`$, nonincreasing under divisibility. Indeed increasing the gcd by a factor divides the reduced denominator by that factor, so every smaller competing speed still occurs. Put $`D=\exp(\sqrt{\log N})`$ and define

```math
f(g)=\sum_{d\mid g} b_d,\qquad
f^+(g)=\left(\sum_{\substack{d\mid g\\d\le D}}b_d\right)^2
  +\sum_{\substack{d\mid g\\ D<d\le D^2}}1.
```

This dominates $`f`$. If the second sum vanishes, the part of $`g`$ on primes up to $`D`$ is at most $`D`$, by considering a partial product just exceeding $`D`$. The square is then the value of $`f`$ at this part, at least $`f(g)`$. By Möbius inversion $`|b_d|\le\tau_0(d)`$, where $`\tau_0`$ denotes the divisor function. The divisor coefficients of $`f^+`$ vanish above $`D^2`$ and are bounded in absolute value by $`2\tau_0(d)^4`$ by expanding the square using least common multiples. They agree with $`b_d`$ through $`D`$, since $`f^+=f`$ on those arguments. Thus for uniform $`m`$ modulo $`v`$ the mean error is $`o(1)`$ uniformly, by

```math
\sum_{\substack{d\mid v\\d>D}}\tau_0(d)^4/d=o(1).
```

This follows from [the divisor estimate (3)](../three-credit/mixed.md#3-small-divisors-and-positive-errors) with $`\sigma=1/(4\log(3J+3\log N))`$, since $`D^{-\sigma}`$ beats every fixed power of $`\log(3J+3\log N)`$.

Use $`f^+`$ as weights and replace the centered interval in the scaled variable $`N(v\theta-m)`$ by the indicator of $`[-\rho_v-1/D,\rho_v+1/D]`$ convolved with $`b=\lceil\log N\rceil`$ copies of uniform probability on $`[-1/(Db),1/(Db)]`$. This upper smoothing adds $`o(u_i)`$ in mean. The term indexed by $`d\mid v`$, $`d\le D^2`$, has frequencies $`n=k v/d`$, and for $`k\ne0`$ its coefficients are bounded by

```math
O\left(\frac{\tau_0(d)^4}{Nd}\right)
\min\left(1,\frac{bDN d}{|k|}\right)^b.
```

Indeed summing over the numerators divisible by $`d`$ selects this frequency grid, and each convolution gives one sinc factor. Truncate symmetrically at $`|k|\le NdD^3`$. The displayed bound summed beyond this range over all $`v,d,k`$ is less than $`N^{-50}`$ for large $`N`$, by comparison with the integral of the power tail. Add $`N^{-50}`$ to each polynomial to keep the majorization.

All retained frequencies obey (10). At nonzero $`n`$ write $`n/S=A/B`$ in lowest terms, with $`|A|\le N^{O(1)}`$ and $`B\le N^{o(1)}`$ by (4) and the cutoff. For each $`d,e_v`$ we have $`k\mid A d e_v`$, since $`k a_v=A d e_v/B`$ with $`a_v`$ the integer numerator in (4). Thus there are only $`N^{o(1)}`$ choices of the whole term, by the divisor bound and because $`n,k,d`$ determine $`v`$. This proves the coefficient bound. The number of frequencies in group $`i`$ is at most $`|U_i| N^{1+o(1)}`$, so Parseval proves (11).

## 2. Frequency incidences

Here $`n`$ denotes the number of groups. At two different groups the frequencies $`l,m`$ in (10) with any prescribed sum have at most $`H_{ij} N^{o(1)}`$ choices. Indeed after fixing the respective orders at $`r_i,r_j`$, the spacing is at least $`\operatorname{lcm}(s_i,s_j)N^{-o(1)}`$ and the interval has length at most $`N^{1+o(1)}\min(B_i,B_j)`$.

For $`l+m+h=0`$ with all frequencies nonzero and groups $`i,j,k`$ distinct, we adapt [the incidence calculation](../period-many/many.md#3-distinct-groups-in-the-third-moment). Without return assumptions each fixed $`(i,l)`$ has at most $`(\sum_{j\ne k}H_{jk})N^{o(1)}`$ completions, counting both groups and frequencies, by the preceding observation.

To check the return bounds at the new heights, suppose that $`j,k`$ belong to the same return family $`P`$ of size $`n_P`$, with common real parameter $`\theta_P`$ and bound $`R_P`$ as in the statement. At fixed $`(i,l)`$,

```math
D'=l r_i+m r_j+h r_k
  =l(r_i-\theta_P)+O(R_P N^{o(1)})
```

has denominator $`N^{o(1)}`$, so there are at most $`R_P N^{o(1)}`$ choices. At fixed $`D'`$ put $`b'=S(r_i-D'/l)`$ and $`r_j'=S r_j`$, $`r_k'=S r_k`$. Then

```math
m/S=-(l/S)\frac{b'-r_k'}{r_j'-r_k'}.
```

The differences among the $`r_j'`$ in $`P`$ and from $`b'`$ have polynomially bounded numerators and denominators. Indeed $`B_j\ge S/J`$ and $`s_j/\gcd(s_j,S)\le N^{O(1)}`$ since $`s_j`$ divides a speed in the group times its order. The same denominator bound holds at $`i`$, and $`l/S`$ has a polynomially bounded numerator and subpower denominator by (10) and $`B_i\le S N^{C_*}`$. For the real bound use $`|b'-S\theta_P|\le R_P N^{o(1)}S/|l|`$, $`R_P\le N`$ and $`S/|l|\le N^{o(1)}`$.

Clear the two subpower denominators of $`l/S,m/S`$ by their product, allowing $`N^{o(1)}`$ choices. The rational counting fact of the cited proof applies to the displayed ratio and gives $`n_P N^{o(1)}`$ choices per $`D'`$ for $`j,k`$ and hence their frequencies. This gives a degree of at most $`n_P R_P N^{o(1)}`$ for $`i`$ inside or outside $`P`$. When $`i`$ belongs to a different family $`Q`$, a fixed $`(j,m)`$ has at most $`H_{PQ} N^{o(1)}`$ completions by spacing.

Here are the resulting estimates. Write $`P_i`$ for any polynomial obeying (10) with supremum norm at most $`N^{o(1)}`$, including $`1`$. For each pair of fixed groups $`i,j`$ and any set of other indices $`I`$, put $`Y_I=\sum_{k\in I}Y_k`$, $`b_I=\mathbb E Y_I`$. Then

```math
\begin{aligned}
  \mathbb E[P_i P_j Y_I]&=b_I\mathbb E[P_i P_j]+o(1),\\
  \mathbb E\left[P_i\sum_{k\ne l\in I}Y_kY_l\right]
  &=\mathbb E P_i\sum_{k\ne l\in I}\mathbb E Y_k\,\mathbb E Y_l+o(1).
\end{aligned} \tag{12}
```

One may omit unused indices. For **any** set of ordered triples of distinct groups the sum of the absolute errors

```math
|\mathbb E Y_iY_jY_k-
  (\mathbb E Y_i)(\mathbb E Y_j)(\mathbb E Y_k)|
```

is $`o(1)`$, with the same assertion for pairs.

For the first estimate of (12), use the bound $`N^{-1+o(1)}`$ at nonzero frequencies of $`Y_k`$. At a given frequency of $`P_i`$, the other two frequencies including the choice of $`k`$ have at most $`(\sum_{k\in I}H_{jk})N^{o(1)}`$ possibilities. With $`P_j`$ fixed instead use $`H_{ik}`$ in the sum. Cauchy and Parseval therefore give an error of at most $`H_* N^{-1+o(1)}=o(1)`$. With just one fixed group, count opposite frequencies by the two-group bound.

For the other estimates with three nonzero frequencies use the same bound on one $`Y`$ coefficient, choosing one from the repeated family in the two-family mixed case. Cauchy on the other two coefficient lists costs the geometric mean of the two degree bounds times their $`\ell^2`$ norms, including group indices in those lists. These norms are $`N^{o(1)}`$ by (11) or the polynomial norm. By the preceding calculations the degree factor is at most $`N^{o(1)}`$ times, respectively,

```math
\sum_{i\ne j}H_{ij},\qquad n_P R_P,\qquad
\max(n_P R_P,n_Q R_Q,\sqrt{n_P R_P H_{PQ}},\sqrt{n_Q R_Q H_{PQ}})
```

in the three cases in the statement. Hence the total is $`o(1)`$. With two opposite nonzero frequencies the cost for two $`Y`$ factors is $`n H_* N^{-2+o(1)}`$ and for one $`Y`$ and a fixed polynomial it is $`H_* N^{-1+o(1)}`$, by the two-group spacing estimate. The remaining constant coefficient costs at most $`N^{o(1)}`$ even after summing the means of all groups. This proves all the claims.

## 3. Pairs and replacement of two tests

For each group the marked pair estimate gives

```math
\mathbb E (X_i)_2=m_i^2+o(1).
```

In fact the errors can be summed absolutely over all groups. Use [the marked calculation (6)](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) by (5), with the internal masks. Take the overlap of the narrowed intervals as a function of signed displacement. Dividing by the smaller original length and scaling distances by the larger original length gives, on either side, a test of support in $`[0,1]`$, bounded by one with variation at most two. Its unscaled integral over both sides is the product of the narrowed lengths. We may insert the signs of the errors by group in the pair tests. The same argument on pairs of different groups gives the product of the means up to summably small errors for the contribution of distinct centers. Identical centers can only increase this value. The pair bound from §2 with $`Y_i\ge X_i`$ gives the matching upper bound after summation. Hence

```math
\sum_{i\ne j}|\mathbb E X_i X_j-m_i m_j|=o(1). \tag{13}
```

Let $`X_I=\sum_{k\in I} X_k`$ and $`t_I=\sum_{k\in I}m_k`$. The pair bounds imply $`\|X_I\|_2=O(1)`$ uniformly. For distinct fixed groups $`i,j`$ outside $`I`$,

```math
\mathbb E Z_i X_I=p_i t_I+o(1),\qquad
\mathbb E Z_i Z_j X_I=t_I\mathbb E Z_i Z_j+o(1),
  \qquad p_i=\mathbb E Z_i. \tag{14}
```

Indeed choose $`P_i,P_j`$ approximating the indicators as in §1. By (12) with one test,

```math
\mathbb E |P_i|^2 Y_I=t_I p_i+o(1).
```

For the first identity of (14) we can therefore replace $`Y_I`$ by $`X_I`$ against $`P_i`$ in (12) using Cauchy and $`\mathbb E(Y_I-X_I)=o(1)`$. Then replace $`P_i`$ by $`Z_i`$ using $`\|X_I\|_2=O(1)`$. This also gives $`\mathbb E Z_i Y_I=t_I p_i+o(1)`$. In the cross term $`\mathbb E[(P_i-Z_i)Z_iY_I]`$ the same two replacements give $`o(1)`$. Thus $`\mathbb E |P_i-Z_i|^2Y_I=o(1)`$. Weighted Cauchy now allows both replacements in the first line of (12). Since the resulting tests are bounded, (11) gives the second identity of (14).

## 4. The aggregate of small groups

Suppose $`\max_{k\in I}u_k\to0`$, taking the maximum to be zero if $`I`$ is empty. For $`T=\sum_{k\in I} Z_k`$, (13) and the internal pair estimates show that

```math
\mathbb E\sum_{k\in I}(X_k)_2=o(1),\qquad
\mathbb E(X_I)_2=t_I^2+o(1).
```

The sum of triple products $`X_j X_k X_l`$ on ordered distinct indices in $`I`$ has expectation at most $`t_I^3+o(1)`$ by §2. In particular,

```math
\mathbb E(T)_3\le t_I^3+o(1).
```

As in [the small-group proof](../period-many/many.md#3-distinct-groups-in-the-third-moment), $`X_I^2`$ is uniformly integrable along the sequence. At $`X_I>8`$, either some $`X_k\ge X_I/4`$, giving $`X_I^2\le32\sum_{k\in I}(X_k)_2`$, or the distinct triple sum is at least $`3 X_I^3/8`$. Hence $`\|X_I-T\|_2=o(1)`$, since these counts differ with probability $`o(1)`$. Thus (14) holds also with $`T`$ in place of $`X_I`$, and

```math
\mathbb E T=t_I+o(1),\qquad
\mathbb E(T)_2=t_I^2+o(1).
```

Finally for each fixed $`i`$ outside $`I`$,

```math
\mathbb E Z_i(T)_2=t_I^2 p_i+o(1). \tag{15}
```

Indeed $`L_I=\sum_{k\ne l\in I}Y_kY_l`$ dominates $`(T)_2`$ and has expectation $`t_I^2+o(1)`$ by §2. Thus $`L_I`$ is uniformly integrable by comparison with $`(T)_2`$ and the vanishing $`L^1`$ difference. In (12) we may use $`P_i`$ approximating $`Z_i`$, and also $`|P_i|^2`$. This gives $`\mathbb E |P_i|^2 L_I=O(1)`$. Since $`P_i-Z_i\to0`$ in probability, weighted Cauchy on $`\{|P_i-Z_i|>\epsilon\}`$ and then $`\epsilon\downarrow0`$ give $`\mathbb E |P_i-Z_i| L_I=o(1)`$. The second line of (12) now proves (15).
