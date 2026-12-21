# Simultaneous large Fourier values and short relations

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A large family of weighted short relations on three lists is impossible if each list has small additive growth and the largest label exceeds a certain power of the coefficient size times the number of labels per list. Combined with the [additive consequence for short relations](../power-heights/README.md), this eliminates a range of exponents without additive assumptions.

## 1. Statement

Take $`N\to\infty`$ and allow uniform factors $`N^{o(1)}`$ in $`\lesssim,\gtrsim,\asymp_*`$. Fix real numbers

```math
0<\alpha<1/2,\qquad \beta>3/2,\qquad
H=N^\alpha,\quad R=N^\mu=NH^\beta.
```

Use three lists $`X,Y,Z`$ of at most $`N`$ distinct positive integers each. The lists may overlap. Take records of labels $`x,y,z`$ from the respective lists with primitive integer triples $`a,b,c`$ satisfying

```math
ax+by+cz=0,\qquad |a|,|b|,|c|\asymp_* H.
```

At every record require the two largest labels to be $`\asymp_* R`$, with each pair gcd of labels subpower. Give records nonnegative weights $`w`$ such that, at each fixed $`x,y`$ and every positive integer $`d`$,

```math
\sum_{z,a,b,c:\ d\mid c} w\lesssim 1/d \tag{1}
```

and analogously in the other two positions.

**Theorem 1.** If $`|U-U|\lesssim N`$ for each of the three lists $`U`$, there is a fixed $`\xi>0`$ such that eventually

```math
\sum w\le N^{2-\xi}.
```

Indeed failure of this conclusion permits passage to a subsequence of total weight $`\gtrsim N^2`$. We exclude this below.

The argument also gives some $`\delta>0`$ for each fixed $`\alpha,\beta`$ such that the following finite power version holds for all sufficiently large $`N`$. Replace all allowed subpower factors in the hypotheses by $`N^\delta`$, using reciprocal losses for lower bounds. Then $`\sum w\le N^{2-\delta}`$. Otherwise choosing failures with $`\delta\downarrow0`$ and $`N`$ strictly increasing contradicts the theorem.

**Corollary 2.** Use the [power heights setting](../power-heights/README.md#1-statement), with

```math
\alpha>0,\qquad 1+2\alpha\le\mu\le2,\qquad
\mu+6\alpha<3. \tag{2}
```

Here the labels have polynomial height, the size exponent $`\mu`$ refers to the maximum divided by the triple gcd $`G`$, and the label pair gcds may be $`G`$ times a subpower. Require the two largest labels to agree in exponent, the three coefficient magnitudes to have exponent $`\alpha`$, and the three bounds (1). Make no additive assumption. Then again $`\sum w\le N^{2-\xi}`$ for some fixed $`\xi>0`$ eventually.

Indeed otherwise [the additive consequence](../power-heights/README.md#1-statement) gives on a subsequence a restriction of weight $`\gtrsim N^2`$ with all three lists of small difference set and one fixed common $`G`$ per $`N`$. Divide the labels by $`G`$ and apply Theorem 1 with $`\beta=(\mu-1)/\alpha\ge2`$ and $`\alpha<1/4`$.

In the [two ranges theorem](../critical-triples/README.md#1-statement) this excludes weight $`\gtrsim N^2`$ on any restriction with limiting exponents in (2). Use the same conversion of the opposite divisor bounds as in the [power heights application](../power-heights/README.md#1-statement). The remaining cases include coefficients and reduced label maxima of exponents $`\alpha,\mu`$ with $`\mu=1+\alpha`$. This does not settle the unrestricted single-grid question for almost covers or the exact Lonely Runner problem.

## 2. Proof guide

1. [Excluding low planes](refinement.md#1-excluding-low-planes-before-the-bridge) removes all coefficient triples with a short perpendicular vector. [The bridge](bridge.md) then turns the remaining records into large Fourier values at three integer multiples of a common time.
2. [The interior lemma](interior.md) handles intermediate numbers of such multiples. Projection by primes produces peaks on shorter ranges. Signed sums and stability of additive maps modulo prime powers force a common divisor, contrary to the coefficient conditions.
3. [Centers](centers.md) treats the largest multiplicity first. Away from the most populated center a raw hit estimate controls the level. At a populated center, the estimate for a different center in a second list forces two long arithmetic sections or one common denominator for all three lists.
4. [Simultaneous strips](strips.md) rules out two such sections and controls the lengths and steps at a shared denominator. [Refinement §§2–4](refinement.md#2-turning-the-integral-into-congruences) integrates the peak count near that denominator and extracts a single triple in three signed sumsets witnessing many coefficient triples. The initial exclusion handles the planar case, while the volume of the congruence strip handles full rank.

## 3. Checks

Run the four scripts in [Checks](checks.md). They cover the finite identities and sampled estimates independently of the limiting arguments.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
