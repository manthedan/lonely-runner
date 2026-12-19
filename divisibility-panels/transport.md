# Transporting triangles to wider windows

[Theorem and notation](README.md) · [Rank argument](rank.md) · [Growth bound](growth.md)

Assume $`1/a`$ is not a prime power. We use the same winners at every radius. At finite $`N`$ mark an ordered triple of different hits when its labels satisfy

```math
d(\{v_1,v_2,v_3\})>(a^2+a^3)/2.
```

In every fixed-radius limit this is a continuity test almost surely. Indeed, the only two possible values there are $`a^2`$ and $`a^3`$, and the first is precisely the triangle case.

## 1. Source mass

If some subsequential limit at fixed radius $`R>0`$ contains a triangle with positive probability, choose a fixed $`K`$ so the expected number of marked triples on $`X_R\le K`$ has limit at least $`\delta>0`$ along that subsequence. This passage uses only bounded tests. Call these the source triples. Below we work along this subsequence.

Let $`\mathcal P`$ be any finite set of primes at least seven, fixed before taking the limit, and $`H=\sum_{p\in\mathcal P}1/p`$. For each $`p`$ first discard from its source all triples having a winner $`n/v`$ with $`r_v(pn)=0`$. The [prime averaging argument](../slope-colors/centers.md#1-prime-averaging) bounds the total loss weighted by $`1/p`$. Explicitly, with $`n`$ uniform modulo $`v\prod_{p\in\mathcal P}p`$,

```math
\begin{aligned}
  \Delta_{v,p}&=\mathbb E_n[r_v(n)-r_v(pn)]\ge0,\\
  \sum_{p\in\mathcal P}\frac{\Delta_{v,p}}p
  &=\mathbb E_n r_v(n)\sum_{p\in\mathcal P}(1/p-1_{\{p\mid n\}})
    \le\sqrt H.
\end{aligned}
```

The equality uses periodicity, and the bound follows by Cauchy–Schwarz and the Chinese remainder theorem. Each failed hit destroys at most $`3K^2`$ source triples. Its expected count at label $`v`$ is $`2R\Delta_{v,p}/N`$. Thus the total weighted loss is $`O_R(K^2\sqrt H)`$.

For each remaining triple put $`e=\min_i\nu_p(v_i)`$. Send its mass at $`t`$ to

```math
t'=pt+j/p^e\pmod 1,\qquad j\ \text{uniform modulo }p^e.
\tag{13}
```

The new numerators before reducing time modulo one are $`n'_i=pn_i+jv_i/p^e`$, and each error is multiplied by $`p`$. The gcd with $`v_i`$ agrees with that for $`pn_i`$ away from $`p`$. To increase its $`p`$-part strictly, writing $`b=\nu_p(v_i)`$ and $`c=\nu_p(pn_i)`$, we must have $`b-e\le c<b`$ and cancel at the next digit. This prescribes a residue of $`j`$ modulo $`p^{c+1-b+e}`$, of probability at most $`1/p`$. By monotonicity of the election, discarding images that fail to win loses at most $`3/p`$ of each surviving triple. Marking depends only on the labels, and the three centers remain distinct. Indeed the integer

```math
D_{ik}=\frac{v_i n_k-v_k n_i}{\gcd(v_i,v_k)}
```

is nonzero and is multiplied by $`p`$. For any fixed block of primes take $`N`$ large so the displacements are less than one, and use consistent lifts of time and its numerators.

Let $`b_{p,N}`$ be the total mass reaching the target after all discards, with source time integrated uniformly. We have

```math
\liminf_{N\to\infty}\sum_{p\in\mathcal P} b_{p,N}/p
  \ge \tfrac12\delta H-O_R(K^2\sqrt H).
\tag{14}
```

## 2. A bound per target pair

Charge a transported triple to an ordered pair of its members, putting a member of minimum valuation first. Make any ties and the choice of the second member deterministic. At fixed target time and pair with first label $`v`$, the exponent $`e=\nu_p(v)`$ is now determined. The inverse lifts of (13) are

```math
t=(t'+r/p^e)/p\pmod1,\qquad
r\bmod p^{e+1},\qquad j=-r\bmod p^e.
```

Each carries density $`p^{-e-1}`$ from the original uniform time and choice of $`j`$. For the target numerator $`n'_v`$ of that first hit we need

```math
n'_v+r v/p^e=0\bmod p.
```

Exactly a fraction $`1/p`$ of lifts qualify, since $`v/p^e`$ is a unit. At each qualified lift at most $`6K`$ ordered source triples can use this pair. Thus the charged density is bounded by $`6K/p`$, and the reduced determinant of the target pair is divisible by $`p`$. This bound accommodates arbitrary shared powers of $`p`$.

## 3. Summing over primes

Fix $`T\ge1`$ and view all images for $`T\le p<2T`$ in the common window of radius $`2TR`$. For sufficiently large $`N`$, each label can hit only once there. Let $`L`$ count ordered pairs of its hits admitting at least one marked completion in this window. Write $`D`$ for a pair's reduced determinant and $`Z(D)`$ for the number of prime divisors of $`D`$ in $`[T,2T)`$. The preceding bound and Cauchy–Schwarz give

```math
\sum_{p\in\mathcal P\cap[T,2T)}p b_{p,N}
  \le 6K\,(\mathbb E L)^{1/2}
  \left(\mathbb E\sum_{\text{ordered pairs}} Z(D)^2\right)^{1/2}.
\tag{15}
```

First $`L\le X_{2TR}^2`$, and the mark test is continuous almost surely in each fixed-window limit. By [uniform integrability](../cluster-pairs/README.md#1-the-theorems), along any further convergent subsequence its expectation passes to the limit. There it is bounded by the expected number of ordered triangles. By [the growth estimate (12)](growth.md#2-mergers-under-contraction), $`\limsup\mathbb E L\ll_{a,R}T^{7/4}`$.

For labels $`v,w`$ put $`h=\max(v,w)/\gcd(v,w)`$. We have $`0<|D|\le4TRh/N`$, with probability per integer value at most $`4TR/(Nh)`$. Indeed after dividing the labels by their gcd and multiplying time by it, the reduced labels are coprime. Fixing the determinant fixes one numerator pair up to translation by the reduced labels, and the faster label gives the stated interval length. For $`B\ge0`$,

```math
\sum_{1\le d\le B} Z(d)^2
  \le B\left(\sum_{T\le p<2T}1/p+
  \left(\sum_{T\le p<2T}1/p\right)^2\right)\ll B,
```

by counting multiples, with both sums over primes. Thus the second expectation in (15) is $`O_R(T^2)`$ after summing over at most $`N^2`$ pairs of labels.

Divide (15) by $`T^2`$. The upper limit of the contribution to (14) is $`O_{a,R,K}(T^{-1/8})`$. Summing over dyadic blocks gives an absolute bound for the fixed parameters, independent of $`\mathcal P`$. There are only finitely many contributing blocks for each choice of $`\mathcal P`$, so the argument requires no convergence rate in the window radius. As $`H`$ can be arbitrarily large, this contradicts (14).

Every fixed-window limit is therefore triangle-free. By the [independent tuple identity](rank.md#2-the-rank-and-its-moments), its third falling factorial moment is exactly $`m^3`$. A capped count as in [equation (3)](README.md#2-why-prime-powers-enter) passes to the limit by uniform integrability of squares and is bounded there by that factorial moment. This proves (3).
