# Using the size of a reduced numerator for conditional sparse pairs

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For each linear lattice in a family of ordinary observations, divide a speed by the gcd of the lattice's speed coefficients and take the numerator in lowest terms. We give a range of exponents in which a positive proportion of these numerators must lie if the conditional sparse pair formula fails. The lower bound uses the lattice shape and the upper bound uses the arbitrary-height three-hit estimate. The actual speeds can have superpolynomial size, even after dividing by a common factor on any positive fraction of the list.

## 1. A necessary range

Use [the hypotheses of the order reduction](../slope-orders/README.md#1-the-reduction). In particular $`W_N`$ has at most $`N`$ distinct positive integer speeds and additive energy $`o(N^3)`$. Count ordered pairs of winning hits at different centers, keeping the least speed at each center, possibly with the election in a containing list. Denote the limiting count for error intervals $`I,J`$ by $`Y_{I,J}`$ and the limiting single means by $`m_I,m_J`$. Take joint limits with the ordinary lattice observations $`Z`$ of that result. These can include offsets and finite levels.

For each factor of horizontal dimension $`d\ge2`$, write $`b=aB`$ for its integral speed row, $`\gamma=\gcd(b)>0`$, and set

```math
C_v=\frac{v}{(v,\gamma)},\qquad
s_d=11/6-\theta_d,
```

with the positive $`\theta_d`$ of [the shape estimate](../slope-kakeya/README.md#2-conditional-sparse-pairs). Fix any $`2.70<\lambda<2.702`$ admitted in [the three-hit estimate](../central-unbounded/README.md#1-the-interval-estimate).

**Theorem.** If

```math
\mathbb E[Y_{I,J}\mid Z]=m_I m_J \tag{1}
```

fails, all conclusions of the order reduction hold and in its single selected factor and sublist $`V_N`$ we have, uniformly for $`v\in V_N`$,

```math
C_v=N^{\rho+o(1)},\qquad
1+\frac{1}{s_d}\limsup_{N\to\infty}
  \frac{\log(1/\|B\|)}{\log N}
  \le\rho<\lambda. \tag{2}
```

The upper limit is on the selected subsequence. The sublist has positive limiting winning mean and is contained in $`[M/C,CM]`$ for some fixed $`C`$ and $`M\ge\|a\|`$. Formula (1) fails on it with both intervals $`[-1,1]`$ given the limiting linear lattice of that factor at level one.

For example, suppose at a given factor $`\|B\|\ll N^{-\beta}`$ for some fixed $`\beta>0`$. Fix any $`\alpha<\beta/s_d`$. A sufficient condition to exclude this factor as the one in (2) is

```math
\#\{v\in W_N:N^{1+\alpha}\le C_v\le N^{\lambda-\epsilon}\}
  =o(N)\quad\text{for each }\epsilon>0. \tag{3}
```

Indeed the exponent in (2) lies strictly above $`1+\alpha`$ and strictly below $`\lambda`$, and positive winning mean requires $`\gg N`$ labels. If each factor is excluded then (1) holds. For a balanced factor $`\|B\|\ll N^{-1/d}`$ one can take $`\alpha=6/(11d)`$ or a slightly larger exponent depending only on $`d`$. Thus in horizontal dimension two the lower endpoint in (3) can exceed $`N^{1+3/11}`$ by a fixed power.

**Proof.** Apply [the order reduction and its proof](../slope-orders/README.md#4-the-remaining-exponent) to obtain all assertions except the shape term in the lower bound in (2). If this bound failed, on a further subsequence there would be a fixed $`\alpha>\rho-1\ge0`$ with

```math
\|B\|N^{\alpha s_d}\le1.
```

Also $`C_v/N\le N^\alpha`$ uniformly. The [shape argument at this scale](scale.md) then gives the conditional formula on the selected list, a contradiction. The adaptation there keeps the original time and center election. It bounds the arithmetic of the divided displacements by the reduced numerator scale, and uses the order reduction to control the number of possible divisors removed from the labels.

## 2. An example with no small integral rescaling

Take $`d=2`$, $`B=N^{-1/2}\operatorname{Id}`$, and let $`\mathcal P`$ consist of the primes up to $`(\log N)^3`$. Write $`\gamma=\prod_{p\in\mathcal P}p`$ and choose $`p_i`$ by cycling through $`\mathcal P`$ as $`1\le i\le N`$. Put

```math
T=\lfloor N^{9/8}\rfloor,\qquad
b=\gamma(1,\lfloor N^{9/16}\rfloor),\qquad
v_i=\gamma(T+i)+\gamma/p_i.
```

The $`v_i`$ are distinct and comparable to $`M=\gamma T`$, which exceeds $`\|a\|`$ for large $`N`$. The shortest nonzero relation has horizontal length at least $`N^{-1/2}\lfloor N^{9/16}\rfloor`$, tending to infinity. The reduced numerators are $`C_{v_i}=p_i(T+i)+1=N^{9/8+o(1)}`$. Thus (3) holds with $`\alpha=3/11`$.

To check the remaining claims, $`|\mathcal P|\gg(\log N)^3/\log\log N`$. Indeed for $`2n\le(\log N)^3`$ maximal, $`\binom{2n}n`$ is at least $`4^n/(2n+1)`$, whereas each prime contributes a factor at most $`2n`$ by summing the factorial valuations. In any two-sum equality, each occurring denominator prime has to appear at least twice, by reduction modulo that prime. Thus two of the first three labels have the same prime. The first three labels determine the fourth, so the energy is $`O(N^3/|\mathcal P|)=o(N^3)`$. Consequently (1) holds.

Any sublist of at least $`cN`$ terms, $`c>0`$ fixed, uses $`\gg_c|\mathcal P|`$ different primes. No such prime divides all terms of the sublist. After dividing by any common positive integer, each term is still divisible by every one of those primes except its own. Thus all the divided speeds exceed every fixed power of $`N`$.

## 3. Finite checks

Run on Python 3.9 or later with assertions enabled.

```sh
python3 -IB check_effective.py
```

[The arithmetic checks](check_effective.py) examine 12,800 label pairs, 5,379,200 numerator lifts, 25,920 horizontal memberships and 23 finite variants of the example. They check 122,100 instances of surviving divisibility after removing the gcd of four labels. The asymptotic assertions are proved separately.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
