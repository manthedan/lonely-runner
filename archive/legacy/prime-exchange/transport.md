# Transporting a pair and its two numerator tests

[Main results and proof index](README.md)

## 1. A schedule for each ordered pair

Keep the two lists in [Theorem 1](README.md#1-two-lists). Write $`v,w`$ for two distinct labels of $`Y`$, set $`g=\gcd(v,w)`$, $`a=v/g,\ b=w/g`$, and for two numerators use

```math
d=a n'-b n.
```

It is unchanged on replacing time by its next lift and translating the numerators accordingly. We use only $`d\ne0`$.

Use the full blocks in the bands of [Influence §2](influence.md#2-choices-from-separated-bands). Partition every block by the three alternatives

```math
\nu_p(v)>\nu_p(w),\qquad
\nu_p(v)<\nu_p(w),\qquad
\nu_p(v)=\nu_p(w).
```

Keep one alternative for this ordered pair, the same in all bands, maximizing total prime reciprocal weight. Break ties arbitrarily. In each block keep its primes of the chosen type if they number at least one eighth of the full block, and otherwise discard the block. Write $`B'_i`$ for the resulting subblocks. They have combined reciprocal weight at least $`k/10`$ for all sufficiently large $`k`$, by the full weight $`k+o(k)`$ and the small ratio of the endpoints of each block. In the strict case use notation $`v`$ for the label with higher valuation at the retained primes, interchanging the two roles, and reversing $`d`$ and transposing their test where necessary. In the equal case either order works.

Use a band if exactly one of its retained primes $`q`$ divides $`d`$, and $`q^2\nmid d`$. Take the full block of that prime in the schedule, and its retained subblock for the choices. Denote the resulting prime product by $`Q`$. No choices from other bands are made. If fewer than $`ck`$ blocks result, omit the pair, with $`c>0`$ a sufficiently small absolute constant.

Here and throughout the argument $`N\to\infty`$ first, then $`k\to\infty`$. The expected total number omitted tends to zero, even counting all numerators within the error box $`[-R,R]^2`$. More generally in bounding any nonnegative bounded function of this schedule in the raw pair integral we may bound by a constant times its expectation for a uniform integer $`d`$ modulo the product of the squares of all the primes used to define it, summed with factor $`N^{-2}`$ over pairs, plus $`o_k(1)`$ as $`N\to\infty`$ for fixed $`k`$. Indeed put $`D=\max(a,b)/N`$. We have $`|d|\le2RD`$, and each nonzero value has weight at most $`2R/(N^2D)`$ from $`g`$ possible center pairs per period and the shorter interval length. The pairs with bounded $`D`$ cost $`o(1)`$ by (2) of Theorem 1 and the same elementary bound. On the rest use periodicity and let the lower bound on $`D`$ increase.

In this uniform residue model a specific block is used with probability at most its reciprocal weight. Each band is used with probability at least a constant times its retained weight, by independent divisibilities, bounded total reciprocal weight per band and the factor $`1-1/q`$ for exact valuation one. The bands are independent, so the omission probability tends uniformly to zero by the variance bound. In particular the same reasoning and the [rectangle estimate](rectangles.md#1-statement) give total expected raw pair weight $`o(1)`$ when each pair is weighted by the number $`b_*`$ assigned to its schedule and subblocks.

## 2. The lift identity

Fix an ordered label pair and a nonomitted schedule. For each product $`Q`$ of one prime from each of its subblocks define

```math
M=M_Q=\prod_{q\mid Q}q^{\nu_q(g)}.
```

Use source time $`u`$ with integral numerators $`l,l'`$ at the two labels. At target time $`t`$ set

```math
t=Qu+j/M,\quad n=Ql+jv/M,\quad n'=Ql'+jw/M,
  \qquad j\bmod M, \tag{1}
```

using simultaneous real lifts modulo one. Thus the target errors are $`Q`$ times the source errors. Also $`d=Qd_0`$ with $`d_0=a l'-b l`$. The source condition is that $`d_0\ne0`$ is prime to all retained primes of the used bands and fails the use test in each unused band. This is independent of the particular choice of $`Q`$.

To integrate a target function over the pairs with this schedule and product $`Q`$, integrate its pullback over these source pairs, averaging uniformly over $`j`$ in (1) and multiplying by $`Q`$. This applies to arbitrary nonnegative functions of target time and numerators with simultaneous periodicity.

In fact the time Jacobian gives the factor $`1/Q`$ on each inverse branch. A target pair with $`Q\mid d`$ has exactly $`M`$ branches when $`j`$ and the time lift are both counted. At $`q\mid Q`$ with $`q\nmid g`$, the two congruences for divisibility of the lifted numerators by $`q`$ select exactly one value of the integer lift of $`t`$ modulo $`q`$, for each $`j`$. At $`q\mid g`$, the pair $`v/M,w/M`$ has at least one entry a unit at $`q`$. Thus the congruences select one residue of $`j`$ modulo $`q`$, allowing all $`q`$ choices of time lift. In both cases compatibility is exactly $`q\mid d`$ by coprimality of $`a,b`$ and invertibility of $`g/M`$ at $`q`$. The Chinese remainder theorem gives the claim. This argument also shows the source condition is equivalent to the required target one.

In particular, for a fixed size constant $`R_1`$, write $`Q_0`$ for the product of the lower endpoints of the full blocks in the schedule and restrict the absolute source errors to $`R_1/Q_0`$.

Summing over ordered labels and schedules, the resulting source mass counted with multiplier $`Q_0|\mathcal Q'|`$ stays bounded. Indeed $`Q_0\le Q\le e^{1/k}Q_0`$ on the product set $`\mathcal Q'`$, so apply the identity on each branch and use the raw distinct pair bound in the enlarged target box. The same argument applies with a bounded nonnegative weight depending only on labels and schedule.

## 3. What happens to the two numerator tests

In the equal type, retain the two source tests with the divisibilities at primes of $`Q`$ replaced by unit status. In the strict type, do the same for $`w`$ and for $`v`$ prescribe at each $`q\mid Q`$ the gcd valuation **one**. Outside these primes use the actual source gcds. In (1) these are unchanged, since $`Q`$ is a unit there and $`jv/M,jw/M`$ are multiples of the corresponding prime parts of $`v,w`$. At the primes of $`Q`$ the following checks show that the prescriptions are correct except with probability $`O(\sum_{q\mid Q}1/q)`$ in the uniform choices of $`j`$.

* At a label with valuation equal to $`\nu_q(g)`$ and positive, the label divided by $`M`$ is a unit at $`q`$, so the numerator is a unit with probability $`1-1/q`$. At valuation zero the gcd has no $`q`$ part.
* In the strict type $`q\nmid l`$, since $`q\nmid d_0`$, $`q\mid a`$ and $`q\nmid b`$. Thus $`Ql`$ has valuation one. If $`\nu_q(v/M)\ge2`$ this remains true after the addition. If it is one and $`\nu_q(g)>0`$, cancellation after division by $`q`$ has probability $`1/q`$. Otherwise $`\nu_q(v)=1`$, and divisibility by $`q`$ already gives the prescribed gcd.

This prescription may still appear to give two arrays depending on $`Q`$. We now simplify it to only one.

For a given choice of $`Q`$ we can discard the case where a source numerator is divisible by a chosen $`q`$ at which its label is also divisible by $`q`$. The cost tends to zero in total. For fixed labels and schedule the raw source integral lost for one such prime is at most

```math
O_{R_1}(1/(qN^2 Q_0^2)).
```

Indeed for that role use the label divided by $`q`$, with its error tolerance also divided by $`q`$. The two centers are still different. The usual distinct-center estimate gives the bound, since for two raw phase radii the cost is at most four times their product. Multiply by $`Q\le 2Q_0`$, sum over choices of $`Q`$ and schedules and use

```math
\sum_{\mathrm{schedules}}\ \sum_{Q\in\mathcal Q'}\frac1Q
  \le \prod_{\mathrm{bands}}\left(1+\sum_{q\ {\mathrm{in\ band}}}1/q\right)
  \le 3^k.
```

The additional factor $`O(k/\exp(\exp(6k)))`$ absorbs this loss.

Consequently in the source integral one may use the following replacements, at total cost $`o(1)`$ against any uniformly bounded factors. Use the actual source test at $`w`$, independent of $`Q`$. In the equal type use the actual source test at $`v`$ as well. In the strict type use an array $`w_Q^*`$ obtained **from $`v`$ alone** and its source gcd by assigning valuation one in that gcd at each $`q\mid Q`$. Define it on all full-block choices, truncating at the label valuation if necessary. These are deterministic zero-one arrays at a given source pair. The prescription includes any other requirements depending only on the label. It never requires monotonicity of a retention rule.

## 4. Reading the array back at the target

When the source numerators pass the nondivisibility check of §3 at the primes of $`Q`$, we can recover the entire array from the label $`v`$, its **target gcd**, the full schedule, the type and the one product $`Q`$ used in (1). Erase the chosen prime parts of the target gcd, obtaining the source gcd. For the equal type take the constant array given by the source test, and for the strict type apply the prescription of §3 to this recovered gcd at every possible product, including those outside the subblocks. This recovery needs no data from the other label.

Conditional on a fixed target pair, the $`M`$ source branches of §2 are a subset of the $`QM`$ distinct times

```math
t/Q+j/(QM),\qquad j\bmod QM.
```

Indeed the residue modulo $`M`$ of the numerator of the translation determines the shift in (1), and then the integer lift modulo $`Q`$ is determined. Thus the average of a nonnegative function $`J`$ at these source times is bounded by $`Q P_{QM}J(t/Q)`$, where $`P`$ denotes [averaging over a subgroup](projections.md#1-a-single-prime). The bound is useful even when $`M`$ varies without limit.
