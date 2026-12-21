# Projecting at an arbitrary omitted factor

[Main results and proof index](README.md)

Work on a [normalized family](separation.md#3-all-three-divisor-estimates), allowing any limiting height exponent $`\alpha\in(0,1]`$ at $`\mu>2`$. We use large restrictions and subsequences, take limiting exponents as needed, and fix signs with $`c>0`$. A quantity is **specified** by some data if it lies in a list of subpower size given these data. We may make it single valued at each setting by retaining the most productive choice at subpower cost.

## 1. An omission

Choose positive integer factors

```math
c=d S,\qquad g=[S]\ge0.
```

In this chapter assume either $`g>0`$ or $`g=0`$ with the extra bound

```math
w\le N^{-\alpha-\kappa} \tag{9}
```

for some fixed $`\kappa>0`$. We take $`\kappa=g`$ in uses of the symbol $`\kappa`$ when $`g>0`$, without requiring (9) in that case.

Let $`U\mid |a|`$ be any prescribed positive divisor specified by $`x,y,d`$ on a large restriction. It can be one. Fix $`U`$ at each setting. Choose a positive divisor $`F`$ of $`|b|`$ of maximal exponent $`f`$ subject to specification by $`x,y,d`$ on a further large restriction. As in [pairing at arbitrary divisors](../prime-margin/pairing.md#2-an-arbitrary-tag), one may take such a maximum over further subsequences too. Indeed approach the supremum, choosing one sufficiently late index at each step so that all exponent errors, weight losses in the exponent and logarithmic list losses divided by $`\log N`$ tend to zero. This yields a large family attaining the maximum, which remains an upper bound on all further restrictions. Fix $`F`$ at each setting and write

```math
b=F B,\qquad e=[B]=\alpha-f,\qquad
\beta=e+g.
```

In both cases $`\beta>0`$. Indeed if $`g=e=0`$, then at fixed $`x,y,d`$ both $`c`$ and $`b`$ have subpower many choices. The congruence $`a x\equiv-b y\bmod c`$ determines $`a`$ up to subpower many choices by $`(c,x)\le N^{o(1)}`$ and $`[a]=[c]`$, and $`z`$ follows. There are only $`N^{2+\alpha+o(1)}`$ settings, contradicting (9).

At each $`x,y,d`$ take ordered pairs of completions with weight $`d w_1 w_2`$. Their total is large by Cauchy–Schwarz over the settings with measure $`1/d`$, whose sum is at most $`N^{2+o(1)}`$. Each marginal is bounded by the original weights up to subpowers by (4) with $`n=d`$.

We claim the following properties hold simultaneously outside negligible weight after a large restriction:

```math
(S_1,S_2),\ (B_1,B_2)\le N^{o(1)}. \tag{10}
```

For the first, at any fixed first completion use (4) on the second with $`n=d m`$ for each divisor $`m\mid S_1`$ exceeding $`N^\epsilon`$, and let $`\epsilon`$ decrease slowly. For the second, if $`(B_1,B_2)`$ of positive exponent occurred on a large family of pairs, a divisor of $`B_2`$ of positive exponent could be specified by the first completion, by listing divisors of $`B_1`$. For each setting choose a first completion covering the greatest second-edge weight. Since $`d\sum w_1\le N^{o(1)}`$, the resulting lists would still give such a specification on a large family of second edges. Multiplying the specified divisor by $`F`$ contradicts maximality. These arguments work on any large restriction of pairs.

## 2. An additional prime in the projection

Fix $`0<\ell<\kappa`$. Write $`a_i=U A_i`$ and

```math
K=A_1 B_2-A_2 B_1.
```

We can retain a large family of pairs with

```math
K\ne0,\qquad l\mid K
  \quad\text{for some prime }l\in[N^\ell,2N^\ell],\quad l\nmid d. \tag{11}
```

To check the exceptional case $`K=0`$, we then have $`a_1/b_1=a_2/b_2`$. Given the first completion there are at most subpower many choices for $`a_2,b_2`$ since $`(a_2,b_2)`$ is subpower. Thus $`S_2 z_2`$ is specified and nonzero, so that $`S_2,z_2`$ each have subpower many choices by polynomial height. When $`g>0`$, for any of these $`S_2`$ use (4) with $`n=d S_2`$ to get $`d\sum w_2\le N^{-g+o(1)}`$. Otherwise use (9) and $`d\le N^{\alpha+o(1)}`$. Thus the exceptional pairs cost at most $`N^{2-\kappa+o(1)}`$.

Use the [auxiliary prime averaging argument](../prime-cells/determinants.md#1-pairing-with-an-auxiliary-prime). For each candidate $`l`$, omit individual completions with $`l\mid dB`$. All but boundedly many primes retain at least half the original weight by the polynomial size of $`dB`$. Pair completions with the same $`A_i/B_i\bmod l`$. By Cauchy over residues and over the settings using $`1/d`$, the paired weight at each retained prime is at least $`N^{2-\ell-o(1)}`$. Hence we can exclude $`K=0`$. Sum over $`N^{\ell-o(1)}`$ retained primes by the prime number theorem and use the subpower divisor bound on nonzero $`K`$. This proves (11). Impose (10) on this large family.

## 3. The larger range of height exponents

Put $`J=(d,x)`$ and $`d'=d/J`$. Eliminating $`y`$ gives the integral equation

```math
\frac{U K}{d'} x+J B_2 S_1 z_1-J B_1 S_2 z_2=0. \tag{12}
```

Indeed $`d\mid U K x`$. We have $`z_1\ne z_2`$ by $`K\ne0`$ and uniqueness of the original equation at a triple. The last two coefficients have exponent $`\beta`$ and subpower gcd by (10), $`J\le N^{o(1)}`$ and $`(B_i,S_i)\le N^{o(1)}`$. The first coefficient has magnitude at most $`N^{\beta+o(1)}`$ since $`[d']=\alpha-g`$.

At $`x,z_1`$ the opposite coefficient $`J B_1 S_2`$ has the estimate (4) for the pair weights. First omit $`J`$. For $`n\mid B_1 S_2`$ use the subpower many splittings $`n=n_1 n_2`$ with $`n_1\mid B_1`$ and $`n_2\mid S_2`$. The first completion costs $`N^{o(1)}/n_1`$ by the old estimate at $`x,z_1`$ since $`n_1\mid b_1`$. Given this completion the sum over the second costs $`N^{o(1)}/(d n_2)`$ using (4) with $`d n_2`$ at $`x,y`$. Include the weight multiplier $`d`$. To restore $`J`$, sum over its subpower many values, using $`n/(n,J)`$ in place of $`n`$. The reverse estimate at $`x,z_2`$ follows by symmetry.

Consequently

```math
\beta\le1-\eta\qquad\text{or}\qquad \beta\ge\mu-1 \tag{13}
```

for some $`\eta>0`$ depending only on a positive lower bound for $`\mu-2`$.

Here is the [spacing and uniform gap argument](../prime-margin/pairing.md#1-uniform-loss-at-exponent-one) in this setting. At fixed $`x,z_1,z_2`$ the ratios of the last two coefficients range over an interval of length at most $`N^{o(1)}x/N^\mu`$. This follows by their sizes if $`[x]=\mu`$. Otherwise $`[z_1]=[z_2]=\mu`$ by normalization, and use (12). Distinct ratios are separated by at least $`x N^{-2\beta-o(1)}`$, since the determinant of the two coefficient pairs is divisible by $`x/(x,z_1)`$ by eliminating $`z_2`$ modulo $`x`$. Each ratio fixes the coefficient pair up to subpowers by its gcd bound. At $`x,z_1`$ each fixed last coefficient costs at most $`N^{-\beta+o(1)}`$ by the divisor estimate. Summing over the triples yields

```math
\beta\le 1+(2\beta-\mu)_+.
```

This rules out $`1<\beta<\mu-1`$.

For $`\beta\le1`$, divide by the subpower content to get a primitive form of (12), writing it as

```math
a' x+b' z_1+c' z_2=0.
```

The exponent of the normalized triple height is still $`\mu`$ since $`(x,z_1)`$ is subpower and $`\max(x,z_1)`$ has exponent $`\mu`$. Thus this form is unique up to sign. We have a large family after summing weights over all histories giving the same projected triple. The divisor estimate at $`x,z_1`$ persists on $`c'`$. It bounds the aggregate at each triple by $`N^{-\beta+o(1)}`$ so that a subpower normalization gives the individual bound by the reciprocal of the height.

We can now apply [the normalization from separation](separation.md#3-all-three-divisor-estimates), since this projected family satisfies the polynomial version of (1) and (4) at $`\alpha'=\beta`$. The resulting normalized family has the gap $`\beta\le1-\eta`$ by [the uniform loss at exponent one](../prime-margin/pairing.md#1-uniform-loss-at-exponent-one). That result also applies to every original normalized family at $`\alpha\in(0,1]`$.

## 4. What the projection preserves

Thus in the case $`\beta<\mu-1`$ we obtain a new normalized family at the same $`\mu`$. Its first coefficient $`a'`$ contains the factors

```math
U l
```

up to dividing by a subpower integer, and each of $`b',c'`$ contains the corresponding $`S_i`$ up to a subpower divisor. Indeed (11) and $`l\nmid d`$ show $`U l/(U,d')\mid U K/d'`$, and $`(U,d')`$ is subpower by $`(a,c)`$. The remaining losses are just the content of (12). Each projected triple may have multiple histories. Pick one arbitrarily on each triple since they all give the same primitive equation.

In particular if $`0<\ell<t`$ and $`U`$ consists of all prime powers in $`|a|`$ at primes at most $`N^t`$, then

```math
\left[\prod_{p\le N^t}p^{\nu_p(a')}\right]
  \ge [U]+\ell. \tag{14}
```

As elsewhere in the proof take uniform limiting exponents after further restrictions. For each new $`c'`$ we may take a divisor of exponent $`g`$ by keeping the surviving part of $`S_2`$.
