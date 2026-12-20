# From records to progressions

[Theorems](README.md) · [Prime lifts](lifts.md) · [All roles](common.md)

Use one role with the hypotheses of Theorem 2. Write $`[c]`$ for the limit of $`\log_N c`$ after passing to a subsequence.

## 1. Recovering the gcd

Retain the triples with primitive height at least $`N^{\gamma/4}`$ at each time in [Prime lifts §4](lifts.md#4-complete-lists-of-relations). Their number over the selected times is $`\gtrsim N^2 H`$. Group these by the gcd of the three labels. The gcd divides each component of the normal $`m`$ in (3). Choose a dyadic range $`[G_*,2G_*)`$ retaining this lower bound up to subpowers and discard repetitions of $`(v,m)`$ at cost $`\lesssim G_*`$ by the three-numerator calculation there.

There is no further gcd loss. On each triple put $`G_v=\gcd(v_1,v_2,v_3)`$ and

```math
c=m/G_v,\qquad D_0=\max_i v_i/G_v,\qquad H'=H/G_*.
```

The record $`(v,c)`$ determines the original $`(v,m)`$. We have obtained

```math
\gtrsim N^2 H'\ \text{ distinct records},\qquad
c\cdot v=0,\quad 0<|c_i|\lesssim H',\quad
D_0\asymp_* N h/G_*. \tag{6}
```

Thus the dyadic choice works with any representative $`G`$ of that size for comparing counts and heights, and with the actual gcd of the record for the division.

Put

```math
\theta=[H'],\qquad \beta=[h/G_*].
```

Then

```math
\theta\ge\gamma/4>0,\qquad
\beta-\theta=[A]-\gamma\ge\epsilon-\gamma. \tag{7}
```

The maximum coefficient in (6) can be taken $`\asymp_* H'`$. Indeed, at any maximum size smaller than $`H'`$ by a fixed power the [raw bound (2)](../raw-normals/README.md#1-a-raw-count) saves a power against (6), since $`N H'/D_0\asymp_* B/A`$. Take a dyadic maximum size retaining (6).

## 2. Individual concentration

Assume now that the table of Theorem 1 applies to this role. We claim that a centered progression

```math
\{a x+b y: x,y\in\mathbb Z,\ |x|\le I,\ |y|\le J\},\qquad
(2I+1)(2J+1)\lesssim N \tag{8}
```

with integer steps contains $`\gtrsim N`$ members of $`V`$.

In fact we can impose

```math
|c_i|\asymp_* H'\quad(i=1,2,3)
```

in (6). Otherwise a dyadic choice of sizes and subsequence retains (6) with the smallest coefficient exponent strictly smaller than $`\theta`$. This contradicts [Primitive Harmonics, Lemma 4](../primitive-harmonics/unequal.md#1-the-count). Its hypotheses hold because $`\theta<\beta`$ and $`2\theta<1`$ by the table, (7) and $`\gamma<\epsilon/4`$. The record bound permits all coefficient contents in this step.

The hypotheses of [Primitive Harmonics, Corollary 2](../primitive-harmonics/README.md#1-the-result) now hold. Indeed $`\beta\le[h]`$ and

```math
\theta\le [h/A]+\gamma,
```

so the row for $`(\theta,\beta)`$ in that result is supplied by the row for $`(h/A,h)`$ in Theorem 1, with positive slack in the coefficient exponent. The coefficient content is at most $`N^{\theta-\gamma/5}`$ eventually by the retained primitive height. Apply the corollary to three copies of $`V`$, giving (8). This use of Primitive Harmonics relies only on its original ranges. It is the [smaller multiplier ranges](../cluster-heights/README.md#1-the-result) used there that allow the present extension to larger $`L`$.

The conclusion is valid along the full sequence. Otherwise there is a fixed $`\lambda>0`$ and subsequence with no such progression even at volume $`N^{1+\lambda}`$ and count $`N^{1-\lambda}`$. One could then run the argument on this subsequence.

## 3. Consequence for subsets

In particular, for every fixed $`\lambda>0`$ and every sequence of sublists $`V'\subset V`$ having no progression as in §2 at those fixed tolerances, there is a fixed $`\nu>0`$ such that

```math
\Pr\left\{
\text{at least }N^{-\nu}U\text{ hits survive deletion within }V'
\right\}\le N^{-\nu}\sigma \tag{9}
```

eventually. Use any fixed subpower enlargement of the hit widths. Failure would permit choosing $`\nu\to0`$ on a subsequence, contradicting §2 for that sequence of sublists. All raw estimates used above permit the corresponding subpower losses.
