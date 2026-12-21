# Predicting a divisor after revealing another coefficient divisor

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

At three simultaneous hits, can the two labels $`x,y`$ and a divisor of the coefficient of $`z`$ reveal a divisor of the coefficient of $`y`$? We exclude short prediction lists in a range of sizes of both divisors. We allow general pair gcds and reach reduced heights below $`N^2`$. The proof passes through a formal numerator at $`y`$ that is usually fractional, while the other numerators are integers.

## 1. The two divisors

Use at most $`C N`$ distinct positive integer labels of size at most $`N^C`$, $`C`$ fixed, $`N\to\infty`$. At uniform time modulo one a hit at $`x`$ has an integer $`n_x`$ with $`|xt-n_x|\le T/N`$, $`T>0`$ fixed. Use a common lift of time. For three hits with distinct centers $`n_x/x,n_y/y,n_z/z`$ take the primitive integer normal

```math
a x+b y+c z=a n_x+b n_y+c n_z=0,\qquad c>0.
```

Take $`x\ge y`$. Put

```math
\begin{gathered}
G=(x,y,z),\qquad g=(x,y),\quad u_c=g/G,\quad u_b=(x,z)/G,\\
c_*=c/u_c,\qquad b_*=|b|/u_b,\qquad W=x/(N g).
\end{gathered}
```

Here parentheses denote gcds. Both reduced coefficients are positive integers. Indeed the label relation gives the divisibilities after dividing out $`G`$.

Fix $`\delta>0`$. Consider positive integers $`B,D`$ with

```math
B\mid b_*,\qquad D\mid c_*,\qquad
\min\left(\frac{W}{c_*},\ \frac{W B D}{c_*^2},\
  \frac{c_*}{D}\right)
  \ge N^\delta. \tag{1}
```

Fix $`\kappa=10^{-5}`$. For every $`x,y,D`$ prescribe a list of possible integers $`B`$.

**Theorem 1.** The probability of any such triple and choice of divisors with $`B`$ on the prescribed list tends to zero in each of the following settings.

1. Every list has at most $`(\log N)^\kappa`$ entries.
2. Every list has at most $`(\log N)^{1+\kappa}`$ entries. Here for each $`x`$ require

```math
B D/c_* \tag{2}
```

to lie in a prescribed union of at most $`(\log N)^\kappa`$ dyadic intervals. A dyadic interval means $`[2^j,2^{j+1})`$ with $`j\in\mathbb Z`$.

The conclusions hold also as bounds of $`o(1)`$ on the expected total restricted score for any nonnegative scores of uniformly integrable total. No condition on the number of hits at a common center is needed.

## 2. Prediction in the shorter range

For comparison with [coefficient recovery](../coefficient-recovery/README.md#1-the-weighted-setting) and [switching](../switched/README.md#1-statement), consider restrictions on triples with, uniformly,

```math
\begin{gathered}
x\ge \max(y,z),\qquad u_b,u_c=N^{o(1)},\qquad
\min(|b|,c)\ge N^\sigma,\qquad W\ge c N^\sigma
\end{gathered} \tag{3}
```

for fixed $`\sigma>0`$.

**Corollary 2.** At $`x,y`$ one may reveal any divisor $`D\mid c_*`$ with $`c/D\ge N^\sigma`$. Then any lists of $`(\log N)^\kappa`$ predictions of $`|b|`$ at $`x,y,D`$ capture a triple with probability $`o(1)`$. This includes $`D=1`$.

If $`D=1`$ and for each $`x`$ the ratio $`u_c/u_b`$ lies in a prescribed union of $`(\log N)^{o(1)}`$ dyadic intervals, the same conclusion holds for $`(\log N)^{1+\kappa}`$ predictions. Thus we may allow boundedly many guesses for each dyadic size of $`|b|`$, for example when $`\log u_b,\log u_c\le(\log N)^{o(1)}`$.

**Proof.** Except at arbitrarily small probability, $`|b|`$ and $`c`$ are comparable with fixed constants. Indeed use [the pair count](../prime-gap/inputs.md#1-projection-to-a-pair) to retain both displacements

```math
D_{xy}=(x n_y-y n_x)/(x,y),\qquad
D_{xz}=(x n_z-z n_x)/(x,z)
```

of magnitude comparable to their respective upper scales $`x/(N(x,y))`$ and $`x/(N(x,z))`$. By the cross product their ratio of absolute values is $`c_*/b_*`$. Since $`x`$ is maximal, this gives the assertion.

Fix any positive threshold exponent below $`\sigma/10`$. Let $`B`$ be the product with multiplicities of the primes of $`|b|`$ above that threshold. This choice is available from a prediction of $`|b|`$, and $`B\mid b_*`$ since $`u_b`$ is subpower. At both pairs the upper scale divided by the reduced coefficient is at least $`N^{\sigma/2}`$. By [Prime gap, Corollary 2](../prime-gap/README.md#1-statement), after negligible deletion

```math
b_*/B\le\exp((\log\log N)^{10^7+1}).
```

In particular $`B>1`$ and $`B/c_*=N^{o(1)}`$, so (1) holds with $`\delta=\sigma/3`$. In the second assertion $`B/c_*`$ equals $`u_c/u_b`$ times $`|b|/c`$ times $`B/b_*`$. Thus its possible dyadic sizes still number only $`(\log N)^{o(1)}`$ at each $`x`$. Apply the respective parts of Theorem 1 to the predictions of $`B`$, retaining the full revealed $`D`$, then send the preliminary loss to zero.

This extends the actual-hit list conclusion in [switching](../switched/README.md) to unbounded small parts in (3). The second assertion still restricts the pair gcd ratios. The [arithmetic prediction theorem](../coefficient-recovery/README.md) allows larger lists for arbitrary weighted relations at reduced height exponent above two. Neither of these results settles the single-grid question.

## 3. Guide

* [Restriction to large prime factors](reduction.md) uses the earlier prime gap to limit the information carried by the smaller factors.
* [State and pairing](state.md) conditions on a displacement, normalized lift and the revealed divisor. It pairs two records at the same predicted value and counts new prime coincidences.
* [Fractional switch](switch.md) combines the extensions using a rational displacement, keeping the two remaining label ranks.
* [Output density](density.md) recovers the original time after specifying a few large factors. The bound uses the extra dyadic restriction only at the final harmonic sum.
* [Checks](checks.md) gives finite tests.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
