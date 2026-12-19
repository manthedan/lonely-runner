# Rational approximations after removing one center

[Theorem and notation](README.md#1-theorem) · [Target times](transfer.md)

## 1. A large fraction of a grid

Write

```math
F(t)=\frac1N\sum_{v\in V} e(vt),\qquad
e(x)=\exp(2\pi i x).
```

For each integer $`q\ge1`$, let $`F_q`$ have the same form with coefficients depending on the label and $`q`$, each of magnitude $`\lesssim1`$. Assume there is a family of integers $`q\in[Q,2Q]`$, with $`Q`$ polynomially bounded in $`H`$. For each use a nonzero integer $`m=m_q`$ and put $`r=q/(q,m)`$. Suppose $`1\le U\lesssim h L^2`$ and

```math
\sum_{a\bmod q}\int_{|u|\lesssim U}
|F_q(m a/q+u/Y)|^2\,du
\gtrsim q U. \tag{4}
```

Here all subpower ranges have common bounds throughout the family.

Then there are at most subpower many different $`r`$. Moreover, if even one of them satisfies $`r U\gtrsim h`$, a translated arithmetic progression of length $`\lesssim N`$ contains $`\gtrsim N`$ labels.

Indeed majorize the integral with a smooth weight at scale $`U H^{o(1)}`$ covering its range. Expand the square and complete the residue sum. By rapid Fourier decay and $`U\lesssim h L^2\ll Y`$, the lower bound forces $`\gtrsim N^2`$ ordered pairs with

```math
r\mid(v-w),\qquad |v-w|\lesssim Y/U.
```

The diagonal is negligible and the divisor bound gives the first assertion by summing over distinct $`r`$. For the second fix one $`w`$ furnishing $`\gtrsim N`$ choices of $`v`$. These lie in a translated progression of length $`\lesssim 1+Y/(U r)\lesssim N`$.

## 2. Assignments

Call an assignment at scales $`X,K`$ a measurable choice of one representation

```math
s=a/q+u/X\bmod1,\qquad (a,q)=1,\qquad q\in\mathcal D
\tag{5}
```

per point on some set of measure $`\gtrsim K/X`$, where

```math
\mathcal D\subseteq[Q,2Q],\quad |u|\asymp_* U,\quad Q,U\ge1,\quad
Q U\lesssim K,\quad \#\mathcal D\lesssim K/(Q U).
```

When $`U\lesssim1`$ allow all $`|u|\lesssim1`$. The angle and the real coordinate $`u`$ on each fraction have measures related by $`du=X\,ds`$. In both uses below we have $`K/X=o(1)`$.

**Lemma 3.** Under the absence of translated progressions in [§1 of the theorem](README.md#1-theorem), the following assignments are impossible, including along subsequences.

* $`X=Y,\ K=h`$, with $`|F(s)|\gtrsim1`$.
* $`X=Y L,\ K=h L^2`$ with $`s\in S`$ as in [Lemma 2](transfer.md#1-target-times), when $`L`$ grows by a fixed power.

For the first case, total $`du`$ measure $`\gtrsim h`$ must come from $`\gtrsim h/(QU)`$ denominators with $`\gtrsim q U`$ each, since the maximum per denominator is $`\lesssim q U`$. Thus (4) holds with $`F_q=F,m=1`$. This forces $`Q U\gtrsim h`$ and then a forbidden progression by §1.

## 3. Choosing the label weights

For the second case take limits of exponents along a subsequence. If $`U`$ grows by a positive power put $`V_q=V`$. If $`U\lesssim1`$, instead put

```math
V_q=\{v\in V:(q,v)\le B_1 q/L\} \tag{6}
```

with a sufficiently large common subpower $`B_1`$. Here $`(q,v)`$ means the gcd. At $`s=a/q+u/(Y L)`$, any hit at radius $`1/L_*`$ has

```math
\|a v/q\|\le 1/L_*+|u|/L\le B_1/L.
```

If $`q\nmid v`$, this forces (6). If $`q\mid v`$ the hit is necessarily at center $`a/q`$ in the indicated lift, since $`|u|/L=o(1)`$ and $`1/L_*=o(1)`$. Thus at least $`K_0/2`$ hits survive on $`V_q`$, since the count at $`s`$ allowed removal of a most populated center. In both cases the surviving count times $`L_*/N`$ tends to infinity.

Use $`F_q`$ for the sum on $`V_q`$ with coefficients one. Take $`\phi`$ a smooth compactly supported function with $`\widehat\phi`$ nonnegative everywhere and bounded below by a positive constant on $`[-1,1]`$. One may convolve a nonzero even nonnegative smooth bump of support in $`[-1/10,1/10]`$ with itself. Poisson summation gives, for every assigned point,

```math
\sum_{m\ne0}\phi(m/L_*) F_q(m s)\gg1, \tag{7}
```

since the term at zero costs at most a constant.

The weights in $`F_q`$ have an expansion

```math
1_{v\in V_q}=\sum_{d\mid q}\lambda_{q,d}1_{d\mid v}
  \quad(v\in V),\qquad |\lambda_{q,d}|\lesssim1
\tag{8}
```

by Möbius inversion on the gcd. To reduce (7) to one smooth dyadic band, take a smooth partition for $`|m|\ge1`$ and fix the sign and a band $`|m|\asymp L_0`$ retaining an absolute lower bound $`\gtrsim1`$ on portions of total $`du`$ measure $`\gtrsim K`$. Write the resulting multiplier as $`\psi(m/L_0)`$ with fixed compact support away from zero and all fixed derivatives bounded, using $`L_0\ll L_*`$. We claim $`L_0\asymp_* L`$.

Indeed, write $`F^{(d)}`$ for the sum over $`v\in V`$ divisible by $`d`$. The circle integral of the square of the **absolute value** of the selected band with its assigned label weights is bounded by

```math
\lesssim\sum_{d\le 2Q}\int
  \left|\sum_m\psi(m/L_0) F^{(d)}(m s)\right|^2 ds
  \lesssim L_0/N.
```

In the first inequality expand (8) and use Cauchy–Schwarz over divisors of each assigned $`q`$, using just one assignment per angle. In the second use Parseval, the subpower multiplicity of each nonzero frequency $`mv`$, and the divisor bound at each label $`v`$. Comparison with the measure $`\gtrsim K/X=L/N`$ proves the claim.

## 4. A single ordinary test

We apply the one-position alternatives of [Assigned angles §§2–4](../assigned-angles/assignment.md#2-character-decomposition) with the band selected above. In the notation there the multiplier scale $`M`$ is $`L_0`$, with harmless subpower changes in $`X,K`$ and in the offset scale since $`L_0\asymp_* L`$.

On a further restriction still of $`du`$ measure $`\gtrsim K`$, we obtain one of the following.

1. For some actual multiplier at each assigned point,

```math
|F_q(m s)|\gtrsim1,\qquad
|m|\asymp_* L,\qquad (m,q)\asymp_* L. \tag{9}
```

2. We have $`U\lesssim1`$ and, for some divisor $`b\mid q`$ at each assigned point,

```math
\frac Lq b\mu_{q,b}\gtrsim1,\qquad
\mu_{q,b}=\frac{\#\{v\in V_q:b\mid v\}}{N}. \tag{10}
```

We spell out why that argument applies with these label weights. Choose its fixed small scale parameter below the limiting exponent of $`L`$ and below $`\epsilon`$. Use only the ordinary test, with $`P_0=1`$ in (4) there. No weighted term or deletion of primes occurs. All splitting and transform estimates in its §2 are for one $`q`$ at a time, so (6) there uses exactly $`\mu_{q,b}`$ in place of $`\mu_b`$. Fixed bounded factors on labels introduced by the Taylor expansion for bounded real offsets change these bounds by at most subpowers and are independent of $`q`$. Denote the multiplier gcd by $`g`$ in place of the letter $`d`$ in that proof, reserving $`d`$ for (8) here. Short remaining length immediately gives (9).

At a remaining length growing by a fixed power, in [the dual completion](../assigned-angles/assignment.md#3-completing-a-dual-sum) use (8) here. The left side in (9) there is $`\asymp_* L^2`$ up to the indicated lower-bound loss. Its right side before completion can be bounded by

```math
\lesssim\sum_{d\le2Q}\frac1Y
\sum_{x\in\mathbb Z}\Psi(x/Y)|\mathcal L_{d,x}|^2.
```

Indeed the functional at $`x`$ is the sum over $`d\mid x`$ of those with the tests $`a_{q,g}`$ multiplied by $`\lambda_{q,d}1_{d\mid q}`$. Apply Cauchy–Schwarz to the subpower number of divisors at each $`x\ne0`$, then enlarge each sum to all $`x`$, using $`\Psi`$ smooth nonnegative supported away from zero and at least one on $`[1/2,1]`$. These modified tests define $`\mathcal L_{d,x}`$.

For the equal rational parts the sum over $`d`$ of the modified tests' squared norms is $`\lesssim1`$ by the divisor bound at $`q`$. The same spectral cutoff and adjoint norm argument therefore gives the same saving over $`L^2`$ as before. For unequal rational parts the bound (7) there still holds up to subpowers for each modified test. At fixed $`q,q'`$ summing over $`d\mid(q,q')`$ costs subpowers. Thus the estimate for unequal parts is unchanged up to subpowers as well, with $`L^2/N`$ saving a fixed power. This proves the same exclusion for the nonexceptional spectrum.

Apply [the exceptional value argument](../assigned-angles/assignment.md#4-consequences-of-large-exceptional-values). Its hypotheses on the single ordinary position have all been checked above. In detail, the output at a single exceptional entry, after taking the spectral tolerance to zero as there, forces

```math
f U\lesssim (L_0/g)^2,\qquad
(L_0/q)\max_{b\mid q} b\mu_{q,b}\gtrsim\sqrt{U/f}
```

with character conductor $`f`$. Outside the low-frequency principal exception, (4) there would give $`L_0/g\lesssim (L_0/g)^{3/4}`$, contrary to the remaining length growing by a fixed power. The low-frequency principal exception gives $`f=1`$, $`U\lesssim1`$. This is (10).

## 5. Contradiction

In either case, we have $`\gtrsim K/(QU)`$ denominators with $`\gtrsim Q U`$ measure each, as in §2. In the first case, for each such $`q`$ there are at most subpower many choices of $`m`$ by the gcd condition in (9). Retain one choice having $`\gtrsim q U`$ measure. On substituting $`m s=m a/q+(m/L)u/Y`$ this gives (4), since $`|m|/L\asymp_*1`$. There are at most subpower many values of $`q/(m,q)`$, and thus $`\lesssim L`$ values of $`q`$. Hence $`Q U\gtrsim h L`$ and $`r U\gtrsim h`$ with $`r=q/(m,q)`$. This contradicts §1.

In the second case $`U\lesssim1`$, so the restriction (6) is in force. Any qualifying $`b`$ satisfies $`b\lesssim q/L`$ by that restriction. By (10) this forces $`\mu_{q,b}\gtrsim1`$ and $`b\asymp_* q/L`$. There are at most subpower many possible $`b`$, since the unrestricted counts of multiples sum to $`\lesssim N`$ by divisors. Thus there are again at most $`\lesssim L`$ possible $`q`$, being multiples of such $`b`$ with $`q/b\asymp_* L`$. Consequently $`Q\gtrsim h L`$ and $`b\gtrsim h`$. The labels counted by $`\mu_{q,b}`$ now lie in a progression of length $`\lesssim N`$, another contradiction. This proves Lemma 3.
