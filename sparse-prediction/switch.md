# The prime calculation with a different process at the candidate

[Main results and proof index](README.md)

We prove [inequality (2)](crossing.md#2-the-sign-at-nonzero-delays) under the assumptions there. We detail the changes to [Predictable §§3–4](../forecast/predictable.md#3-divisors-and-prime-blocks) because using an invisible process at the candidate prevents a direct appeal to its one-process result.

## 1. Prime blocks

Use dyadic blocks of primes $`K_j=[2^j,2^{j+1})\cap\mathbb P`$, $`j\ge1`$, with

```math
H_j=\sum_{p\in K_j}\frac1p\ll1/j,\qquad T_J=\sum_{j\le J}H_j=\log J+O(1).
```

Take $`D_0`$ a sufficiently large fixed integer and $`\mathcal R_j=\{\lceil j/D_0\rceil,\ldots,\lfloor j/2\rfloor\}`$. The reciprocal sum on these blocks is bounded above and bounded below away from zero for large $`j`$, by the formula for $`T_J`$. Thus

```math
c_{r,J}=\sum_{j\le J,\ r\in\mathcal R_j}H_j=O(1),
  \qquad L_J=\sum_r c_{r,J}H_r\asymp T_J.
```

The following estimates concern either process and its own window $`U`$ and mark intensity $`\tau`$. They are (8)–(11) of [Predictable §3](../forecast/predictable.md#3-divisors-and-prime-blocks), needing only dilation invariance and the raw intensity bound. Write $`n(C)`$ for the number of eligible roots in the defining window, $`a_r(C)=\sum_{k\in K_r}\mathbf1_{kU}(C)`$, and $`E_r=\int a_r\mathbf1_{\{a_r\ge2\}}\,d\tau`$. For uniformly bounded deterministic nonnegative weights $`w_{p,J}`$ one has

```math
\begin{aligned}
  &\left\|\sum_{j\le J}\sum_{p\in K_j}w_{p,J}
    \left(\mathbf1_{pU}-\tfrac1p\mathbf1_U\right)\right\|_{L^1(\tau)}
    =o(T_J),\\
  &\sum_{r\le J}E_r=o(T_J),\qquad
    \sum_{\substack{k,l\in K_r\\ k\ne l}}\frac{\tau(U\cap(k/l)U)}{kl}\ll E_r/r,\\
  &\sum_{j\le J}\sum_{p\in K_j}
    \left(\tau\{C\in pU:n(C/p)<n(C)\}
    +p^{-1}\tau\{C\in U:n(pC)>n(C)\}\right)=o(T_J).
\end{aligned} \tag{3}
```

Indeed, on $`U`$ take a selected eligible root and test whether $`p`$ divides $`d`$ times its finite coordinate. The resulting indicator is bounded by $`\mathbf1_{pU}`$, while the coordinate law after multiplication by $`d`$ is bounded by a fixed multiple of Haar probability. Its prime divisibility sums have centered second moments $`O(T_J)`$ with bounded weights. Also $`\tau(pU)=\tau(U)/p`$, so replacing divisibility by membership costs $`o(T_J)`$ even summed absolutely in $`L^1`$. The second factorial moment of the divisibility count in a block is $`O(H_r^2)`$, giving the bound on $`\sum E_r`$. For the overlap use $`\tau(U\cap(k/l)U)=l\,\tau(lU\cap kU)`$ and $`a_r\ll 2^r/r`$. Apply the selected-root replacement to each of the first $`m`$ eligible roots when present. The part with more than $`m`$ roots is controlled by the first estimate then $`m\to\infty`$. This gives the loss of eligibility at division, and changing variables gives the gain at multiplication.

## 2. A bounded integral in the observed process

It suffices by addition to prove (2) for $`\psi`$ supported in one of $`[-b,-a]`$ and $`[a,b]`$. Put $`\omega=(R,S,Z,A)`$ and $`H_t=((\theta_tR)^-,\theta_t Z)`$. The function $`g(H_t,D)`$ is predictable in the enlarged filtration. Counts in moving strict-past windows $`[t-v,t-u)`$ with $`v>u>0`$ are left continuous and adapted, and generate the strict history. The initial observation can be transformed by a jointly measurable function of time.

Choose a continuous compactly supported $`0\le\varphi\le1`$ equal to one on the chosen interval, and a continuous $`0\le\chi_L\le1`$ equal to one up to $`L`$ and zero after $`L+1`$. Use

```math
G(\omega)=\int\psi(t)g(H_t,D)
\chi_L\!\left(\int_{u<t}\varphi(u)(R+A)(du,U)\right)dM(t,D).
```

This predictable integral has absolute value at most $`L+3`$, since time atoms of $`R+A`$ have mass at most two. On replacing $`\omega`$ by $`\theta_h\omega`$ and reindexing, $`H_t`$ stays unchanged at the corresponding time. Only the two continuous cutoffs $`\psi,\varphi`$ are shifted. Thus $`G(\theta_h\omega)`$ is continuous in $`h`$, by local finiteness and dominated convergence. In particular

```math
d_j(\omega)=\sup_{|h|\le2^{1-j/2}}|G(\theta_h\omega)-G(\omega)|\downarrow0,
  \qquad d_j\le2(L+3).
```

Let $`\mathcal K`$ integrate $`(C,\theta_s\omega)`$ over points $`(s,C)`$ of $`S`$ in $`0\le s<1`$ in expectation. The mark marginal is $`\tau_S`$ and any other interval gives its length times the same measure. Consider

```math
Q_J=\sum_{j\le J}\sum_{p\in K_j}
\mathbb E\!\sum_{\substack{(s,C)\in S,\ 0\le s<1\\C\in pU'}}
\sum_{r\in\mathcal R_j}\sum_{k\in K_r}
  \frac1k f((k/p)C)G(D_{k/p}\theta_s\omega).
```

By joint dilation invariance and stationarity the summand at $`p,k`$ equals

```math
\frac1p\int\mathbf1_{kU'}(C)f(C)G(\omega)\,d\mathcal K(C,\omega),
```

since the transformed interval has length $`k/p`$. Hence by (3)

```math
Q_J=L_J\int fG\,d\mathcal K+o(T_J). \tag{4}
```

We may replace the argument of $`G`$ in $`Q_J`$ by $`D_{k/p}\omega`$ at cost $`o(T_J)`$. Indeed the same change of variables bounds the error by the corresponding sum with $`d_j`$ in place of $`G`$. Fixed initial blocks make a bounded contribution. On the rest use $`d_j\le d_{j_0}`$ and (3) with weights $`c_{r,J}`$, then let $`j_0\to\infty`$.

## 3. The observed quadratic term

First take $`f`$ determined by the eligible root labels in $`U'`$ and their rescaled finite residues modulo some fixed $`m`$. On $`C\in pU'`$ we may match the eligible roots of $`C,C/p,(k/p)C`$ exactly under these transformations, at cost $`o(T_J)`$ in the sum. For the division use (3) and the bounded sum of $`1/k`$ per $`j`$. For multiplication change variables by $`C=p C_0`$ and apply (3) with weights $`c_{r,J}`$. Discard the finitely many $`p\mid m`$ at bounded cost. Thus $`f((k/p)C)`$ may be replaced by $`f_{p,u}(C)`$, calculated from the eligible roots of $`C`$ by multiplying residues by $`u p^{-1}\bmod m`$ for $`u=k\bmod m`$.

For each $`p\in K_j`$ and residue $`u`$ put

```math
W=\sum_{\substack{(s,C)\in S,\ 0\le s<1\\C\in pU'}} f_{p,u}(C),
  \qquad
V=\sum_{r\in\mathcal R_j}\sum_{\substack{k\in K_r\\k\equiv u\bmod m}}
k^{-1}G(D_{k/p}\omega).
```

Up to the recorded errors $`Q_J`$ is the sum of $`\mathbb E[W V]`$. Here $`\mathbb E W,\mathbb E W^2=O(1/p)`$ by the pair law for $`S`$. Moreover $`V=M(z)`$ with $`z`$ predictable and

```math
0\le z(t,D)\le z_0(t,D)=
  \sum_{r\in\mathcal R_j}\sum_{k\in K_r}k^{-1}
\mathbf1_{\{ap/k\le|t|\le bp/k,\ D\in(p/k)U\}}.
```

Indeed pull the integral back under each dilation. It preserves the time order and transforms the initial observation invertibly, so the strict histories and the cumulative cutoff remain predictable. Each fixed sum is on finite windows. The support in time is disjoint from $`[0,1)`$ for all large $`j`$, since $`p/k\to\infty`$ uniformly. Therefore the **mixed** pair law gives

```math
\mathbb E[W R(z^2)]\le \frac{\tau_S(U')}{p} I_p,\qquad
I_p=\int z_0^2\,d\eta_R.
```

The time annuli of different blocks overlap a bounded number at a time. Within each block, the intersection for $`k,l`$ has measure at most $`2(b-a)\tau_R(U\cap(k/l)U)`$ by dilation. Consequently (3) gives

```math
I_p\ll\sum_{r\in\mathcal R_j}(2^{-r}H_r+E_r/r),\qquad
\sum_{j\le J}\sum_{p\in K_j}(j/p) I_p=o(T_J).
```

For the last step use $`jH_j=O(1)`$ and at most $`D_0r`$ choices of $`j`$ per $`r`$.

The one-sided exponential estimate [Predictable (5)–(6)](../forecast/predictable.md#2-compensator-facts-and-a-one-sided-bound) applies in the enlarged filtration and permits **any** nonnegative weighting variable $`W`$. It first bounds the expectation of $`\exp(\lambda M(z)-\lambda^2 R(z^2)/2)`$ by one. The quadratic term is against the observed counts. With $`w=\mathbb E W`$ and $`\lambda=cj`$, Jensen under the weight $`W/w`$ therefore gives

```math
\mathbb E[W V]\le
  \frac{\mathbb E[W\log(W/w)]}{cj}
  +\frac{cj}2\mathbb E[W R(z^2)]
  \ll \frac1{cp}+\frac{cj}{p}I_p.
```

Use zero if $`w=0`$. The entropy numerator is $`O(j/p)`$ by the two moment bounds on $`W`$. Summing over the fixed number of residues and primes, dividing by $`L_J`$ and letting $`J`$ then $`c`$ tend to infinity proves $`\int fG\,d\mathcal K\le0`$ by (4).

Enlarge the candidate root window and refine its residue observations by divisibility, retaining the original membership test. These tests generate the mark sigma field, so bounded approximation gives the assertion for arbitrary $`f`$ on $`U'`$. Finally send the cutoff $`L`$ to infinity. The product

```math
S([0,1]\times U')\,(R+A)([-b,1+b]\times U)
```

is an integrable majorant by the second moment bounds in [Crossing §2](crossing.md#2-the-sign-at-nonzero-delays). This proves (2).
