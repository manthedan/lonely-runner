# Summing over common denominators

[Main results and proof index](README.md)

## 1. Hits seen from one row

At a fixed lifted row $`m`$ count the remaining legs by endpoint approximation. For each integer $`1\le d\lesssim P^4`$, let $`N_m(d)`$ count the legs satisfying

```math
|d u-a|\lesssim P^{-A},\qquad
(a,d)=1,\qquad (h,d)=1 \tag{10}
```

for some integer $`a`$. Fix the slack so the assigned values from [Cycle Digits, Transport](../cycle-digits/transport.md#1-assigned-lifts) all satisfy the size and approximation bounds. We claim

```math
\sum_d N_m(d)^2\lesssim P^{4-2A+2J}. \tag{11}
```

For two legs with distinct $`q,q'`$, drop the coprimality requirements and use nonnegative trigonometric majorants. The indicator of $`\|d u\|\lesssim P^{-A}`$ is bounded above by

```math
\frac{4}{H^2}\left|\sum_{j_0=1}^H
e(j_0 d u)\right|^2
```

with $`e(t)=\exp(2\pi i t)`$ and $`H\asymp_*P^A`$ chosen with $`H`$ times the width at most $`1/10`$. All Fourier coefficients are nonnegative and $`\lesssim P^{-A}`$. Sum over $`d\in\mathbb Z`$ using a majorant of its range whose Fourier transform is nonnegative, $`\lesssim P^4`$ and supported in $`\|\theta\|\lesssim P^{-4}`$. For example use the weight

```math
4\left(\frac{\sin(\pi d/L)}{\pi d/L}\right)^2
```

with $`L\asymp_*P^4`$ at least four times the upper endpoint, using value four at zero. Its Fourier series is the periodic triangle of height $`4L`$ on $`[-1/L,1/L]`$, by integrating this triangle to obtain the coefficients. Expanding the two trigonometric majorants thus bounds the distinct-$`q`$ contribution by $`\lesssim P^{4-2A}`$ times the count of [Lemma 2](resonance.md#1-reduction-to-fractions), as required.

For equal $`q`$ use Cauchy over the subpower many choices of the first edge at fixed $`m,q`$. Thus we may require the same first edge in both legs. With second branch $`I_2`$ let

```math
b=h a-I_2 d.
```

Then $`|d v-b|\lesssim P^{1-A}`$ since $`h u-v=I_2+O(P^{o(1)}/X)`$. Also $`(b,d)=1`$ by (10) and $`b\equiv-I_2 d\bmod h`$. At a common right vertex both second edges therefore give the same $`b`$ whenever both legs are counted.

The area exponent in $`(d,b)`$ is $`5-A`$. If the second labels are distinct, the congruences have joint index $`\asymp_*P^2`$, giving at most $`\lesssim P^{3-A}`$ primitive points by triangulation or primitivity. If $`h=h'`$ we get $`\lesssim P^{4-A}`$ and $`I_2`$ is fixed modulo $`h`$ by the other branch. This leaves only subpower choices for the second leg after fixing the first. The total is

```math
\lesssim P^{j+2\rho+3-A}+P^{J+4-A}.
```

Both terms fit (11), since $`1+j\ge A`$ and $`J\ge A`$.

## 2. A second moment for assigned positions

Keep the cycles and the chosen leg position in [Legs §1](legs.md#1-their-contribution-to-the-cycle-count) after the three deletions. We may require every endpoint row $`u`$ in use to receive $`\gtrsim P^J`$ remaining legs, without any requirement on a denominator. Indeed the discarded legs can be made a sufficiently small subpower fraction of $`P^{2+k+J}`$ by selecting a corresponding lower cutoff, using $`\lesssim P^{2+k}`$ possible endpoints. Apply the per-leg cycle bound of that section.

At one such endpoint assigned denominator $`d`$ in one of these cycles, the incoming legs with $`h\mid d`$ number $`\lesssim P^\rho`$ by the label bound at $`u`$ and the bounded number of prime divisors in this range. Thus $`\gtrsim P^J`$ legs into this row satisfy (10). They need not be compatible with the assignment in the sense of Cycle Digits.

Let $`Z_{r,p}(d)`$ count the distinct lifted endpoints used in this position at denominator $`d`$. By Cauchy over the $`\lesssim K`$ rows $`m`$ in each system and by (11),

```math
\begin{aligned}
  P^J Z_{r,p}(d)&\lesssim\sum_{m} N_m(d),\\
  \sum_d Z_{r,p}(d)^2&\lesssim K^2 P^{4-2A}
    \asymp_* P^{20/3}.
\end{aligned}
```

Each such lifted endpoint determines the original assignment in the first projection, since $`d`$ and $`u`$ determine the numerator uniquely. Thus $`n_{r,p}(d)\lesssim Z_{r,p}(d)`$, and summing over systems proves (1).

Moreover one assigned original row and the system determine the lift up to subpowers. Indeed $`p`$ times its lifted numerator is the given numerator modulo $`d`$ by [Cycle Digits, Moves §1](../cycle-digits/moves.md#1-how-many-moves-start-at-one-assigned-row), and $`p`$ is coprime to $`d`$. This fixes the lifted row modulo one to within $`\lesssim1/T`$, so use the local bound. Consequently each assigned row in that position in a given system supports only $`\lesssim P^{4/3}`$ transfers by [Cycle Digits, Lemma 3](../cycle-digits/degrees.md#2-two-orientations-at-each-row).

For any set of $`M`$ triples $`(r,p,d)`$ the number of transfers is now $`\lesssim P^{4/3}\sqrt{M P^{26/3}}`$ by (1). This gives the list assertion at once, with a saving $`P^{\eta/2}`$ up to subpowers. Among the $`\lesssim P^6`$ possible triples retain those supplying at least a sufficiently small subpower fraction of $`P^{8/3}`$ transfers each. This still gives $`\gtrsim P^{26/3}`$ transfers. There must therefore be $`\gtrsim P^6`$ triples in use and $`n_{r,p}(d)\gtrsim P^{4/3}`$ there. By (1) we may require $`n_{r,p}(d)\lesssim P^{4/3}`$ as well for $`\gtrsim P^6`$ of them. This proves Theorem 1.
