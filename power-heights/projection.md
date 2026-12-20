# Rational assignments for the two tests

[Main results and proof index](README.md)

Use the [tests in Fourier §3](fourier.md#3-reduction-at-saturation) with $`0<[L]\le\alpha`$, but assume only absence of a translated arithmetic progression of length $`\lesssim N`$ containing $`\gtrsim N`$ labels. Put

```math
X=Y L,\qquad K=h L^2.
```

## 1. Statement

An assignment is a measurable choice

```math
t=a/q+u/X \bmod1,\quad (a,q)=1,\quad q\in\mathcal D,
```

on a set of measure $`\gtrsim L/N`$, with

```math
\mathcal D\subset [Q,2Q],\quad
|u|\asymp_* U,\quad Q,U\ge1,\quad Q U\lesssim K,\quad
\#\mathcal D\lesssim K/(Q U). \tag{18}
```

If $`U\lesssim1`$, allow all $`|u|\lesssim1`$.

**Lemma.** No assignment exists on a set supporting one of the two tests. For the ordinary test we need only $`|G|\gtrsim1`$ and, if $`U\lesssim1`$, the lower bound $`\gtrsim1`$ also for $`G`$ in absolute value after omitting the multiples of the assigned denominator $`q`$.

Indeed if the ordinary test holds as defined, the extra bound when needed is part of it for $`q\le h M N^\theta`$ since the point belongs to the corresponding arc. Otherwise the omitted part costs $`O(M h/q)=O(N^{-\theta})`$.

## 2. Reduction to a single band

We use [Joint large values, Assignments §§3–5](../joint-large-values/assignments.md#3-choosing-the-label-weights). We detail the applicable ranges because the hypotheses on $`h,L`$ have changed. Pass to limits of exponents so $`U`$ is either subpower or grows by a fixed power.

If $`U\lesssim1`$ retain only the labels

```math
V_q=\{v\in V:(q,v)\le B_1 q/L\} \tag{19}
```

for a sufficiently large subpower $`B_1`$. For the ordinary test any label not divisible by $`q`$ and omitted has $`\|a v/q\|>B_1/L`$. By Poisson summation its contribution is negligible after choosing $`B_1`$ large enough to absorb the offset and the rapidly decaying tail, as in [the residual bound for comparable scales](../wiener-cubics/residual.md#3-rational-assignments). All multiples of $`q`$ are omitted. Thus the absolute lower bound persists. For the hit test every label with a hit and not divisible by $`q`$ satisfies (19) for a suitable $`B_1`$, and all hits on multiples of $`q`$ have the common center $`a/q`$ in the indicated lift. Thus the positive test (17) still holds after restriction. If $`[U]>0`$, instead take $`V_q=V`$ throughout.

In either case we may work on a subfamily of the same order of measure up to subpowers with a single smooth multiplier band at $`|m|\asymp L_0`$, $`L_0\asymp_*L`$, where $`\asymp`$ indicates fixed factors. For the ordinary test take $`L_0=L`$. For the hit test use smooth dyadic splitting in (17). Some band contributes $`\gtrsim1`$ in absolute value on measure $`\gtrsim L/N`$.

To verify $`L_0\asymp_*L`$ in this application, expand the cutoff (19) as

```math
\sum_{d\mid q,\ d\mid v}\lambda_{q,d},
  \qquad |\lambda_{q,d}|\lesssim1 \tag{20}
```

by Möbius inversion. This includes the case of no cutoff. The square integral of this band on the assigned set is at most $`N^{o(1)}L_0/N`$ by Cauchy over $`d`$ and Parseval on each term. In detail, after Cauchy enlarge the integral for each $`d`$ without its $`\lambda_{q,d}`$ to the entire circle. Nonzero frequencies $`mv`$ have subpower multiplicity and each $`v`$ has subpower many divisors. Comparison with the lower bound proves the claim.

## 3. Transformed tests

The [single ordinary test](../joint-large-values/assignments.md#4-a-single-ordinary-test) now gives, on a further restriction of measure $`\gtrsim L/N`$, one of the following:

* For an actual multiplier at each point,

```math
|F_q(mt)|\gtrsim1,\quad |m|\asymp_*L,\quad (m,q)\asymp_*L,
  \qquad F_q(s)=N^{-1}\sum_{v\in V_q}e(vs).
```

* We have $`U\lesssim1`$ and for some $`b\mid q`$ at each point

```math
\frac L q b \mu_{q,b}\gtrsim1,\qquad
\mu_{q,b}=N^{-1}\#\{v\in V_q:b\mid v\}.
```

Here is the verification with the changed scales. The cited argument uses [the unit and real transforms and completion](../assigned-angles/assignment.md#2-character-decomposition), ordinary test only, with multiplier scale $`L_0`$ and $`X,K,U`$ differing by at most subpowers from those there. Write $`g=(m,q)`$ for the multiplier gcd and $`T=L_0/g`$ for the remaining length, fixing a dyadic range for each. At subpower $`T`$ the first alternative follows directly. At positive exponent choose a fixed integer $`j`$ with $`T^j\gtrsim K`$. The transform bounds (4)–(6) of the reference are pointwise or per denominator for polynomial scales. Use $`P_0=1`$ in its (4). The labeled input on each modulus uses exactly $`\mu_{q,b}`$ by restricting as in (19).

For clarity, the two requirements on scales in [the completed dual estimate](../assigned-angles/assignment.md#3-completing-a-dual-sum) hold here.

* $`U\lesssim K=o(Y)`$ since $`K/Y=L^2/N`$.
* At fixed small spectral tolerance $`\rho>0`$ in powers of $`N`$, the unequal rational parts cost

```math
\lesssim N^{4j\rho}L^2\frac{L^2}{N},
```

saving a power over the required $`K/h=L^2`$ for $`4j\rho<1-2\alpha`$. The equal parts cost $`\lesssim L^2 N^{-2\rho}`$.

These are the last two estimates of that argument with $`H^{\rho_0}`$ replaced by $`N^\rho`$. The coefficient restriction uses (20) just as in [the single test](../joint-large-values/assignments.md#4-a-single-ordinary-test). After Cauchy at a nonzero label over its subpower number of divisors, one completes separately with modified tests for $`d\mid q`$. This costs subpowers in the equal parts by divisors of $`q`$ and in the unequal parts by divisors of $`(q,q')`$.

Letting $`\rho`$ tend to zero sufficiently slowly, the exceptional spectral output thus has subpower spectral measure and must account for the large values. The [exceptional entry estimate](../assigned-angles/assignment.md#4-consequences-of-large-exceptional-values) gives an entry of conductor $`f`$ with

```math
f U\lesssim T^2,\qquad
(L/q)\max_{b\mid q} b\mu_{q,b}\gtrsim\sqrt{U/f}.
```

Outside the low-frequency principal exception, the cited (4) gives $`T\lesssim(fU)^{3/8}\lesssim T^{3/4}`$, impossible. The exception requires $`U\lesssim1`$ and $`f=1`$, proving the second alternative. No part here needs the comparison of $`h`$ with $`L`$.

## 4. Obtaining a progression

For the first alternative use [the large fraction of a grid argument](../joint-large-values/assignments.md#1-a-large-fraction-of-a-grid). Since $`du=X\,dt`$ at each fraction, at least $`\gtrsim K/(QU)`$ denominators support $`\gtrsim qU`$ total $`du`$ measure each. At each such denominator there are subpower many possible $`m`$ by the gcd condition and the divisor bound. Select one still giving $`\gtrsim qU`$ measure. The cited argument applies with $`|m|/L\asymp_*1`$ and $`U\lesssim K=o(Y)`$. It produces $`\gtrsim N^2`$ pairs of labels of difference $`O(N^{o(1)}Y/U)`$ divisible by $`r=q/(q,m)`$. Thus only subpower many different $`r`$ occur by counting divisors on nonzero differences. There are then at most $`\lesssim L`$ denominators. This gives $`QU\gtrsim h L`$, so $`rU\gtrsim h`$. A label with $`\gtrsim N`$ such neighbors gives the excluded progression.

For the second alternative, (19) requires $`b\lesssim q/L`$. Hence $`\mu_{q,b}\gtrsim1`$ and $`b\asymp_* q/L`$. There are subpower many such $`b`$ by divisors on labels, hence at most $`\lesssim L`$ denominators. Again $`QU\gtrsim h L`$, giving $`b\gtrsim h`$ since $`U`$ is subpower. The multiples of $`b`$ now give the excluded progression. This proves the lemma.
