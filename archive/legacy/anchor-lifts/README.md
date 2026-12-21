# Large counts with one list in a plane

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

A large count after deleting one center can determine two simultaneous rational approximations on a progression of rank two. We show that any other list with enough hits at these times has many labels in essentially the same progression. The other speeds may be arbitrarily large. We also allow an initial multiplication of time in the first list, with separate events for many multipliers.

## 1. Approximation hypothesis

Write $`\lesssim,\gtrsim,\asymp_*`$ for comparisons up to uniform factors $`N^{o(1)}`$ as $`N\to\infty`$. A scale growing by a power is at least $`N^\epsilon`$ for some fixed $`\epsilon>0`$. All parameters apart from speeds in the additional lists have polynomial size. Use uniform $`t`$ on the circle, with any real lift. A hit of a positive integer speed $`v`$ at scale $`M`$ means

```math
|v t-n|\le1/M,\qquad n\in\mathbb Z.
```

Its center is $`n/v`$. All lists contain at most $`N`$ distinct positive integer speeds.

Let $`A`$ grow by a power, and take $`L\ge1`$, nonzero integers $`a,b`$ and positive integer lengths $`I\ge J\ge1`$ with $`I J\asymp_*N`$. For positive integers $`d\lesssim L`$ suppose there are measurable sets $`E_d`$ with

```math
\sum_d |E_d|\gtrsim \frac{L}{N A^2}. \tag{1}
```

For each $`t\in E_d`$ assume there exist integers $`r,s`$ with

```math
\max\big(I|a d t-r|,J|b d t-s|\big)\lesssim 1/A,\qquad
b r-a s\ne0. \tag{2}
```

The events may overlap, and changing the lift preserves (2).

Take fixed finitely many additional lists $`V_i`$, each with parameters $`L_i\ge1`$ and $`A_i`$ growing by a power. Put $`M_i=L_i A_i`$. Suppose that on every $`E_d`$ each list has at least $`\gtrsim N/L_i`$ hits at scale $`M_i`$. Assume $`L_i\le N`$.

## 2. Result

**Theorem 1.** Under the above hypotheses

```math
L\lesssim L_i,\qquad A_i\lesssim A. \tag{3}
```

In particular whenever $`L_i/A_i^2\lesssim L/A^2`$ we have $`L_i\asymp_*L`$ and $`A_i\asymp_*A`$. For all such lists at once, some positive integer $`D\lesssim1`$ gives $`\gtrsim N`$ labels per list of the form

```math
v=\frac{a x+b y}{D},\qquad
x,y\in\mathbb Z,\qquad |x|\lesssim I,\ |y|\lesssim J.
\tag{4}
```

Each list can instead use one of the following stronger hypotheses to obtain the indicated additional property.

* If the hit lower bound survives deleting a most populated center, we can require $`y\ne0`$ in (4).
* If a single center carries the hit lower bound and $`J`$ is smaller than $`N/L`$ by a fixed power, we can require $`y=0`$. In this case $`J\lesssim1`$.

The labels (4) together with the entire original progression fit in a centered integral progression $`a' i+b' j`$ with lengths $`I'\asymp_*I`$, $`J'\asymp_*J`$ and nonzero steps, with

```math
\max(|a'|I',|b'|J')\lesssim\max(|a| I,|b|J).
```

Its parametrization is injective even with both lengths enlarged by some factor $`\asymp_*A`$. The condition $`y=0`$ corresponds to $`j=0`$.

## 3. Applications and checks

* [Proof](proof.md) gives the averaging argument, including large speed removal and equal-scale concentration.
* [Corollary 2](application.md#1-statement) supplies (1)–(2) from large counts in one list, optionally after many different initial dilations. The additional lists need no progression or graph hypotheses.

The estimates leave the unrestricted single-grid question and the Lonely Runner conjecture open.

Run the [finite checks](check.py) with Python 3.10 or newer and assertions enabled.

~~~sh
python3 -IB check.py
~~~

The finite tests check the lifting counts, exact rounding, divisor multiplicities and the integral basis calculation. The asymptotic conclusions use the mathematical proofs.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
