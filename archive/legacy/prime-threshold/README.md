# Large prime factors above quadratic height

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

Consider a short homogeneous relation $`a x+b y+c z=0`$ on three labels. For $`\mu>2`$ we show that a positive-power prime is necessary in $`c`$ if sufficiently many different $`|c|`$ occur above the pairs $`x,y`$. Here $`\mu`$ is the exponent of the largest label after division by the triple gcd. The [earlier high-prime theorems](../prime-pairs/single.md) give larger primes when $`\mu>5/2`$. The new range extends down to every fixed exponent above two.

## 1. Counting distinct coefficients

Take at most $`N`$ distinct positive integer labels in each of three roles, bounded by a fixed power of $`N`$. For an ordered triple $`x,y,z`$ define

```math
G=\gcd(x,y,z),\qquad D=\max(x,y,z)/G.
```

Fix $`0<\nu\le1`$, set $`\eta=\nu^3/4096`$ and impose $`D\ge N^{2+\nu}`$. Assume uniformly on the triples under consideration that every pair gcd is $`G N^{o(1)}`$ and the largest label is at most $`N^{o(1)}`$ times the second largest.

Use primitive integer relations

```math
a x+b y+c z=0,\qquad abc\ne0,\qquad
h=\max(|a|,|b|,|c|),\qquad
N^\kappa\le h\le N^{1+o(1)}
```

with fixed $`\kappa>0`$ and each coefficient of absolute value $`h N^{o(1)}`$. A positive integer is $`B`$-smooth if all its prime divisors are at most $`B`$. At each $`x,y`$ let $`\mathcal C(x,y)`$ be the set of **distinct** values of $`|c|`$ from the allowed relations and completions $`z`$ for which $`|c|`$ is $`N^\eta`$-smooth.

**Theorem 1.** For some $`\xi>0`$ along the given sequence, eventually

```math
\sum_{x,y}\sum_{j\in\mathcal C(x,y)}\frac1j
  \le N^{2-\xi}. \tag{1}
```

For instance in a common height band $`h=N^{\alpha+o(1)}`$ the number of distinct settings $`(x,y,|c|)`$ in (1) is at most $`N^{2+\alpha-\xi+o(1)}`$.

Equivalently, assign one such relation per triple and nonnegative weights $`w\le1/h`$, with the single divisor bound

```math
\sum_{z:\,n\mid c} w(x,y,z)\le N^{o(1)}/n
  \qquad(x,y\ \text{fixed},\ n\ge1). \tag{2}
```

Then the part with $`|c|`$ smooth as above has total weight at most $`N^{2-\xi}`$ for some $`\xi>0`$. Indeed (1) gives this upper bound by applying (2) with each $`n=j`$. The converse uses reciprocal weights, as detailed in [Quotients §3](quotients.md#3-no-weights-assumed). With all three divisor bounds each coefficient must therefore have a prime larger than $`N^\eta`$ outside a power-saving exception. These primes can be taken distinct. For example any common prime of $`b,c`$ divides $`x`$ by primitivity, and at fixed $`x,y`$ the sum of the bounds (2) over primes above $`N^\eta`$ dividing $`x`$ saves a power.

## 2. The anchored graph theorem

Use the [graph hypotheses](paths.md#1-the-anchored-setting) with $`\mu\ge2+\nu`$. There are now two opposite divisor bounds, one at $`x,y`$ on $`c`$ and one at $`x,z`$ on $`b`$. We allow parallel edges, a vanishing anchor coefficient $`a`$ and arbitrary gcd between the two divided endpoint labels.

**Theorem 2.** On a family of weight $`N^{2-o(1)}`$ with limiting exponents, each of the largest prime factors of $`|b|,|c|`$ has exponent strictly greater than $`\eta`$. Here we take common bands for the prime exponents in making this assertion. Consequently the exceptional weight with either multiplier $`N^\eta`$-smooth is at most $`N^{2-\xi}`$ for some $`\xi>0`$ along the sequence.

As usual, failure of a power saving in either theorem would supply a subsequence of weight or reciprocal sum $`N^{2-o(1)}`$ by taking successive exponents $`2-1/j`$. Keeping common dyadic bands for the sizes and passing to limiting exponents would preserve this order of magnitude. The contradiction uses only the weak inequality that the limiting prime exponent is at most $`\eta`$.

## 3. Proof

* [The path inequalities](paths.md) yield a forbidden interval $`(1,1+\nu)`$ for certain exponents measured at the two endpoints. The proof uses the earlier [weighted path calculation](../high-primes/main.md) only through its inequalities before the threshold $`5/2`$ enters.
* [Specified divisors](prediction.md) controls how the exponents change as information is removed. The maximal logarithmic size of a divisor of $`|b|`$ recoverable from $`x,y`$ and a block of factors of $`|c|`$ is a supermodular set function of the supplied blocks.
* [Crossing the gap](crossing.md) proves Theorem 2. Under smoothness we remove a few blocks that can change the prediction rapidly. After this every further deletion has small effect, so a single fixed even path length gives a value in the forbidden interval.
* [Quotient recovery](quotients.md) proves Theorem 1. A large ambiguous family in the recovery argument would itself give an anchored graph with two smooth multipliers. Once that ambiguity is excluded the original family supplies both required bounds as well.

The hypotheses are arithmetic. No almost-cover condition is assumed. For triples of actual hits the [displacement calculation](../high-primes/main.md#9-central-hits) explains the origin of the opposite divisor bound. In the present range the prime is allowed to be small compared to the full coefficient, and the theorem gives no exclusion of triples with three prime coefficients. It leaves unrestricted single-grid concentration and the Lonely Runner conjecture open.

## 4. Finite checks

Run with Python 3.10 or later, standard library only and assertions enabled.

```sh
python3 -IB check_crossing.py
python3 -IB check_quotients.py
```

[The exponent checks](check_crossing.py) test the path implications, the supermodular prediction comparison and the deletion schedule by exact arithmetic. [The quotient checks](check_quotients.py) test cell collisions, cap transfer and reconstruction of residue and real-bin data. These are checks on the ingredients of the proof.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
