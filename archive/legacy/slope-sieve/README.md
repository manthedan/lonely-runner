# A large sieve bound for conditional sparse pairs

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For a fixed-dimensional lattice observation we reduce the remaining upper exponent in the conditional sparse pair problem to **two**. The main ingredient is a determinant for modular fractions with many distinct denominators. It applies in arbitrary fixed dimension and allows the matrix in that determinant to have deficient rank.

## 1. Statements

**Theorem 1 (modular fractions).** Let $`W=N^{\mu+o(1)}`$ be a positive integer. Take $`N^{\alpha+o(1)}`$ distinct positive integers $`c\le N^{\alpha+o(1)}`$, where $`\alpha>0`$, and numerators $`|y_c|\le N^{\nu+o(1)}`$ with $`(y_c,c)\le N^{o(1)}`$. Suppose one generalized arithmetic progression of fixed rank and volume $`N^{\theta+o(1)}`$ modulo $`W`$ contains for each $`c`$ an element $`z_c`$ with

```math
y_c\equiv c z_c\pmod W.
```

Then

```math
\mu\le \theta+\nu. \tag{1}
```

Neither properness nor invertibility of $`c`$ is required.

In fact write $`z_c=L x(c)`$ modulo $`W`$ with $`x(c)`$ consisting of a coordinate one and digit positions starting at zero. Every square minor of these rows has size at most a fixed constant times the volume. Apply the [determinant lemma](sieve.md).

The proof uses the denominators as a single polynomial coordinate. We first restrict to a large set of rows and rescale them to have unit length and scalar second moment. By the large sieve a residue class of denominators at a prime of size almost $`N^\alpha`$ still has full retained rank. Its divisibility contribution pays for the powers of the denominators in the determinant. The original congruence gives a second divisor even when some of the needed columns have been omitted by the rank test.

