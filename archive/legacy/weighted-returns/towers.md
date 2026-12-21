# Conditioning on several avoided sets of residues

[Main results and proof index](README.md)

We need control of the probability of a **union** of congruences after avoiding other unions. All moduli in this chapter are at most $`A`$, with $`A\to\infty`$ and $`\log A=o(\log H)`$. A tower at a prime $`p`$ specifies one residue at each positive power of $`p`$, consistently on reduction. A test asks for one residue modulo $`d`$. Equivalently it asks for the specified digits at each prime power exactly dividing $`d`$.

Use two laws on an integer $`m`$. The ideal law, denoted by $`*`$, uses independent uniform prime-power coordinates with consistent digits, or simply a uniform residue modulo any sufficiently divisible common multiple. The interval law uses $`H`$ consecutive integers, with $`H`$ integral.

Let $`B`$ be avoidance of any collection of tests that uses at most $`K`$ towers per prime, with $`K`$ fixed. Require the prime factors of their moduli to be at least $`P\to\infty`$, with

```math
\sup_{1\le d\le A}\ \sum_{p\mid d,\ p\ge P}1/p=o(1). \tag{1}
```

Write $`U`$ for a union of tests asking for one consistent tower at each prime, allowing even primes below $`P`$. Then

```math
\begin{aligned}
  \Pr_*(B\cap U)&\le(1+o(1))\Pr_*(B)\Pr_*(U),\\
  \Pr_H(B\cap U)&\le(1+o(1))\Pr_*(B)\Pr_*(U)
    +o(1)\sum_{i\in U}1/d_i.
\end{aligned} \tag{2}
```

Here $`i\in U`$ indexes the tests forming $`U`$, of moduli $`d_i`$. All errors are uniform in the sets of tests, with $`K`$ fixed.

## 1. Comparing by deleting prime matches

Assume $`\Pr_*(B)>0`$. Expose the prime coordinates one at a time under this conditioning. At $`p`$, given any preceding values with positive conditional probability, the conditional probability of matching the tower of $`U`$ through level $`l\ge1`$ is at most

```math
\frac{p^{-l}}{1-\epsilon_p},\qquad
\epsilon_p=1_{\{p\ge P\}} K/p.
```

Indeed, in the remaining product measure first require the avoidances involving no $`p`$. These are independent of the $`p`$ coordinate. Choosing a first digit avoiding all the requests of $`B`$ at $`p`$ takes care of the other avoidances, with probability at least $`1-\epsilon_p`$. The numerator is bounded by imposing just those first avoidances and the tower match.

Hence the match lengths are dominated coordinatewise by independent lengths with these inflated tail probabilities. We only need lengths capped at the largest requested exponents. To realize the domination, at each step use a fresh uniform variable for the two inverse distribution functions, then sample the other digits conditionally on the actual length. The displayed bounds define valid tails for large $`P`$. The event $`U`$ is increasing in the lengths.

Reset each inflated length independently to zero with probability $`\epsilon_p`$. This gives exactly the original independent law of matches. If $`U`$ held before the resetting, fix one witness $`d_i`$ from the realized pattern. It survives with probability at least $`1-\sum_{p\mid d_i}\epsilon_p=1-o(1)`$ uniformly by (1). This proves the first bound in (2). For a single test the same proof gives the conditional upper bound $`(1+o(1))/d_i`$.

In particular, if the tests defining $`B`$ have nontrivial moduli and sum of reciprocals at most $`C`$, then

```math
\Pr_*(B)\ge e^{-4C}. \tag{3}
```

Apply the single-test estimate successively to prefixes of the avoidances. Each new test has conditional probability at most $`2/d_i`$ and every $`d_i`$ here is at least $`P`$. This also proves positivity by induction.

## 2. Passing to consecutive integers

We use [the interval sieve](../period-grid/sieve.md#1-an-approximation-by-low-orders). Its comparison of any Boolean decision between the interval and ideal laws holds with $`o(1)`$ error even allowing small primes, for a fixed bound on the number of towers per prime.

Here are details of this extension. Choose $`T\to\infty`$ slowly with $`T\log T=o(\log H)`$. For primes $`p\le T`$ retain depths through $`l_p=\lceil 3\log T/\log p\rceil`$. Set a request for any deeper match to false. Under either law this changes the decision with probability at most

```math
O_K\Big(\sum_{p\le T}(T^{-3}+1/H)\Big)=o(1).
```

Condition on the residues at the retained small powers, of product $`D\le\exp(O(T\log T))=H^{o(1)}`$. The two distributions of this residue differ in total variation by $`O(D/H)`$. In a fixed residue write $`m=a+Dn`$. The remaining towers use primes above $`T`$, with $`D`$ a unit there. The transformed interval has length $`H/D+O(1)`$ and $`\log A`$ is still little-oh of the logarithm of its length. The cited sieve now applies, proving the extension. The same assertion holds for any interval length between $`\sqrt H`$ and $`2H`$.

Order the tests of $`U`$. For each test $`i`$, prescribe its congruence and require $`B`$ and failure of the preceding tests. Given that congruence, write $`m=c+d_i n`$. Each tower is either inconsistent, decided, or a tower in the remaining digits after division by the common prime power and inversion of the unit part of $`d_i`$. Thus at most $`K+1`$ towers per prime remain. The ideal conditional law is again a uniform residue law on $`n`$, and the actual one has interval length $`H/d_i+O(1)`$. By the extended comparison the probability of this disjoint piece differs between the two laws by $`o(1)/d_i`$, including the $`O(1/H)`$ error for the prescribed residue. Summing and using the ideal upper bound proves (2).
