# Switching the common label in triples of actual hits

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

We consider primitive relations that annihilate three positive speeds and three simultaneous hit numerators. At the two labels $`x,y`$, an opposite divisor estimate controls the coefficient of the remaining label $`z`$. Here we also test the coefficient of $`y`$. In a range where these two coefficients have only a bounded factor outside primes of positive exponent, one cannot predict the coefficient of $`y`$ from $`x,y`$ and its dyadic size using boundedly many choices. The proof uses the original scores to construct scores on different triples, to which we apply [the divisor gap](../pairing/README.md#1-the-divisor-gap).

## 1. Statement

Use at most $`C N`$ distinct positive integer labels of size at most $`N^C`$, with $`N\to\infty`$. A hit at uniform time $`t`$ modulo one consists of a label $`x`$ and an integer $`n_x`$ with $`|xt-n_x|\le T/N`$ in a common lift. Its center is $`n_x/x`$. Give ordered triples $`x,y,z`$ at three distinct centers measurable nonnegative scores. Require a bounded total at each time through any ordered label pair in any two positions, and uniform integrability of the total over all triples. A fixed cap on the total score suffices for both. Each scored triple must have a primitive integral normal $`(a,b,c)`$ with

```math
a x+b y+c z=a n_x+b n_y+c n_z=0,\qquad abc\ne0,\qquad b>0.
```

This normal is unique. Use records $`i`$ specifying the three labels and the normal. Write $`w_i`$ for $`N^2`$ times the integrated score of a record and

```math
\lambda_{xyb}=\sum_{i:\ x_i=x,\ y_i=y,\ b_i=b} w_i.
```

Fix constants $`\delta,\epsilon>0`$ and $`K\ge1`$. On the records require

```math
\begin{gathered}
x\ge y,\quad x\ge z\ge x N^{-\delta/4},\qquad
W=\frac{x}{N(x,y)}\ge N^\delta b,\qquad
K^{-1}b\le |c|\le K b,\\
G=(x,y,z),\qquad u_b=(x,z)/G\le K,\qquad u_c=(x,y)/G\le K,\\
b=b_0 B,\qquad c=c_0 M,\qquad
1\le b_0,|c_0|\le K,\quad B,M>1,\qquad
p\mid BM\ \Longrightarrow\ p>N^\epsilon
  \quad(p\ {\mathrm{prime}}).
\end{gathered} \tag{1}
```

Here parentheses on integers denote gcds, and $`b_0,c_0,B,M`$ are integers. All constants and the pair cap are fixed throughout. In particular $`|a|\le(1+K)b`$.

**Theorem 1.** Under (1),

```math
(\log N)\sum_{x,y,b}\lambda_{xyb}^2=o(N^2). \tag{2}
```

Consequently, at each ordered pair $`x,y`$ any prescribed list of $`O(\log N)`$ values of $`b`$ receives total weight $`o(N^2)`$ on summing over pairs. Indeed this follows from (2) by Cauchy. In particular the list can offer a fixed number of choices for each dyadic size of $`b`$, which has polynomial growth. It can equivalently offer a bounded number of choices of $`B`$ per dyadic size of $`M`$.

In the [shorter obstruction](../critical-triples/README.md#1-statement), restrict to an order $`x\ge z\ge y`$ and take $`b>0`$ by changing sign as needed. Suppose the largest label divided by the triple gcd exceeds $`N`$ times the normal height by a fixed power. If each of $`b,c`$ has just a bounded factor outside primes above $`N^\epsilon`$, and both have such primes, the list conclusion holds. Indeed $`u_b,u_c`$ are subpower divisors of $`b,c`$ and hence bounded. The second largest label satisfies the lower bound on $`z`$ for a sufficiently small fixed $`\delta`$. To impose the comparability of $`b,|c|`$ at arbitrarily small cost, discard small displacements at $`x,y`$ and $`x,z`$ as explained in [§2 of the proof](proof.md#2-removing-small-displacements).

For context, [the arithmetic prediction theorem](../coefficient-recovery/README.md) excludes more general prediction lists at reduced speed exponents above two. The present conclusion also reaches exponents at most two, subject to (1). [The one-label argument](../own-slope/README.md) allows abstract weights and subpower lists depending only on $`y`$. None of these arguments excludes unrestricted coefficients, proves the single-grid conclusion or settles the exact Lonely Runner conjecture.

## 2. Guide

* [Proof](proof.md) pairs records with the same coefficient $`b`$ and forces an intermediate prime divisor of their coefficient difference. Upon switching the pair of labels used to measure a displacement, the two occurrences of the label $`y`$ cancel. The new scores have uniformly integrable total. The loss of $`\log N`$ from the number of possible dyadic sizes is paid for by an upper bound on the number of integers $`B`$ in an interval.
* [Checks](checks.md) gives finite tests of the switch, multiplicity and difference calculation.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
