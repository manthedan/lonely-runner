# Removing large individual terms on a translated progression

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

When the labels lie on a short translated progression, a multiplier sum can concentrate near rational points associated with the step. We show that the part made of small individual terms, using a smooth cutoff, still has a power saving unless the progression lies in a short grid starting at zero. This also gives a version for arbitrary lists by taking the cutoff on separate sublists.

## 1. Setup

Write $`\lesssim`$ and $`\asymp_*`$ for comparisons allowing subpower factors, uniform in each instance. Use the exponent $`\alpha>4/11`$ of [Active Lifts](../active-lifts/README.md#1-results), with $`\alpha<.37`$, and fixed $`C>3`$, $`0<\gamma<1`$. Assume

```math
H^{1/\alpha}\le N\le H^C,\qquad
H^\gamma\le M\le H,\qquad
1\le h\le H,\qquad Y=Nh.
```

Let $`V\subset[Y/2,Y]`$ have at most $`N`$ positive integer labels. For each $`B\subset V`$ take

```math
F_B(s)=\frac1N\sum_{v\in B} c_v e(vs),\qquad
e(t)=\exp(2\pi i t),\quad |c_v|\lesssim1,
  \qquad
G_B(t)=\sum_m\psi(m/M)F_B(mt).
```

The coefficients may be complex. Let $`\psi`$ be smooth with common compact support away from zero and each fixed derivative bounded by a subpower.

Define $`Z_B`$ to be the part of $`G_B`$ on labels divisible by $`q`$ on each arc

```math
t=a/q+u/(Y M)\bmod1,\qquad (a,q)=1,\quad
1\le q\le h M H^\eta,\qquad |u|\le H^\eta,
```

and zero elsewhere, where $`0<\eta<\min(1/20,\gamma)/4`$ is fixed. The arcs are disjoint by the scale assumptions.

Fix a smooth real function $`0\le\vartheta\le1`$ on $`[0,\infty)`$, equal to one on $`[0,1/4]`$ and zero on $`[1,\infty)`$. Write

```math
T_\xi(z)=z\vartheta(H^{2\xi}|z|^2),\qquad
L_{B,\xi}(t)=\sum_m\psi(m/M)T_\xi(F_B(mt)).
```

Thus the small-value part keeps individual values at most $`H^{-\xi}/2`$ unchanged and deletes those of magnitude at least $`H^{-\xi}`$. In particular $`|T_\xi(z)|\le\min(|z|,H^{-\xi})`$, and as a function on the real plane its first derivative is bounded uniformly. Also $`T_\xi(e(t)z)=e(t)T_\xi(z)`$.

## 2. Results

**Theorem 1.** Suppose $`b\in V`$ and $`g\ge1`$ is an integer with

```math
V\subset\{b+g x:x\in\mathbb Z,\ |x|\lesssim N\},\qquad
g\lesssim h,\qquad (g,b)\le h H^{-\kappa} \tag{1}
```

for some fixed $`\kappa>0`$. For every sufficiently small fixed $`\xi>0`$, there is a fixed $`\delta>0`$ such that eventually

```math
\Pr\{|L_{V,\xi}(t)|+|Z_V(t)|\ge H^{-\delta}\}
  \le H^{-\delta} M/N \tag{2}
```

for uniform $`t\bmod1`$. The saving $`\delta`$ can be taken uniform on any closed interval of such $`\xi`$.

Here the ordinary grid containing the whole progression has step $`(g,b)`$, which can be much smaller than $`g`$. In (1), $`h/(g,b)`$ grows by a fixed power. This is used either in the average over inverse branches or in the continuous offset integral.

**Theorem 2.** Suppose instead that for some fixed $`\kappa>0`$,

```math
|V\cap d[1,N H^\kappa] |<N H^{-\kappa}
  \quad\text{for all integers }d\ge1. \tag{3}
```

Here $`d[1,D]=\{d n:1\le n\le D,\ n\in\mathbb Z\}`$. Let $`\tau>0`$ be arbitrarily small but fixed. Then $`V`$ has a partition $`\mathcal B`$ with at most $`H^\tau`$ parts and with exponents $`\xi_B\in(0,\tau)`$ taking at most two fixed values, such that

```math
\Pr\left\{\left|\sum_{B\in\mathcal B} L_{B,\xi_B}(t)-Z_V(t)\right|
  \ge H^{-\delta}\right\}
  \le H^{-\delta} M/N \tag{4}
```

eventually for some fixed $`\delta>0`$. The partition and exponents can be chosen independently of the coefficients, profiles and multiplier scale $`M`$ in the indicated range.

The terms outside the small-value part have sum

```math
P(t)=G_V(t)-\sum_{B\in\mathcal B} L_{B,\xi_B}(t).
```

They satisfy

```math
\int_{\mathbb T}|P|^2\lesssim H^{2\tau}M/N. \tag{5}
```

Each term uses an individual value $`|F_B(mt)|>H^{-\tau}/2`$. The list of sublists is common to every multiplier.

## 3. Proof guide and checks

[Sampling and widths](sampling.md) converts a hypothesis of large small-value sum to an assignment near fractions of a controlled scale. The shift of the progression enters through a phase and the projection of time to its step. [The square estimate](square.md) sums over these fractions and uses either the integral or the modular part of the phase. This proves Theorem 1. [Partitioning the list](partition.md) proves Theorem 2 and explains the uniformity.

With Python 3.10 or later and assertions enabled, run

~~~sh
python3 -IB check.py
~~~

The [checks](check.py) exercise 120,744 denominator lifts, 9,149 spacings, 144,900 branch sums, 540 frequency square comparisons and 39,304 choices of three multipliers.

These estimates concern level sets and do not determine the absolute cubic integral. The general single-grid assertion and the Lonely Runner conjecture remain open.

OpenAI Codex and collaborating AI agents developed these proofs and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
