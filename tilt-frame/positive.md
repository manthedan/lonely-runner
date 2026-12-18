# Positive valuations and a bounded commutator

[Main results and proof index](README.md)

Use [the action on sparse centers](centers.md), with the simultaneous rational action $`\mathcal R`$ on the center space times the logarithmic real coordinate. Take $`B=B_j`$ the least cutoff with $`H^*=\sum_{p\le B}1/p\ge2^j`$. Write $`H=\sum_{p\in P,\ p\le B}1/p`$, where the complement of $`P`$ has finite reciprocal sum. Thus $`H/H^*\to1`$. The [cutoff estimate](cutoff.md) and [strong convergence](centers.md#3-bounded-functions) apply unchanged on this sequence since $`H\ge2^{j-1}`$ eventually.

Let $`h`$ be a bounded square-integrable vector whose spectral measure for $`\mathcal R`$ has density in $`L^{1+\epsilon}`$ for some $`\epsilon>0`$. We can remove any fixed twist by a character of the prime group, since Haar measure is unchanged. At clock one fix a centered window $`E`$ of integral radius $`K`$ and denote its winning label by $`v`$. Include in the limiting center space all the fixed tests used below, in particular label and numerator divisibility at every prime power.

**Theorem.** We have

```math
\frac1{H^*}\sum_{p\le B}\frac1p
\int_{(E\cap\{p\nmid v\})\times\mathbb R}|h|^2
  \longrightarrow0. \tag{1}
```

In the proof all unqualified prime sums are over $`p\in P`$, $`p\le B`$.

## 1. The first-order operator

Write $`V_p f(y,a,s)=f(y,a/p,s)`$ and $`K_B=\sum_p V_p`$. For fixed $`\eta>0`$, let $`\Pi_\eta`$ be the spectral projection of this normal operator onto $`|K_B-H|\le\eta\sqrt H`$. We claim

```math
\|(1-\Pi_\eta)h\|\to0. \tag{2}
```

First take a compact real smoothing $`h_w`$ as in [Centers §3](centers.md#3-bounded-functions). In joint spectral coordinates $`\theta,t`$ for $`\mathcal R_{1/q},\mathcal D_{-u}`$ write $`z_p=\theta_p p^{-it}`$. The multiplier for $`V_p`$ is $`z_p/\sqrt p`$. The full prime product has logarithm

```math
\sum_p\log\left(\frac{1+c z_p/\sqrt{pH}}{1+c/(p\sqrt H)}\right)
  =c\,\frac{K_B-H}{\sqrt H}
  -\frac{c^2}{2H}\sum_p\frac{z_p^2}p
  +O_c(H^{-1})
```

using logs near one. The normalized quadratic sum tends to zero almost everywhere in the joint spectral measure. The compact supremum proof in [Cutoff §1](cutoff.md#1-an-estimate-on-haar-measure) applies to both its real and imaginary parts, by marginal absolute continuity and the bounded derivative second moment.

By [Centers (5)](centers.md#3-bounded-functions) the exponential of the left side tends to one in the spectral measure for every fixed $`c>0`$. Hence the real part of $`(K_B-H)/\sqrt H`$ tends to zero in measure and for its imaginary part $`u_B`$ we have $`e^{icu_B}\to1`$ in measure for every such $`c`$. Integrating $`1-\cos(cu_B)`$ over $`1\le c\le2`$ and using bounded convergence in $`c`$ proves $`u_B\to0`$ in measure. Indeed this integral as a function of $`u_B`$ is bounded away from zero on $`|u_B|\ge\eta`$. This proves (2) on the smoothed vector, and approximation proves (2) itself.

## 2. Detecting a valuation change

Use $`\nu_p(a)`$ for the valuation of the finite center coordinate. These valuations are measurable with $`-\infty`$ allowed. Indeed on a centered clock window of radius $`K'`$ at clock $`l`$ with winning label $`v'`$ and numerator $`n'=lv'a`$, use

```math
\nu_p(a)=\nu_p(n')-\nu_p(l)-\nu_p(v').
```

The first term is almost surely finite since $`\nu_p(n')\ge L`$ costs at most $`2K'p^{-L}`$ by [Centers (1)](centers.md#1-counting-measure-on-centers) after dropping the election. Divisibility at every fixed level determines the last term in $`[0,\infty]`$. These definitions agree on overlaps and transform by addition of $`\nu_p(q)`$ under $`a\mapsto qa`$. To see this truncate the numerator valuations at fixed precision outside the indicated exceptional sets. Every comparison of $`\nu_p(a)`$ with a fixed integer then uses only finitely many divisibility tests and holds by the identities before taking the limit in $`N`$. Increase the precision, using the fixed finite change of measure for each rational map. The centered clock windows cover the space.

Put

```math
S=\sum_p1_{\{\nu_p(a)>0\}},\qquad
L=\sum_p\frac{1_{\{\nu_p(a)\ge0\}}}p,\qquad F=(S-L)/\sqrt H.
```

Choose any smooth bounded real $`\phi`$ with compactly supported derivative and let $`M`$ multiply by $`\phi(F)`$. We claim

```math
\frac{[K_B,M]}{\sqrt H}=
  -\phi'(F)P_B+o(1),\qquad
P_B=\frac1H\sum_p1_{\{\nu_p(a)=1\}}V_p \tag{3}
```

in operator norm, with the displayed main term bounded uniformly.

In fact the change $`a\mapsto a/p`$ sends $`F`$ to

```math
F-H^{-1/2}1_{\{\nu_p(a)=1\}}
  +p^{-1}H^{-1/2}1_{\{\nu_p(a)=0\}}.
```

The last summand costs $`O_\phi(H^{-1}\sum_p p^{-3/2})`$ in (3), since $`\|V_p\|=p^{-1/2}`$. The first change matters only where $`S\le H+O_\phi(\sqrt H)\le2H`$ for large $`B`$. There are at most $`2H`$ active terms at each such output, so for arbitrary $`g`$,

```math
\|1_{\{S\le2H\}}P_B g\|_2^2
  \le\frac2H\sum_p\|V_p g\|_2^2=2\|g\|_2^2.
```

Taylor expansion now gives (3) with an additional error $`O_\phi(H^{-1/2})`$, by the same bound on applying it to $`|g|`$.

By (2) and (3) we can replace $`h`$ on both sides of the scalar product of $`[K_B,M]/\sqrt H`$ against $`h`$ by $`\Pi_\eta h`$ at cost $`o(1)`$. On that projection both $`K_B-H`$ and its adjoint have norm at most $`\eta\sqrt H`$. Sending $`\eta`$ to zero gives

```math
\langle\phi'(F)P_B h,h\rangle\to0. \tag{4}
```

## 3. Evaluating the commutator

Define

```math
U_B=H^{-1}\sum_p\frac{1_{\{\nu_p(a)=0\}}}p.
```

For every fixed $`g\in L^2`$ we have

```math
\langle\phi'(F)P_B g,g\rangle
  =\int\phi'(F)U_B|g|^2+o(1). \tag{5}
```

Both forms are uniformly bounded by §2, so use bounded simple cell tests supported on finitely many centered windows times a bounded real interval, dense in this space. Since $`V_p^*g(y,a,s)=p^{-1}g(y,pa,s)`$, the left side is

```math
\frac1H\sum_p\frac1p
\int 1_{\{\nu_p(a)=0\}}\phi'(F+1/\sqrt H)
g(y,a,s)\overline{g(y,pa,s)}.
```

We may replace the last factor by $`\overline{g(y,a,s)}`$ with vanishing error. This is the cell comparison of [Centers §2](centers.md#2-the-random-multiplier) for a single random prime with law $`1/(pH)`$. Indeed the averaged numerator density on integral Haar is $`H^{-1}\sum_p 1_{\{p\mid n\}}`$, with mean one and variance at most $`1/H`$. Thus that chapter's (2) holds even uniformly in $`N`$ for bounded tests on a fixed real interval. The same monotonicity for old-winner losses and full-window gains applies, and the chance of touching any fixed tested modulus tends to zero. This proves the replacement. Uniform continuity of $`\phi'`$ then gives (5).

Choose $`\phi'\ge0`$ equal to one on $`[-R,R]`$ for any fixed $`R>0`$. By (4)–(5),

```math
\int 1_{\{|F|\le R\}} U_B|h|^2\to0. \tag{6}
```

## 4. Returning to the winning labels

On $`E`$ use its winner coordinates $`(x,n)`$ from [Centers (1)](centers.md#1-counting-measure-on-centers). For each label $`v`$ before election, the summand of $`S-L`$ at $`p`$ is

```math
1_{\{\nu_p(n)>k\}}-p^{-1}1_{\{\nu_p(n)\ge k\}},
  \qquad k=\nu_p(v).
```

Under integral Haar this has mean zero and second moment at most $`1/p`$, independently across primes. Thus after dropping the election and summing over the at most $`N`$ labels we get

```math
\nu(E\cap\{|F|>R\})\le 2K/R^2.
```

The bound passes to the limiting center law by fixed-level approximation at each fixed $`B`$ as in §2. The marginal $`\int_{\mathbb R}|h|^2 ds`$ is integrable against $`\nu`$, so sending $`R`$ to infinity in (6) gives $`\int_{E\times\mathbb R}U_B |h|^2\to0`$.

Finally on $`E`$ the inequality

```math
H^{-1}\sum_p\frac{1_{\{p\nmid v\}}}p
  \le U_B+ H^{-1}\sum_p\frac{1_{\{p\mid n\}}}p
```

holds pointwise. The last term is bounded by one and has integral over $`E`$ at most $`2K H^{-1}\sum_p p^{-2}`$ by dropping the election. Absolute continuity against the same integrable marginal disposes of this error too. Reinstating the omitted primes costs $`o(1)`$ by their summable reciprocals, proving (1).
