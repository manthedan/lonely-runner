# The comparison for slow vacancy tests

[Main results and proof index](README.md)

## 1. Fixed windows and independent levels

Use the two lists of [Theorem 1](README.md#1-a-finite-assertion), now on the **unit circle**, and assume $`h/B`$ lies in a fixed compact interval in $`(0,\infty)`$. In this chapter $`D`$ divides every slow label. Fix a finite menu of bounded finite unions of intervals, with the empty set allowed. For each $`h`$ and $`c\bmod D`$ choose $`J_{h,c}`$ from this menu. At $`n/h`$ test

```math
NB(t-n/h)\in J_{h,n\bmod D}. \tag{3}
```

The indicator $`F_T`$ on a sublist $`T\subseteq H`$ is one when none of its tests holds. Let $`m(T)`$ be the expected number of distinct hit centers, taking the union of the permitted windows at each center. Thus for $`T'\subseteq T`$,

```math
0\le m(T)-m(T')\le m(T\setminus T')\ll |T\setminus T'|/N. \tag{4}
```

This follows by the union bound at each center, since a label has $`h`$ centers and the width is $`O(1/(NB))`$.

For the fast count use a fixed level $`M`$ dividing every fast label $`v`$. Specifically use error $`N(vt-n)`$ and decisions depending on $`v`$ and

```math
(n,v/M),\qquad n/(n,v/M)\bmod M. \tag{5}
```

Here $`(a,b)`$ denotes the positive gcd. These are the ordinary level marks for period $`M`$ at label $`v/M`$ after the change of variables $`t\mapsto Mt`$. There is no relation required between $`D,M`$.

**Lemma 3.** The [prime exchange comparison](../prime-exchange/README.md#1-two-lists) holds with these two levels, namely

```math
\mathbb E[F_H P]\le (\mathbb E F_H)(\mathbb E P)+o(1),
  \qquad \mathbb E F_H=e^{-m(H)}+o(1). \tag{6}
```

Here $`P`$ is the fast pair test. For the first moment of a single fast count the first inequality is an equality up to $`o(1)`$.

The first-moment assertion follows from the [averaging argument with fixed levels](../prime-exchange/residues.md#1-extension-of-the-comparison), since $`F_H`$ has $`O(NB)`$ endpoints. To prove the rest we verify the uses of the slow tests in the prime exchange proof.

## 2. Poisson law and shifts

The slow Poisson law applies to the distinct hit count for every $`T`$. In fact take time $`Dt`$ of period $`D`$ and labels $`h/D`$, retaining the scale $`B/D`$. The denominator hypotheses persist. At each center elect the least participating label, where participation here means representing the center whether or not its window contains the sample. Take the union of all windows prescribed there. The reduced denominator and the reduced numerator modulo $`D`$ determine each other label at that center and the residue of its numerator. The menu is finite, so the union has boundedly many components. At the elected label the scaled error equals $`h/B`$ times the coordinate in (3), hence the intervals are uniformly bounded. This gives the [fixed-period Poisson law](../poisson-rows/levels.md#1-the-level), proving the second assertion of (6).

We will use also the [shifted law](../poisson-rows/shifts.md#1-a-shifted-law) for the count on $`T`$ translated in unit-circle time. The two extensions combine as follows. Choose the divisor and the assignment to prime groups for the labels $`h/D`$ as in the [fixed-level construction](../poisson-rows/levels.md#3-resampling). On returning to the unit circle all projections are the same subgroup averages as in that construction. Each translated component is a translate of the corresponding group count, so its marginal projection errors are unchanged by commutation with translations. Conditional on the shifts at the start, replace multiple occurrences in a group by one color as in the shifted proof. Its only additional error is bounded by the expected number of within-group simultaneous occurrences of different colors. Thus, when this tends to zero, the shifted counts are asymptotically independent Poisson counts as in that proof. The group sizes divided by $`N`$ have sum of squares $`o(1)`$. The negligible deletions in the fixed-level proof cost $`o(1)`$ in expectation for every fixed number of translates.

Two applications suffice here. All primes $`p`$ in them are outside $`D`$.

* For shifts with difference uniform in the subgroup of order $`p^a`$, and $`\max_{h\in T}\nu_p(h)\le a-L_N`$ with $`L_N\to\infty`$, the [criterion (2)](../poisson-rows/shifts.md#2-a-criterion-for-two-shifted-observations) applies. Its projection bounds use the cap at every center and enclosing intervals of fixed scaled radius, both available above. Its union probability is at most $`p^{-L_N}`$.
* For fixed $`p`$ and $`\max_{h\in T}\nu_p(h)<a`$, take $`p`$ independent shifts uniform in the separate classes of $`j/p^a`$ according to $`j\bmod p`$. The [single-prime estimate](../prime-exchange/projections.md#1-a-single-prime) applies. A difference with numerator prime to $`p`$ cannot identify two centers of these labels. Indeed any difference of centers with denominator a power of $`p`$ has denominator dividing $`p^{a-1}`$. Averaging first over unrestricted shifts loses at most a factor $`p`$ on the distinct projected centers. The sum of the resulting bounds is at most a fixed constant times $`p`$ times the sum of squares of the normalized group sizes. This tends to zero.

## 3. Many shifts and products of primes

Take the prime bands of [the influence argument](../prime-exchange/influence.md#2-choices-from-separated-bands), beyond all primes dividing $`DM`$. The large-deviation estimate for the nested averages of a slow miss follows from the second shift application and the Bernoulli exponential inequality in [Projections §1](../prime-exchange/projections.md#1-a-single-prime). In the [iteration over many cuts](../prime-exchange/projections.md#2-many-cuts), labels divisible by $`p^a`$ retain their miss under any shift by $`j/p^a`$. Indeed this adds $`jh/p^a`$ to the numerator, a multiple of $`D`$. Shrinking any other sublist can only increase its vacancy indicator, with the change of the exponential of its mass bounded by a constant times the size loss divided by $`N`$, by (4). These are exactly the properties used in approximating the cuts by cardinality bins and iterating to the final uniform projection inequality. The exceptional event estimates are unchanged up to fixed constants.

We next check [the rectangle estimate](../prime-exchange/rectangles.md#1-statement). At the unit-period labels $`h`$ record the finite menu choices as extra colors in the [marked slow limit](../poisson-separation/arithmetic.md#2-poisson-law-of-the-higher-process). For the hit at $`Qt`$, with $`Q`$ a prime product, use the process dilated by $`Q`$. The finite coordinate $`a=h(\beta-z)`$ after dilation becomes $`Qa`$. Its integrality requires $`n=Qhz`$ integral, and

```math
-Qa\equiv n\pmod D
```

because $`D\mid h`$. The dilated real coordinate is $`NB(Qt-n/h)`$. These are precisely the inputs of (3). In particular all void events pass jointly to the limit for any fixed finite family of sublists and products. Their probabilities are the limits of $`e^{-m(T)}`$ by §2, and all boundaries have zero intensity by the real first moment bound. Recording the menu or extra sublist colors does not change the projected uncolored slow process.

The proof by removal of influential points and comparison on rectangles applies without changing the full reading gate, taking a real interval large enough for the menu and an integral finite coordinate. Each miss indicator is still nonincreasing upon adding points. Overlap and concentration use only this common gate and the uniform bound for $`e^{m(T)}`$. The sampling of threshold sets uses monotonicity under shrinking a list and (4). Each sampled bad event still has $`O_{k,\epsilon}(NB)`$ boundary points for fixed choices of the exchange parameter $`k`$ and tolerance $`\epsilon`$. The weighted exceptional term is bounded as in [Rectangles §4](../prime-exchange/rectangles.md#4-sampling-the-threshold-tests), with the mean of the array retained by the trivial bound on bad samples.

## 4. Finishing the comparison

Use the fast [lift identity](../prime-exchange/transport.md#2-the-lift-identity) and the two assignment arrays with the [residue transformations](../prime-exchange/residues.md#2-the-transport), partitioning the exchange blocks by residues modulo $`M`$. Only the fast level occurs in this arithmetic. In the notation of that argument, at a source time $`u`$ the slow test at the target becomes $`F_H(Qu+j/M_Q)`$ for a product $`Q`$ and a prime-power shift denominator $`M_Q`$. Its average over $`j`$ is just the projection bounded in §3. No substitution in the slow numerator marks is made in this step.

The [exceptional-set estimate](../prime-exchange/exception.md#1-a-projected-exceptional-function) uses the boundary count from §3 and the same fixed-level averaging on each fast array class as in the first-moment assertion. Uniform integrability of retained fast squares follows by comparison with the distinct-center count at the given fast labels on the unit circle. Thus the [assembly of the pair estimate](../prime-exchange/pairs.md#2-projecting-the-slow-test) gives

```math
\mathbb E[F_H P]\le e^{-m(H)}\mathbb E P+o(1).
```

This proves Lemma 3. The two levels enter separate parts of the argument, which is useful when the fast level must be increased after a dilation.