**Theorem 2 (conditional sparse pairs).** Use the [conditional pair setting and integral reduction](../slope-standard/README.md#1-statement). In particular $`W_N`$ has at most $`N`$ distinct positive integer speeds and additive energy $`o(N^3)`$. Elect the least speed at each center, possibly in a containing list. Write $`Y_{I,J}`$ for the limiting count of ordered winning pairs at distinct centers with scaled errors in the indicated bounded intervals, which may depend on the labels. Write $`m_I,m_J`$ for the two limiting means and $`Z`$ for the ordinary lattice observations.

If $`\mathbb E[Y_{I,J}\mid Z]=m_I m_J`$ fails, take the factor, scale $`M`$, sublist $`V`$ and divisor $`G`$ of the integral reduction. Then

```math
M/G=N^{\mu+o(1)},\qquad 1\le\mu\le2. \tag{2}
```

Thus for example the conditional formula holds if at each factor with speed row of gcd $`\gamma`$, for some fixed $`\epsilon>0`$,

```math
\sup_{G\mid\gamma}
\#\{v\in W_N:G\mid v,\ N\le v/G\le N^{2+\epsilon}\}
  =o(N).
```

Indeed the selected speeds are comparable to $`M`$, exceed $`N`$ after division and have positive limiting winning mean. The remaining range in (2) is open in general.

## 2. Coefficients of positive exponent

Take sparse labels $`v,w=N^{\mu+o(1)}`$ with $`g=(v,w)\le N^{o(1)}`$ and structural labels $`z=|b_*j|`$ in the window

```math
j\in\mathbb Z^d,\qquad \|Bj\|\le R,
```

where $`d,R`$ are fixed, $`\det B=1/N`$, $`\|B\|\to0`$ and the row $`b_*`$ is integral. At this fixed pair suppose there are primitive relations

```math
av+bw=cz,\quad c>0,\quad |a|,c\le N^{\alpha+o(1)},
  \qquad \alpha>0,
```

carrying nonnegative weights of total at least $`N^{-o(1)}`$. Suppose $`c=N^{\alpha+o(1)}`$ uniformly and the weight on $`r\mid c`$ is at most $`N^{o(1)}/r`$ for every positive integer $`r`$. We claim that

```math
\mu\le1+\alpha. \tag{3}
```

Indeed $`(a,c)\mid w`$ by primitivity. The weight on $`(c,w)>N^\delta`$ is at most $`\tau(w)N^{-\delta+o(1)}`$ by the divisor assumption. Taking $`\delta\downarrow0`$ sufficiently slowly and using the same assumption at $`r=c`$, we retain $`N^{\alpha+o(1)}`$ distinct $`c`$ with $`(a,c)\le N^{o(1)}`$. Choose one relation at each. Set $`W=w/g`$, $`y_c=ga`$ and choose the sign of $`j`$ so $`b_*j=z`$. Then

```math
y_c\equiv c(v/g)^{-1} b_*j\pmod W.
```

Every square minor of the matrix of rows $`j^\top`$ is $`O_{R,d}(N)`$. Indeed the norm of each exterior power of $`B^{-1}`$ is at most $`N`$ eventually since its singular values all exceed one and their product is $`N`$. Applying it to the corresponding wedge of bounded vectors $`Bj`$ gives the claim. The [determinant lemma](sieve.md#1-the-congruence) with $`\theta=1,\nu=\alpha`$ proves (3).

This restriction also applies at smaller $`\mu`$ to actual central scores satisfying these hypotheses. There, $`c`$ divides the nonzero displacement $`v n_w-w n_v`$, since the cross product of the label and hit-numerator rows is an integral multiple of their primitive normal. The hit radii give $`c\ll(v+w)/N`$. Thus such a positive exponent necessarily satisfies $`\alpha=\mu-1`$.

## 3. Application to a failure

Suppose the conclusion (2) fails, so $`\mu>2`$. Work on the divided sublist, with the election there. We use [the reduction to central scores](../slope-digits/README.md#3-from-a-discrepancy-to-scores). Its argument up to the central comparison requires only $`\mu>2`$. In detail, impose the fixed count cap, distinct centers and pair gcds at most $`N^{o(1)}`$ as there. No extra gcd restrictions for fixed steps are needed. The two individual charges cost the raw product of means plus $`O_R(\delta)+o(1)`$ at fixed error parameter $`\delta>0`$, since their total short nonzero-level error is at most $`N^{2-\mu+o(1)}`$. Thus a positive limiting sum of central scores at heights $`h\ll_{R,\delta}N`$ remains to be excluded.

Use [the central normalization](../slope-digits/README.md#4-central-scores). If a positive limiting sum occurs with heights above a fixed positive power of $`N`$, the displacement cut and the [opposite divisor estimate](../slope-digits/repeat.md#3-application-to-central-scores) supply a band with $`h=N^{\alpha+o(1)}`$, $`0<\alpha\le1`$, carrying normalized weight at least $`N^{2-o(1)}`$. Some sparse pair $`v,w`$ therefore satisfies the assumptions of §2 with total weight at least $`N^{-o(1)}`$. But (3) contradicts $`\mu>2`$.

Consequently we can take $`h=N^{o(1)}`$ while retaining positive limiting mass, by decreasing the height exponent cutoff slowly. For this case use the last part of the [central comparison](../slope-digits/README.md#4-central-scores) with an adjusted margin. Every pair height is at least $`N^{\mu-o(1)}`$, since two labels are comparable to the maximum and all pair gcds are $`N^{o(1)}`$. This suffices for §2 of [the path argument](../central-unbounded/polynomial.md). In its notation through (9), $`m_*\ge\mu-o(1)`$ by the same compensating real scale as in the central comparison. The integral reduction gives $`\mu<3`$. Take $`\xi=\min(0.01,(\mu-2)/2)`$ in the path length choice and the least $`k\ge1`$ with $`kB_0\ge E+\xi/10`$. Now $`R=o(1)`$ and $`g=1+o(1)`$ in the path notation. The first exponent comparison gives at most $`-\xi/10+o(1)`$ and the second uses

```math
E+k(2R-B_0)\le2E+\xi/10+2R-B_0
  \le2g+\xi/10+2R<m_*-\xi/2.
```

As there the first inequality uses minimality for $`k>1`$ and $`E\ge-o(1)`$ for $`k=1`$, allowing an $`o(1)`$ error. The ensuing entropy and regrouping contradiction applies unchanged. This rules out all central mass and proves Theorem 2.

## 4. Finite checks

Run [the exact checker](check_sieve.py) on Python 3.10 or later with assertions enabled.

```sh
python3 -IB check_sieve.py
```

The checker verifies the simultaneous divisibilities and exact column replacements for 648 determinants, including 540 with deficient rank. In 99 tests the prime order is attained exactly. It also checks 152,880 degree profiles and the second moment calculation on 3,066 nonempty classes. These are finite illustrations of the algebra in the proof.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
