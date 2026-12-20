# A third list and a bounded transverse factor

[Statements](README.md) · [Prime multiples](levels.md)

## 1. Two bounds for the third list

In [Theorem 2](README.md#2-a-bounded-part-of-a-cubic-integral) we have

```math
\int |R|^2+\int |R|^3\lesssim P/N. \tag{10}
```

Indeed $`|R|\le|G|`$ by definition, and the square bound follows by Parseval as every nonzero frequency $`m v`$ in $`G`$ has subpower multiplicity. For the cube we give the brief argument as the parameters can be larger than in [Power Heights §2](../power-heights/fourier.md#2-power-levels).

A failure would give a sequence with $`\Pr(|R|\ge L)`$ larger than $`P/(N L^3)`$ by a fixed power, at some dyadic level $`L`$ growing by a fixed power by the square bound. Choose a positive subpower $`C`$ so that in $`G`$ or any subsum by labels we may omit all labels with $`\|vt\|>C/P`$ at cost $`o(1)`$. This follows by Poisson summation and rapid decay of the transform, increasing the order of decay sufficiently slowly through fixed integers. Each retained label costs $`\lesssim P/N`$.

Thus on this level there are $`\gtrsim L N/P`$ hits at radius $`C/P`$, even after removing a largest center. Indeed the count before removal has this lower bound and if one center carries at least half of them, its reduced denominator $`q`$ satisfies

```math
Y_3/q\gtrsim L N/P.
```

The distance to that center is at most $`2C/(Y_3 P)`$. Thus omission of all multiples of $`q`$ was an available subtraction and the lower bound holds also among the nonmultiples. These hits remain after the removal.

The [raw tail estimate](../raw-center-tail/tail.md#1-statement) bounds the probability by $`\lesssim P/(N L^3)`$, a contradiction. Here the mean is $`\lesssim N/P`$, all nonzero parameters are polynomially bounded in both directions, and the fixed loss in that estimate is arbitrarily small.

We will also use the following consequence of (4). Whenever a measurable $`S`$ has $`|R|\gtrsim1`$ on $`S`$ and $`|S|\gtrsim P/N`$, a subset of at least half its measure has the assignment bound (2). Apply [Prime Multipliers, Assignment §2](../prime-multipliers/assignment.md#2-sources-of-the-assignment-condition) with $`Y_0=Y_3`$, $`P_0=P`$ and the requested resolution $`X=YP`$. The conditions are $`[Y_3]>1`$, $`0<[P]<1/2`$ and absence of a translated progression of length $`\lesssim N`$ containing $`\gtrsim N`$ labels, all valid upon passing to a subsequence with limiting exponents. The minimum rule at the stated $`\theta`$ has exactly the required omission property at subpower offsets. In the single test the profile and label weights may be as here. Indeed the restrictions by a divisor in (19)–(20) of [the assignment lemma](../power-heights/projection.md#2-reduction-to-a-single-band) just multiply the original weights as in [Common Steps §1](../common-steps/steps.md#1-one-role). There is no need for a positivity assumption on the ordinary test. The transformed argument uses $`P^2/N`$ saving a power and polynomial parameters, as in [Relative Heights §2](../relative-heights/inputs.md#2-available-range). A common subpower rescaling suffices to bound all fixed derivatives, by diagonal selection.

## 2. A common truncation

We prove a version allowing any measurable $`\Phi(t,z)`$ for $`z`$ in the complex plane, with $`\Phi(t,0)=0`$, Lipschitz constant $`\lesssim1`$ in $`z`$ and $`|\Phi|\le N^\eta`$. We show

```math
\int |R(t)|\,|Q(t)|\,dt\le N^{-\xi}P/N,\qquad
Q(t)=\sum_p H_p(t)\Phi(t,B_p(t)). \tag{11}
```

Using the nearest point in the disk of radius $`N^\eta`$ gives (5). We keep $`F_1`$ unrestricted for now. The proof also works on replacing $`F_1`$ by $`F_{1,p}`$.

Put $`B(t)=\sum_m b_m F_2(mt)`$. By Parseval and the divisor bound,

```math
\left\|\sum_p H_p\right\|_2^2+\sum_p\|H_p\|_2^2
  +\|B\|_2^2+\sum_p\|B_p-B\|_2^2\lesssim P/N.
```

Indeed each nonzero frequency has subpower many representations $`mv`$, and in a prime-restricted $`H_p`$ or $`B_p-B`$ only primes dividing this frequency occur. They number $`O_\epsilon(1)`$ for fixed polynomial height bounds. Thus

```math
\int |Q|
  \lesssim\left\|\sum_p H_p\right\|_2\|B\|_2+
  \left(\sum_p\|H_p\|_2^2\right)^{1/2}
  \left(\sum_p\|B_p-B\|_2^2\right)^{1/2}
  \lesssim P/N. \tag{12}
```

This uses the same truncation function for every prime at a given angle.

## 3. Concentration of the contribution

If (11) fails for every positive choice of the exponents, take a diagonal sequence with $`\eta\to0`$ and with integral $`\gtrsim P/N`$. All subpower bounds still hold by choosing sufficiently large instances. We can restrict to a set $`S`$ of measure $`\gtrsim P/N`$ on which

```math
|R|\asymp_*1,\qquad |Q|\gtrsim1. \tag{13}
```

To see this, first take a dyadic band $`|R|\asymp L`$ retaining an integral $`\gtrsim P/N`$. Only logarithmically many bands matter by the polynomial pointwise bound and (12). We must have $`L\gtrsim1`$ again by (12), so this band $`S_0`$ has measure $`\lesssim P/N`$ by (10). Thus

```math
\int_{S_0} |Q|^2\lesssim
\int_{S_0}\left(\sum_p A_p\right)^2\lesssim P/N
```

by [(8)](levels.md#2-splitting-the-first-role) and the subpower truncation bound. For prime-dependent exclusions in $`A_p`$ the same bound follows by Jensen and the random selection at the end of [the proof of (3)](levels.md#4-the-remaining-terms).

Hence $`P/N\lesssim\int_{S_0}|R|^2\lesssim P/(N L)`$ by Cauchy and (10), giving $`L\lesssim1`$. Remove $`|Q|`$ below a sufficiently small subpower threshold, losing at most half our lower bound. The remaining measure is $`\gtrsim P/N`$ by the same square bound for $`Q`$ and Cauchy. This proves (13).

Apply §1 to get a subset $`E`$ of $`S`$ of measure $`\asymp_* P/N`$ satisfying (2). Since $`|Q|\lesssim\sum_p A_p\min(1,|B_p|)`$ along this sequence, (13) contradicts Theorem 1, proving (11).
