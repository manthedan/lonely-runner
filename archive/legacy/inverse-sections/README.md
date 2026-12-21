# Dense sections of linear congruences

**AI-assisted research preprint for independent review, 20 December 2026.** [Repository index](../../../README.md)

Fixing one product in a three-term relation gives many equations $`x a=r_y+y b`$, with a single right-hand side $`r_y`$ for each $`y`$. We prove a power saving for the number of pairs in these equations when either speed exceeds the number of labels by a power and the multipliers are short. This restricts prediction of one coefficient from its own speed and one other speed, including at quadratic height.

## 1. The section bound

All lists have at most $`N`$ distinct positive integers, bounded by a fixed power of $`N`$. We write $`\lesssim`$ for a uniform loss $`N^{o(1)}`$ as $`N\to\infty`$, use $`\gtrsim`$ for its reverse and $`\asymp_*`$ for both. A family of ordered tuples of $`j`$ labels from specified lists is dense if its size is $`\gtrsim N^j`$. Different positions may use the same list. Parentheses around integers in divisibility bounds denote gcd.

**Theorem 1.** Let $`\sigma>0`$ be fixed. Use a pair of lists $`X,Y`$ and integers $`r_y`$ indexed by $`Y`$. On a set of pairs $`(x,y)\in X\times Y`$ assume

```math
\max(x,y)\ge N^{1+\sigma},\qquad (x,y)\lesssim1.
```

Assign integers $`a=a_{xy}, b=b_{xy}`$ with

```math
x a=r_y+y b,\qquad 0<|a|\lesssim N,\quad |b|\lesssim N. \tag{1}
```

Suppose that for each $`y`$ and nonzero integer $`A`$

```math
\#\{x:a_{xy}=A\}\ \lesssim\ N/|A|. \tag{2}
```

Then these pairs cannot be dense. In particular there is a power saving along any sequence satisfying the hypotheses.

The count in (2) holds automatically if $`(a,y)\lesssim1`$. Indeed for a repeated value $`A`$ the difference $`x-x'`$ is divisible by $`y/(A,y)`$, while $`|x-x'|\lesssim Ny/|A|`$. It also suffices to have subpower multiplicity for every $`A`$ at each $`y`$.

The threshold for the larger speed in Theorem 1 cannot be lowered to exponent one in general. Take $`Y=[N/2,N]\cap\mathbb Z`$, and take $`N`$ primes $`x`$ larger than $`N`$ and at most $`N^{1+o(1)}`$, using the prime number theorem. With $`r_y=1`$ use the least positive inverse of $`x`$ modulo $`y`$ for $`a`$ and put $`b=(x a-1)/y`$. These give a dense family with $`(a,y)=(x,y)=1`$.

## 2. Prediction at a pair of speeds

Use records $`a x+b y+c z=0`$ on three such lists, with nonzero integer coefficients of polynomial height, carrying nonnegative weights $`w`$. Write $`G=(x,y,z)`$ and assume

```math
|a|\asymp_*N,\quad |b|\lesssim N,\quad
\max(x,y)/G\ge N^{1+\sigma},\qquad (x,y)\lesssim G. \tag{3}
```

For fixed $`y,z`$ and any integer $`d\ge1`$ assume

```math
\sum_{x,a,b,c:\ d\mid a} w\ \lesssim\ 1/d. \tag{4}
```

**Theorem 2.** Prescribe $`\lesssim1`$ possible values of $`c`$ at each $`(y,z)`$. The weight where $`c`$ takes a prescribed value cannot be $`\gtrsim N^2`$. The roles in the statement may be permuted together with the hypotheses.

*Proof.* Suppose that weight is $`\gtrsim N^2`$. Fix the value of $`G`$ at subpower loss by the [common divisor selection](../power-heights/reduction.md#1-dividing-out-a-common-factor), using the $`y,z`$ lists and (4) at $`d=1`$. For clarity, the sums over $`g`$ of the counts of labels divisible by $`g`$ in the respective lists are $`\lesssim N`$ by the divisor bound. The weight at $`G=g`$ is at most the product of the two counts times a subpower. For fixed $`\epsilon>0`$ the $`g`$ with either count below $`N^{1-\epsilon}`$ therefore cost $`\lesssim N^{2-\epsilon}`$. The remaining $`g`$ have at most $`N^{\epsilon+o(1)}`$ possibilities. Take $`\epsilon`$ to zero sufficiently slowly.

Divide $`x,y,z`$ by this fixed $`G`$ and use the same letters. This leaves the predictions well defined. By (4) the retained weight has $`\gtrsim N^2`$ pairs $`y,z`$ each with weight $`\gtrsim1`$. For instance, discard pairs below half the total divided by $`N^2`$. At each of $`\gtrsim N`$ labels $`y`$ select one such $`z`$ and then one prescribed value of $`c`$ retaining weight $`\gtrsim1`$. By (4) with $`d=|a|`$, there are $`\gtrsim N`$ distinct values of $`a`$. Keep one record per such value and use $`r_y=-c z`$, changing the sign of $`b`$ in (1).

We can require $`y\gtrsim N`$ on $`\gtrsim N`$ selected labels by discarding those below half the selected count. At fixed $`y,x`$ the possible $`a`$ differ by multiples of $`y/(x,y)\gtrsim N`$. Hence we can keep one assignment per $`x`$ at subpower loss. This gives a dense family in Theorem 1 with at most one occurrence of each $`a`$ per $`y`$, a contradiction. $`\square`$

## 3. Consequences and proof index

In particular, suppose the hypotheses on [weights in the own-speed problem](../own-slope/README.md#1-the-statement) hold with all three absolute coefficients $`\asymp_*N`$ and $`\max(x,y,z)/G\asymp_*N^\mu`$ for any fixed $`\mu>1`$. Here we drop the strict comparison between $`\mu`$ and $`1+\alpha`$ in that problem. Two of the three speeds are maximal up to subpower factors by the equation. Thus Theorem 2 excludes predictions at any pair containing the coefficient's own label. It applies at $`\mu=2`$.

The same conclusion holds in a fixed neighborhood of these coefficient exponents. More precisely, fix a polynomial bound for heights and a positive margin $`\sigma`$ for $`\max(x,y,z)/G\ge N^{1+\sigma}`$. There is $`\xi>0`$ such that one may allow absolute coefficients between $`N^{1-\xi}`$ and $`N^{1+\xi}`$, all pair gcds at most $`G N^\xi`$, bounds $`N^\xi/d`$ in (4) and lists of size at most $`N^\xi`$, and conclude weight at most $`N^{2-\xi}`$ for all sufficiently large $`N`$. Otherwise choose $`\xi\downarrow0`$ along counterexamples and use Theorem 2 with margin $`\sigma/2`$.

The proof of Theorem 1 has two parts.

1. [A determinant and a rational chart](chart.md) uses the expansion of one minor both to obtain a divisor and to reduce its size. This gives a bound when either of the two labels is large.
2. [Two copies of the first position](rigidity.md) obtains a second rational solution by the projective argument of [dense planes](../dense-planes/solution.md) and bounds its denominators using (2).

See [finite checks](checks.md) for the exact calculations and their scope.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
