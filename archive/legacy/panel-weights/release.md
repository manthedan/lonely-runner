# Restoring the unrestricted residues

[Main results and proof index](README.md)

## 1. The initial output

Take the paired measure after (16) with output $`m,t'`$ from [Matching §1](repeated.md#1-coordinates-and-weights). All four centers of $`x,y,z_i,z_j`$ are distinct. At fixed $`m`$ and these four ordered labels, the output has density at most

```math
\frac{O(1)}{Bm}\, W_{z_i} W_{z_j}
  \quad\text{against }(s')^{-2}dt'. \tag{17}
```

Indeed the two normals are fixed up to sign by the output hits. The ratios $`f`$ are unchanged by scaling, and each chosen prime is the largest divisor prime of its $`f`$ at most $`L^2`$. Thus both primes, $`J',l',v`$ and the whole state are recovered. Apply [Last Prime (13)](../last-prime/reversal.md#1-output-at-a-variable-width) and (10), including the sum over underlying branches. In addition, for each slot $`i`$ and $`r\in\mathcal D_i`$ other than $`p_i,p_j`$ the output numerator of $`z_i`$ must be a unit at $`r`$. The matching formula gives this since $`U'/U_i`$ is a unit there and the change from $`n_{z_i}`$ to $`n'_{z_i}`$ agrees with unit scaling modulo $`r^{v_r(z_i)}`$, as in [Pivot Count (12)](../pivot-count/directions.md#2-transport-of-the-digits).

The next changes translate the four output hits together. Their displacements and errors, $`m`$, the primes, sets $`\mathcal D`$ and weights $`W_z`$ stay fixed. In particular they can be read from the four hits at any subsequent stage, with the same parameters. We use $`t'`$ also for the moving output.

## 2. The changes

Start from $`\mathcal D_i\cup\mathcal D_j`$ and skip all primes $`r`$ in the following cases.

* Skip $`p_i,p_j`$, and any $`r`$ with $`v_r(z_i)`$ or $`v_r(z_j)`$ below $`e_r`$.
* Skip all $`r`$ dividing any displacement between two of the four output hits.

Process the remaining primes independently in **decreasing** order. At $`r`$ every one of the four labels has level at least $`e=e_r\ge1`$. Allow uniform shifts of time by multiples of $`1/r^e`$. For every slot with $`r\in\mathcal D`$ there is exactly one class of shifts modulo $`r`$ where its extension numerator becomes divisible by $`r`$. Each slot giving such a class has level $`e`$, and if there are two classes they are distinct by the displacement test. Initially neither is occupied.

Writing $`j_r=1`$ or $`2`$ for the number of these slots, with probability $`1-j_r/r`$ make no change. With probability $`1/r`$ per indicated slot activate that slot by taking a uniform shift in its class. The following two facts will be used.

1. Both anchor ranks remain at most $`K`$. In fact at level $`e`$ the anchor numerators are units after any actual change, by nonagreement with the activated slot. At higher levels they are units even before this change by the same nonagreement. No factor of an anchor gcd can increase. The same conclusions on numerators hold for the other extension when activating a slot.
2. For any fixed four labels the kernel sends uniform time restricted and normalized on the allowed unit residues to uniform time on all the residues. More explicitly, fix the orbit under the shifts, first keeping all other coordinates fixed. Exactly a fraction $`1-j_r/r`$ of its uniform residues satisfy these unit tests. Starting with the indicator of these tests times uniform measure, the resulting measure is the constant $`1-j_r/r`$ times uniform measure. If counting only actual activations at $`r`$, the same upper bound holds with an additional restriction that the corresponding numerator is divisible by $`r`$. Other prime coordinates are unchanged.

Thus after processing through $`r`$, for the four fixed labels the bound (17) improves to

```math
\frac{O(1)}{Bm}\,\mathcal W(\log r)^{2\theta} \tag{18}
```

and at completion we can omit the logarithm. Indeed on each processed prime one has $`(1-j_r/r)(1-1/r)^{-j_r}\le1`$. This can be iterated starting with the bounding density in (17) with the indicated unit tests and dropping restrictions inside the shift orbits. Existence of the four hits, with the given errors, displacements and parameters, is itself unchanged by these shifts. The skipped prime factors of both weights together are bounded by an absolute constant times

```math
\exp\left(4\sum_{a,b}\sum_{l\mid D'_{ab}}\frac1l\right)
```

with $`a,b`$ running over the six unordered pairs of the four hits. Indeed a lower level costs only the reciprocal sum for $`u_i`$ or $`u_j`$ in (7). The displayed factor is invariant on each orbit and is bounded at the current time by $`\mathcal W`$ of (6). The logarithm in (18) pays for all smaller primes not yet processed, by the prefix bound (1).

## 3. The corresponding inputs

For an underlying branch in slot $`i`$ we keep a copy of its time at the input width $`s/N`$. Whenever the output shifts by $`j/r^e`$, shift this copy by

```math
k/r^e,\qquad k\equiv (U_i/U')j\bmod r^e.
```

Both multipliers are units there. Thus $`l_i`$ changes by $`\gamma k/r^e`$ while $`l'`$ changes by $`\gamma j/r^e`$. This preserves exactly the residue matching with the moving output, since at all other primes the two changes vanish modulo the prime parts of $`\gamma`$. The lifts have the original displacements and hit errors. The input copy at a changed prime obeys the same numerator tests as its slot at the output by the unit scaling.

We retain changes on which the count $`C_{z_i}`$ defined in [Inputs §2](inputs.md#2-orbits-and-a-conditional-count) stays at most $`K`$ at this **input copy**, and likewise for $`j`$. It need not be bounded at the output. For each initial pair the conditional probability of retaining both bounds throughout is at least $`\tau^2/2`$ for large $`N`$.

Indeed for each slot consider independent Bernoulli activations at probability $`1/r`$ over its whole $`\mathcal D`$ as in the conditional count test, with activated valuation one. Use independent such strings for both slots. The two counts pass with probability at least $`\tau^2`$. Ignoring skipped primes in this trial can only improve success. At the processed primes the joint activation law differs in total variation by $`O(\sum_{r\ge U}1/r^2)`$, since only primes with two eligible slots need adjustment and the two Bernoulli trials at such a prime give mass $`1/r^2`$ to two activations. The chance of any activation causing valuation above one in the gcd is also $`O(\sum_{r\ge U}1/r^2)`$, by uniformity within its residue class. At primes activated for the other slot the gcd can only decrease. Thus with the stated lower probability the two counts are bounded at every step by divisibility.

Impose one further test only when a change actually activates a slot at $`r`$. Require that immediately afterwards there be no hit of level below $`e_r`$ at any center other than that of the activated extension, at the current width $`s'/N`$. We count the first failure of this test on paths satisfying the two count bounds up through that step. The [multiplicity bound](recovery.md) will show that the total cost is $`o(1)`$ with a rate.
