# Testing the exterior count at two times

[Main results and proof index](README.md)

## 1. Setup

We use the [arithmetic convention](resonance.md#1-a-quantitative-convention), so losses in $`\lesssim`$ are $`R^{o(1)}`$, where $`R=N^\eta`$, $`\eta=o(1)`$. Assume $`\eta\ge1/\log\log\log N`$. Take disjoint sets of positive integer speeds $`W_1,W_2,E`$ of total size at most $`N`$, with

```math
v=S a_v/e_v,\qquad 1\le a_v\le N^C,\quad 1\le e_v\le J,\quad
\log S\ll J,\qquad 2\le J\le\exp((\log\log N)^4). \tag{5}
```

Here $`C`$ is fixed and $`S,a_v,e_v`$ are integers. We allow empty sets. For positive integers $`s_i`$ and positive real $`B_i`$ put

```math
D_i(v)=\max\left(v/B_i,s_i/\gcd(s_i,v)\right).
```

Assume

```math
D_i(v)\lesssim1\ (v\in W_i),\qquad D_i(w)\gtrsim R\ (w\in E),
  \qquad \operatorname{lcm}(s_1,s_2)\gtrsim N\min(B_1,B_2). \tag{6}
```

The last condition is only needed if both groups are present.

Write $`F_i(t)`$ for the indicator that none of $`W_i`$ hits either $`t`$ or $`t+u`$, with $`u\ge0`$ arbitrary, a hit meaning $`\|vt\|\le1/N`$. Write $`Z_u`$ for the count on $`E`$ of intervals containing both times with a common real center. Use any fixed zero-one masks on $`n/w`$ depending on $`\gcd(n,w)`$, with at most one retained speed per actual center. Thus

```math
Z_u(t)=\sum_{w\in E}\sum_{n\in\mathbb Z} r_w(n)
\mathbf1_{\{|w(t+u/2)-n|\le (1-Nwu/2)/N\}}.
```

All expectations integrate over uniform $`t`$ modulo one.

**Lemma.** Fix any $`\epsilon>0`$. Assume $`E`$ has fewer than $`N R^{-\epsilon}`$ elements in $`g[1,N R^\epsilon]`$ for every integer $`g\ge1`$. Uniformly in $`u`$ we have

```math
\mathbb E[F_1 F_2 Z_u]
  =(\mathbb E[F_1 F_2])(\mathbb E Z_u)+o(1). \tag{7}
```

At $`u=0`$ we also have, writing $`C_j`$ for the count electing the least speed at each center in $`W_j`$ alone,

```math
\mathbb E[F_i C_j]=(\mathbb E F_i)(\mathbb E C_j)+o(1)
  \qquad(i\ne j). \tag{8}
```

The extra assumption on $`E`$ is not needed in (8).

## 2. Keeping a common scale

Omit an empty group, treating its test as one. Enlarge each $`s_i`$ to $`\operatorname{lcm}(s_i,S)`$ and decrease $`B_i`$ to $`\min(B_i,S N^C)`$. This preserves (6), since $`S/\gcd(S,v)\mid e_v\lesssim1`$, and preserves the spacing condition. On a nonempty group we now have, reusing the notation,

```math
s_i=S t_i,\qquad t_i\le N^{O(1)},\qquad
S\lesssim B_i\le S N^C.
```

Indeed a witness $`v\in W_i`$ gives $`s_i\mid q v`$ with $`q\lesssim1`$, and $`v\ge S/J`$. Increase $`B_i`$ to one if necessary, costing at most a factor $`\lesssim1`$ in spacing and in the lower bounds on $`D_i(w)`$.

We recall the approximation details from [Mixed estimates on reduced ratios](../three-credit/mixed.md). Choose $`\eta_0=o(\eta)`$ tending to zero slowly enough that $`\eta_0\log\log N\to\infty`$ and all losses in (6) are $`R_0^{o(1)}`$ for $`R_0=N^{\eta_0}`$. All divisor counts on fixed polynomial ranges and $`J`$ are $`R_0^{o(1)}`$. Put $`T_0=R_0^{1/1000}`$. The test $`F_i`$ has polynomials $`P_i`$ with

```math
\begin{aligned}
  &\|P_i-F_i\|_2=o(1),\quad
    \|P_i\|_\infty\le T_0^{1/20},\\
  &|n|\le NB_i T_0,\quad s_i/\gcd(s_i,n)\le T_0
    \quad\text{on the spectra of }P_i,\ |P_i|^2.
\end{aligned} \tag{9}
```

In fact use the order cutoff $`T_0^{1/100}`$ and the Fejér mean at $`\lfloor N B_i T_0^{1/100}\rfloor`$ as in [the approximation there](../three-credit/mixed.md#5-passing-back-to-the-counts). The [logarithmic moment estimate](../period-two/spectral.md#1-a-logarithmic-moment) applies to the product of the ordinary miss indicator and its translate, since mean square changes under a shift are bounded by twice the sum of the corresponding two mean square changes. The number of endpoints at most doubles.

For (8), a label $`w\in W_j`$ satisfies $`D_i(w)\gtrsim N^{1/2}`$ if $`B_i\le B_j`$, since

```math
\operatorname{lcm}(s_i,s_j)\le w D_i(w)D_j(w)
  \lesssim B_i D_i(w)^2.
```

If $`B_j<B_i`$ we get $`D_i(w)\gtrsim N`$ using $`w\lesssim B_j`$. Thus the [single-test estimate](../three-credit/mixed.md#4-fourier-estimates) with parameter $`R_0`$ and the approximation (9) give (8), including when only one group is present.

## 3. Reducing to absolute matches

We give details of this use of the approximation to make clear which terms require two tests. At the midpoint $`t+u/2`$ split the positive radii of $`Z_u`$ on a fixed mesh. Rounding $`1-Nwu/2`$ up to a multiple of $`1/H`$ costs at most $`2/H`$ in the integral and against the original bounded tests. It suffices to handle counts $`Y`$ with fixed phase radius $`\lambda/N`$ for $`0<\lambda\le1`$, using inherited masks on any sublist of $`E`$. Fixed changes of radius by this factor affect only constants in the smoothing estimates. All shifts can equivalently be applied to the tests. We have $`\|Y\|_2=O(1)`$ by [the variance estimate](../fixed-height/scales.md), or by the bound by the corresponding unmasked count of distinct centers.

For a single $`P_i`$ and for $`|P_i|^2`$, the first line of [Mixed estimates (5)](../three-credit/mixed.md#4-fourier-estimates) passes to the actual masks and radii unchanged. It uses $`D_i(w)>R_0`$ and (5), with no conditions on other groups. Thus

```math
\mathbb E |P_i-F_i|^2Y=o(1).
```

Indeed $`\mathbb E|P_i|^2Y`$ and $`\mathbb E|F_i|^2Y`$ agree up to $`o(1)`$ by the single-test estimate, (9), $`F_i=F_i^2`$ and Cauchy. The cross term with $`(P_i-F_i)F_i`$ is negligible by Cauchy as well. This justifies replacing both tests in $`\mathbb E F_1F_2Y`$ by weighted Cauchy. It also proves (7) with at most one group.

Use now [the small-divisor truncation and smoothings](../three-credit/mixed.md#3-small-divisors-and-positive-errors) on $`Y`$. Their errors against $`P_1 P_2`$ are $`o(1)`$, because

```math
2|P_1 P_2|\le |P_1|^2+|P_2|^2.
```

In detail, each mask error is bounded by the positive errors $`D_v+E_v`$ there. The $`E_v`$ errors have mean $`O(T_0^{-1/2}R_0^{o(1)})`$, and the $`D_v`$ errors of mean $`o(1)`$ use only the single-test estimate with $`|P_i|^2`$. Upper and lower smoothings with the actual masks differ by a nonnegative quantity of mean $`o(1)`$ and have the same single-test estimates. This is precisely [the return to actual counts](../three-credit/mixed.md#5-passing-back-to-the-counts). No comparison with a product of tests and an exterior count is used in controlling these errors.

The smoothed, truncated count has constant coefficient $`\mathbb E Y+o(1)`$. Up to a negligible tail its remaining coefficients come from $`m=k w/d`$, where $`w\in E`$, $`d\mid w`$, $`d\le T_0^2`$ and $`0<|k|\le N d T_0^3`$. Each coefficient per such representation is at most $`N^{-1}R_0^{o(1)}`$ in absolute value. These are the individual bounds in the cited Fourier estimates. For the tail at fixed $`\lambda`$ the factor $`J_0`$ there in the coefficient bound can be replaced by $`O_\lambda(J_0)`$, still giving the stated negligible error. Thus a failure of (7) produces an absolute sum as in [the arithmetic inverse (2)](resonance.md#1-a-quantitative-convention) of size $`\gtrsim1`$ with $`P_i(n)`$ there equal to $`\widehat P_i(n)`$, after changing the sign of $`k`$ if necessary.

## 4. Dropping the common factor in the match

The reduced heights in (5) are sufficient for this last argument. Pigeonhole $`q_i=s_i/\gcd(s_i,n_i)`$, $`e_w`$ and $`d`$ in the absolute sum, each with $`\lesssim1`$ choices. Set

```math
D=q_1 q_2 e_w d,\qquad
n_i'=D n_i/S,\qquad w'=D w/S,\qquad B_i'=\max(1,D B_i/S).
```

Now $`n_i'`$ is an integer divisible by $`t_i`$, and $`w'=D a_w/e_w`$ is a polynomially bounded positive integer divisible by $`d`$. The two spectra are carried injectively to the new ones and their $`\ell^2`$ bounds are unchanged. The equation becomes $`n_1'+n_2'=k w'/d`$. Spacing for $`t_i`$ and $`B_i'`$ still holds up to $`\lesssim1`$ losses. For the lower bounds on separation, $`w'/B_i'\gtrsim w/B_i`$, and

```math
\frac{t_i}{\gcd(t_i,w')}=
  \frac{s_i}{\gcd(s_i,Dw)}
  \ge \frac1D\frac{s_i}{\gcd(s_i,w)}.
```

Thus all assumptions of [the arithmetic inverse](resonance.md) hold, after ordering the indices.

Consequently $`\gtrsim N`$ distinct $`w'`$ lie in $`g'[1,L']`$ with $`L'\lesssim N`$ and an integer $`g'\ge1`$. Undo the change of scale. If $`S g'/D=g/h`$ in lowest terms then every occupied index in $`[1,L']`$ is divisible by $`h`$ since $`w`$ is an integer. Hence the original $`w`$ lie in $`g[1,L']`$. This contradicts the exclusion at any fixed $`\epsilon>0`$ and proves (7).
