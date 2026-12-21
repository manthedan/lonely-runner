# Coefficient prediction at a moving displacement scale

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

The [fractional switch](../fractional-switch/README.md) tests predictions of a coefficient divisor when three quantities exceed fixed powers of $`N`$. We extend the method down to a common displacement as small as $`\exp((\log N)^\eta)`$ for arbitrary fixed $`\eta>0`$. For a full coefficient we can test short lists separately at each dyadic size. In a partial prediction we also allow one to reveal a divisor of a different coefficient.

## 1. Two divisors

Use at most $`C N`$ distinct positive integer labels bounded by $`N^C`$, with $`C`$ fixed and $`N\to\infty`$. At uniform time $`t`$ modulo one a hit at $`x`$ has an integer $`n_x`$ with $`|xt-n_x|\le T/N`$, for fixed $`T>0`$. Use a common real lift of time. Take three hits with distinct centers $`n_v/v`$, ordered as $`x,y,z`$ with $`x\ge\max(y,z)`$. Let

```math
a x+b y+c z=a n_x+b n_y+c n_z=0,\qquad c>0
```

give their primitive integer normal. Write

```math
\begin{aligned}
  g&=(x,y), &G&=(x,y,z),& u_b&=(x,z)/G,& u_c&=g/G,\\
  b_*&=|b|/u_b,&c_*&=c/u_c,& W&=x/(Ng),& D_{xy}&=(x n_y-y n_x)/g.
\end{aligned}
```

Here parentheses on integers denote greatest common divisors. In particular $`b_*,c_*`$ are positive integers. The common displacement

```math
d=(|D_{xy}|,|D_{xz}|,|D_{yz}|)
```

satisfies $`|D_{xy}|=c_*d,\ |D_{xz}|=b_*d`$ by [Prime gap (1)](../prime-gap/README.md#1-statement).

Fix $`0<\eta,\delta<1`$ and $`A\ge1`$. Use the bands

```math
R=2^{2^k},\qquad R\le d<R^2,\qquad L=\log R
```

for integers $`k\ge1`$. At the scale in question require

```math
\log d\ge(\log N)^\eta. \tag{1}
```

Consider divisors $`B_0\mid b_*,\ D_0\mid c_*`$ and put $`C_0=b_*/B_0`$. Assume

```math
C_0,D_0\le d^A,\qquad
B_0\ge d^\delta,\qquad
c_*/D_0\ge d^\delta,\qquad dD_0/C_0\ge d^\delta. \tag{2}
```

For each $`x,y,D_0,R`$ prescribe a list of predictions of $`B_0`$. We also count as correct any guess of $`B_0 U`$ with an arbitrary integer $`1\le U\le\exp(L^\kappa)`$. A dyadic interval is $`[2^j,2^{j+1})`$, $`j\in\mathbb Z`$.

**Theorem 1.** Fix $`\kappa=10^{-6}`$. The probability of any triple and divisor choices as above with $`B_0`$ predicted by its list tends to zero in each of the two settings below.

1. Each list has at most $`L^\kappa`$ entries.
2. Each list has at most $`L^\kappa`$ entries per dyadic interval. For each $`x,R`$ require $`D_0/C_0`$ to lie in a prescribed union of at most $`L^\kappa`$ dyadic intervals.

The theorem permits $`D_0=C_0=1`$ and also permits both of these divisors to be large. No assumption is made on the additive energy or location of the labels. The bound extends to expected restricted scores whenever the sum of nonnegative scores is uniformly integrable and supported on the hits in question.

## 2. Full coefficients

**Corollary 2.** Suppose (1) and

```math
\log c\ge(\log N)^\eta.
```

At each $`x,y,R`$ prescribe at most $`L^\kappa`$ guesses of $`|b|`$ per dyadic interval. The probability of capturing any such triple tends to zero.

This includes all the shorter coefficients of fixed positive exponent when the common displacement satisfies (1), even if $`\log d/\log N\to0`$. We do not settle the case of bounded displacement or unrestricted concentration on a grid.

For the deduction see [the preparation](preparation.md). [The weights](weights.md) give the modified pairing. [Recovery](recovery.md) estimates the choices at the output using moments of divisors restricted to a range of primes. The calculation uses [a fixed-scale switch](../fractional-switch/switch.md) as a finite identity. [Finite checks](checks.md) accompany the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
