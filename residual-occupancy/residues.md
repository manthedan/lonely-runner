# A slow list with fixed residue restrictions

[Main results and proof index](README.md)

## 1. The comparison

Take a list $`L`$ from the class allowed for $`H`$ in [§1](README.md#1-lists). Take a second list $`W`$ of $`O(N)`$ labels satisfying (1) of that statement, with $`\max L=o(\min W)`$. Work with empty lists by the evident conventions. Use uniform $`t`$ on a fixed integer period $`D\ge1`$. Give each $`h\in L`$ arbitrary radii $`0\le R_h(j)\le R`$ for $`j\bmod D`$, with $`R`$ fixed. Use the event

```math
F_L(t)=\mathbf1\{|N(ht-n)|>R_h(n\bmod D)
\text{ for all }h\in L,\ n\in\mathbb Z\},
```

ignoring zero radii. Let $`m_R(L)`$ be the expected number of **distinct** hit centers using these radii. On a sublist we restrict the individual radii and take the widest at each center again.

For $`W`$ use any of the two-role counts $`P`$ of [diffuse exchange, Theorem 3](../diffuse-exchange/README.md#2-conditional-pairs), including its two different assignments at fixed period $`D`$. Thus each role retains at most one representative per center using $`v,g=\gcd(n,v)`$ and $`n/g\bmod D`$, and the sum at different centers uses bounded nonnegative tests on fixed bounded phase windows. We only need the rectangular tests there.

**Lemma 2.** Uniformly along the indicated sequences,

```math
\begin{aligned}
  \Pr(F_L=1)&=e^{-m_R(L)}+o(1),\\
  \mathbb E[F_L P]&\le\Pr(F_L=1)\,\mathbb E P+o(1).
\end{aligned} \tag{5}
```

For a single role on $`W`$ with a bounded phase interval at each label the comparison is an equality up to $`o(1)`$. In fact the single-role assertion follows immediately by [fixed-level averaging](../prime-exchange/residues.md#1-extension-of-the-comparison), since $`F_L`$ has $`O_D(N\max L)`$ boundary points.

Here are the details extending the two-role proof. We use the changes in the [fixed-window comparison](../poisson-observers/windows.md) together with the [finite Poisson representation](../diffuse-exchange/model.md).

## 2. Shifted voids

Use $`x=t/D`$ modulo one, with labels $`Dh,Dv`$ and the original mark rules. For one copy, or for $`b`$ shifted copies as in [the shifted comparison](../diffuse-exchange/shifts.md#1-a-shifted-comparison), their joint void probability equals $`e^{-b m_R(L)}+o(1)`$. Here use shifts in $`x`$ and, in the several-copy case, a fixed prime $`p\nmid D`$ and exponent $`a`$ with $`\nu_p(h)<a`$. This assertion includes sublists. It still holds against an event of $`o(N\min L)`$ boundary points, multiplying the main term by the probability of that event.

For clarity, at a center on period $`D`$ the reduced denominator and the reduced numerator modulo $`D`$ determine every contributing label and its radius. Choose the widest positive interval, breaking ties by the smallest label. These are permitted marks. The number of jumps of a miss is at most $`2D\sum h`$ over its labels. For distinct shifted copies, a difference of centers before shifting has denominator dividing $`\operatorname{lcm}(Dh,Dh')`$, of $`p`$ valuation less than $`a`$. The bound $`4pR^2/N^2`$ for one pair of labels follows from the unfiltered centered intervals by the [nonzero displacement calculation](../diffuse-exchange/shifts.md#1-a-shifted-comparison).

For diffuse labels the [single-count averaging argument](../speed-dispersion/slow.md#2-averaging-the-first-moment) on period $`D`$ applies to these assignments and their translates. Its reduced-ratio condition follows from diffuseness as proved in §1 there. For lists of size $`O(N)`$ use a fixed integer multiple of $`N`$ and multiply phase bounds by the same factor in that argument. Thus the [successive small pieces](../diffuse-exchange/shifts.md#2-diffuse-lists) give the shifted void assertion. When separating slower and faster pieces, use the following bound even if the prescribed radii are very small. For slower maximum $`A_0`$ and faster minimum $`A_1`$, the common-center loss at a slower center is at most $`2R/(NA_1)`$. The number of slower centers per unit length is at most $`A_0`$ times the number of slower labels. Hence the total lost mean is $`O_R(A_0/A_1)`$, with the list size constant understood.

For one compact speed range with (2), use [the level extension](../poisson-rows/levels.md#1-the-level) of the Poisson law. Its [shifted version](../poisson-rows/shifts.md#1-a-shifted-law) follows by the very same group argument, since the level masks are allowed in the martingale estimates and translations preserve the projection fields. In each common prime group the unfiltered comparison above bounds the expected cross-products by the group size squared times $`4pR^2/N^2`$, summing to $`o(1)`$. For inserting the extra event use the [real averaging proof](../diffuse-exchange/shifts.md#3-one-compact-range) in $`x`$. If $`B/K\le h\le KB`$, two translates by $`s/(NB),s'/(NB)`$ cannot both give a hit of the same copy at the same center for $`|s-s'|>2RK/D`$. For $`s,s'\in[0,T]`$ enlarge the unfiltered phase radius to $`R+DKT`$ for comparing different centers and different copies. The same second-moment argument applies.

Now combine finitely many separated ranges as in [the several-range argument](../diffuse-exchange/shifts.md#4-several-ranges), using the common-center bound above. Deleting a label costs at most $`2R/N`$ in the mean and at most $`2bR/N`$ in the probability. This permits the stated approximations. These arguments prove the first line of (5) and all the shifted versions required below.

## 3. A common gate for all residue tests

Use the space and measure $`\nu`$ of [the finite representation](../diffuse-exchange/model.md#1-a-finite-set-of-observations), namely $`\mathbb R\times\mathbb A_f`$ with Lebesgue times Haar normalized by the integer subgroup. For $`T\subseteq L`$ use

```math
U_T^R=\bigcup_{h\in T}
\{(s,c): Dhc\in\widehat{\mathbb Z},\
|NDh s|\le R_h(Dhc\bmod D)\}.
```

One may omit zero radii. The volume equals $`m_R(T)`$. Indeed in each coset of $`\widehat{\mathbb Z}`$ represented by $`z\bmod1`$, a contributing label has $`n=Dhz`$ integral and its numerator on the $`x`$ circle is precisely this $`n`$. Its length in $`x`$ is the corresponding length in $`t`$ divided by $`D`$. At each center use the maximum.

For $`Q\ge1`$ integral the simultaneous dilation $`D_Q:(s,c)\mapsto(Qs,Qc)`$ has $`D_Q^{-1}U_T^R`$ given by replacing $`h`$ by $`Qh`$ with the same residue radii. A union over finitely many such observations uses the maximum radius at each residue on repeated labels. The new slow list remains in the allowed class by [the fixed multiple observation](../diffuse-exchange/shifts.md#4-several-ranges). Thus §2 and inclusion-exclusion give the same finite-bit approximation by Poisson voids on these gates, uniformly in sublists with the number of tests and their multipliers fixed.

For deletion of influential points use the larger gate

```math
U=\bigcup_{h\in L}\{(s,c):Dhc\in\widehat{\mathbb Z},
\ |NDhs|\le R\}.
```

It has volume $`u\le2R|L|/N`$. At $`u\to0`$ the upper comparison follows at once from $`F_L\le1`$ and $`\mathbb E P=O(1)`$. Otherwise pass to subsequences with $`u`$ bounded away from zero. For the maps $`A_n(s,c)=(s,nc)`$ the inclusions $`A_nU\subset U`$ hold for all positive integers $`n`$. On $`U`$ select a witnessing $`h`$ in fixed order. Its coordinate $`Dhc`$ has law under restricted volume bounded by $`2R|L|/N`$ times Haar probability on the integer subgroup, and divisibility of this coordinate by $`r`$ implies membership in $`A_r U`$. This verifies the [moving-window influence estimates](../diffuse-exchange/model.md#2-the-influence-estimate-with-a-moving-window).

The [rectangle comparison](../diffuse-exchange/model.md#3-the-rectangular-estimate) now works using $`U`$ for every envelope and the actual $`U_T^R`$ for the observations. Indeed the common smaller real scaling used there still gives $`D_Q z\in U_T^R\Rightarrow A_Q R_{Q^\circ} z\in U`$. All deletion losses, reading proportions and total influences are bounded using this same envelope. The actual normalized means are one before deletion. Sampling thresholds uses monotonicity of vacancy under shrinking a list and the $`2R/N`$ mean change per omitted label. The sample exceptional sets use a bounded number of bits, each with $`O_{D,k}(N\max L)`$ boundary points. This gives the same exceptional probability bound and retains the mean weight in front of the exceptional term.

## 4. Completing the pair bound

Use the exchange primes beyond all prime factors of $`D`$. The [$`p`$ independent classes of shifts](../prime-exchange/projections.md#1-a-single-prime) needed for projection have the joint Bernoulli approximation from §2 by applying it to every subset of the $`p`$ copies. At a cut $`p^a`$, labels with $`p^a\mid h`$ preserve their hit status under all shifts by $`j/p^a`$ in $`x`$, since the numerator increment $`Dhj/p^a`$ is a multiple of $`D`$. The [successive cuts and maximal inequalities](../prime-exchange/projections.md#2-many-cuts) therefore apply unaltered except for the fixed list-size and radius constants. They use monotonicity and the same mean loss bound as §3.

Use the [fixed-period transport](../prime-exchange/residues.md#2-the-transport) on $`W`$. Its observed assignments are the ones in Lemma 2, and the new slow tests enter only through the projected miss. For the [exceptional terms](../prime-exchange/exception.md#1-a-projected-exceptional-function), take the slow scale there to be $`\max L`$ as in [the ordered-list comparison](../diffuse-exchange/model.md#4-completing-the-comparison-with-a-faster-list). The estimates above give the required boundary complexity, and $`\max L=o(\min W)`$ supplies the averaging gap. Thus the [pair proof](../prime-exchange/pairs.md#2-projecting-the-slow-test) gives the second line of (5). This concludes Lemma 2.
