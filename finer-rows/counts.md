# Path counts with two different graphs

[The graphs](graphs.md) · [A finer row](lift.md)

## 1. Few right vertices

Use the system from [Graphs §3](graphs.md#3-one-system-of-two-primes) with degrees and scales (2), (4), (6), (8), (11) and (14). Suppose

```math
d\ge1+\sigma-2t.
```

Use $`U`$ alone in [Active Lifts, Candidates §1](../active-lifts/candidates.md#1-the-records). Each right degree has exponent $`\rho\ge 2t`$, and a single label accounts for at most $`\lesssim P^t`$ edges. The left degree exponent $`l`$ is positive. Its path parameter satisfies

```math
\begin{aligned}
  g&=2(l+\rho)-r=3l+3t-\sigma+c+2D-e-k\\
  &\ge 5-4t-2\sigma-3E+c-k\ge 5-3\beta-k.
\end{aligned}
```

Here $`2D-e=2d+e`$. For the last inequality use the proof of (8). If $`E\le\beta-t-\sigma`$ then $`c\ge t+\sigma`$ suffices. Otherwise $`E\le(c'-1)/2`$, hence $`c\ge1+E`$ and $`c-3E\ge1-\sigma`$ since $`c'\le1+\sigma`$. Use $`t+\sigma\le\beta`$.

Thus $`g>\max(0,3+\beta-k)`$ and $`P^4/T`$ saves a power. Its (11)–(12) give

```math
W\lesssim P^{4-g}\lesssim P^{k-1+3\beta},\qquad
W^2/T\lesssim P^{\gamma_1},\qquad \gamma_1=(7\beta_0-2)_+,
```

using $`k-5+7\beta\le7\beta_0-2`$ from (4). Also $`W/X`$ saves a power.

We modify [the endpoint argument of Counts §1](../active-lifts/counts.md#1-concentration-on-fewer-right-vertices), allowing several approximants. Each endpoint $`u_*`$ has $`\lesssim P^{\gamma_1}`$ reduced rational approximants $`n/b`$ with $`1\le b\lesssim W`$, $`|n-bu_*|\lesssim W/T`$. Indeed the centered parallelogram in $`(b,n)`$ has area $`\lesssim W^2/T`$. Triangulate the integer points including the origin if they span the plane, and otherwise there is at most one reduced fraction. Let $`J(b,U_0)`$ count endpoints there at dyadic scale $`U_0\asymp\max(1,T|u_*-n/b|)`$. With $`w=2-l-\rho`$ the number of endpoint pairs in the rank-two count is

```math
P^{r-2w} W \ \lesssim\
\#\{\text{pairs}\}\ \lesssim\
\sum_{b,U_0} \frac W{bU_0} J(b,U_0)^2.
```

The lower bound is Candidates (11). For the upper bound the common denominator $`m`$ of an endpoint pair is divisible by either individual denominator and satisfies $`mU_0\lesssim W`$ at each endpoint. Sum the square of the number of eligible endpoints over $`m`$, using the subpower number of divisors and bands at each $`m`$. By $`\sum J(b,U_0)\lesssim P^{r+\gamma_1}`$ some band has $`J(b,U_0)\gtrsim b U_0 P^{-2w-\gamma_1}`$.

Multiply by $`r_2`$ to return to original rows $`x_{*,1}`$. With $`b'=b/(b,r_2)`$ we find $`\gtrsim b' U_0 P^{-2w-\gamma_1}`$ distinct rows within $`\lesssim U_0/X`$ of fractions of denominator $`b'`$. Indeed each row determines this projected fraction uniquely modulo one since $`b'U_0\lesssim W`$ and $`W/X`$ saves a power. It has at most $`(b,r_2)`$ possible lifts to denominator $`b`$, each allowing subpower choices of endpoint by the $`T`$ local count and $`\|r_2u_*-x_{*,1}\|\lesssim1/X`$. For this last step $`r_2 U_0/T\lesssim W/X`$ saves a power.

This contradicts (9), since $`w\le1+2\sigma+E-c-D`$ gives

```math
2w-(1-\sigma-c')\le1+5\sigma+3E-c-2D
  \le -1+3\beta<-\gamma_1.
```

For the penultimate inequality use the same alternatives on $`E`$ as above. They give upper bounds $`-1+3\beta-\sigma`$ and $`-2+4\beta`$, respectively.

## 2. Mixed four-step paths

Suppose now $`d<1+\sigma-2t`$. Select a common dyadic band of left degrees in $`A`$, preserving the full exponent of its edge count. With $`P^s`$ middle vertices of degree $`P^j`$, up to subpowers, we have

```math
s\le k,\qquad s+j=k-2t-d+\theta,\qquad j\ge1+\sigma-2t-d>0.
```

Use $`J=j+\rho`$. Then

```math
s+J=r+l+\theta,\qquad J\ge1-t+c+e\ge1+\sigma. \tag{15}
```

Apply [Candidates §§1–2](../active-lifts/candidates.md#1-the-records) with $`A`$ in the middle and $`U`$ for the endpoints. Each middle vertex has $`\asymp_*P^J`$ legs, using (12), with $`p\ne q`$. The two legs on a path have four distinct primes. The degree conditions hold since $`\rho\ge 2t>t`$ and (15) gives the needed identity. The rank parameter satisfies

```math
g=s+2J-2r=2(l+\theta)-s\ge4-2\beta-k>\max(0,3+\beta-k).
```

Thus the rank-two count applies as in §1. Take

```math
W\lesssim P^{4-g},\qquad W^2/T\lesssim P^\gamma,\qquad
\gamma=5\beta_0<1.50,\qquad \omega=\gamma-1
\tag{16}
```

by $`k-3+5\beta\le5\beta_0`$ from (4).

A rational candidate $`x=n/b`$ at $`u`$ is in lowest terms with $`1\le b\lesssim W`$, $`|n-bu|\lesssim W/T`$. It matches a leg if

```math
p\nmid b,\qquad x\equiv z=(I-J_p)/q\bmod p. \tag{17}
```

If at $`\gtrsim P^s`$ vertices one can choose one candidate each matching $`\gtrsim P^J`$ legs, [Candidates §4](../active-lifts/candidates.md#4-corresponding-right-values) gives (13) at $`\gtrsim P^{s+j}`$ edges of $`A`$, with rational values of height $`\le P^7`$. Some right vertex has $`\gtrsim P^\theta`$ such edges since there are at most $`\lesssim P^{k-2t-d}`$ right vertices. The multiplicity per right label is $`\lesssim P^\sigma`$, so this contradicts the exclusion at (13).

We are therefore in the other conclusion of [Candidates §2](../active-lifts/candidates.md#2-a-candidate-on-two-legs). There are $`\gtrsim P^{s+2J}`$ retained paths each giving a candidate matching both its legs. The [pairing lemma](pairing.md) applies by (15)–(17), since $`\theta\ge1`$, $`\rho\ge2t\ge1/2`$ and $`\omega<1/2`$. It gives precisely the single-candidate conclusion just excluded. This finishes the mixed case.
