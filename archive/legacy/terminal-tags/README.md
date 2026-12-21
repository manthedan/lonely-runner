# A prime tag near the full multiplier scale

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We extend the estimate for [small prime tags](../transverse-tags/README.md) to primes near the full multiplier scale. The new graph argument counts pairs of edges at one input and limits the number of reduced fractions near each output. It also applies with an assignment exclusion given only on the outputs.

## 1. A graph statement

Use polynomial scales as $`N\to\infty`$ and $`\lesssim,\gtrsim,\asymp_*`$ for estimates up to uniform $`N^{o(1)}`$ factors. Take $`Y=DT`$ and $`J B^2=W D^2`$ with

```math
N^\epsilon\le B\lesssim D,\qquad
W\le D^2 N^{-\epsilon},\qquad W D/T\le N^{-\epsilon}
```

for some fixed $`\epsilon>0`$. Use $`\lesssim J`$ inputs $`y`$ and $`\lesssim W`$ outputs $`w`$ on the circle at respective spacings $`\gtrsim 1/Y`$ and $`\gtrsim 1/T`$. Take the edges

```math
\|p y-w\|\lesssim 1/T,\qquad
D\le p\le2D\quad(p\ {\mathrm{prime}}).
```

Here $`\|\cdot\|`$ is distance to the nearest integer. For a set of $`\lesssim K`$ points at spacing $`\gtrsim1/X`$ the assignment bound means that, for some fixed $`c>0`$, every finite union of families of arcs of radius $`U/X`$ around all fractions of denominator $`q`$ contains at most $`\lesssim N^{-c}(K+\sum qU)`$ points. Sum over the chosen pairs $`(q,U)`$ with $`q\ge1`$ integral and $`U\ge1`$.

**Theorem 1.** If either the inputs or the outputs obey the assignment bound at their respective parameters, the number of edges cannot be $`\gtrsim JB`$.

See [the proof](forward.md). We use the [tail bound for raw counts at distinct centers](../raw-center-tail/tail.md#1-statement) to pass from rational approximations at pairs of outputs to one low-cost cover on both sides.

## 2. An angular estimate

Fix $`\epsilon>0`$ and take polynomial scales with

```math
N^\epsilon\le D\le P,\qquad h\ge1,\qquad
P^2\le N^{1-\epsilon},\qquad hP^2\le D^4 N^{-\epsilon},
  \qquad Y=Nh,\quad X=YP,\quad K=hP^2. \tag{8}
```

Take any set $`\mathcal P`$ of primes from $`[D,2D]`$. Use at most $`N`$ positive integer labels $`v\le Y`$, all different and prime to every $`p\in\mathcal P`$. Put

```math
F(s)=N^{-1}\sum_v c_v e^{2\pi i v s},
  \qquad |c_v|\le1.
```

Take a measurable subset $`E`$ of the circle such that every union $`\mathcal C`$ of the families of arcs in §1 satisfies

```math
|E\cap\mathcal C|\lesssim N^{-c}\frac{K+\sum qU}{X}
```

for some fixed $`c>0`$.

**Theorem 2.** For any union $`\mathcal Z`$ of $`\lesssim K/D^2`$ arcs of length $`\lesssim D/X`$ and any measurable coefficients $`|b_{p,m}(z)|\le1`$ we have, for some fixed $`\xi>0`$ and all sufficiently large $`N`$,

```math
\int_E\max_{\substack{p\in\mathcal P\\pt\in\mathcal Z}}
  \left|\sum_{m\asymp_*P,\ p\nmid m} b_{p,m}(pt) F(mt)\right|dt
  \le N^{-\xi} P/N. \tag{9}
```

The maximum is zero when no prime is eligible. Multipliers are integers in a common range, with $`|m|`$ used for size comparisons.

This includes $`D=P`$ whenever $`h`$ is smaller than $`P^2`$ by a fixed power. For instance if $`P=N^\alpha`$, $`Y=N^\mu`$ and $`0<\alpha<1/2`$, then it applies at every fixed $`1+\alpha<\mu<1+2\alpha`$. [The transfer](transfer.md) includes the discrete estimate and extensions with prime-dependent exclusions on labels. The result does not by itself treat a third angular factor or settle the single-grid or Lonely Runner problems.

See [the finite checks](checks.md).

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
