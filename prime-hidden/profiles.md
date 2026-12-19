# Real gaps and prime agreement

[Statement and proof index](README.md)

Use the process of [§1 of the statement](README.md#1-setting), with all finite marks retained. We work with standard Borel configuration spaces and real translation as in [the component and typical point conventions](../prime-atoms/frequencies.md#1-pair-measures-in-a-component). Almost every component has the original first intensity. Write $`c>0`$ for the rate per unit time and $`\Pr^*_\omega`$ for its typical point law. This is obtained by summing over roots in $`[0,1)`$ and dividing by $`c`$ in the component $`\omega`$. For a pair rooted at $`i`$ and ending at $`j`$ write

```math
h=s_j-s_i,\quad E=\{p:\lambda_i\equiv\lambda_j\bmod p\},
  \quad L(P)=\sum_{p\le P}1/p.
```

All pairs considered here are ordered and distinct. Almost surely every pair satisfies $`\#(E\cap[1,P])/L(P)\to1`$ by the product pair law. Indeed the finite difference is Haar under the pair law in any bounded gap window. Independence at different primes gives convergence in mean square, then almost surely at successive square values of the reciprocal sum and everywhere by monotonicity.

## 1. A comparison of profiles

Write $`E\sim F`$ if

```math
\#\big((E\triangle F)\cap[1,P]\big)=o(L(P)).
```

This is a Borel equivalence relation. Within a component define

```math
b_\omega(h,E)=\Pr^*_\omega
\{\text{a point occurs at real displacement }h
\text{ with agreement set equivalent to }E\}.
```

No measurable transversal of the equivalence relation is required. This is a jointly measurable test by integrating the defining Borel function. We say a pair has a recurring profile if $`b_\omega(h,E)>0`$. This includes recurrence of the real gap and the whole valuation vector of the finite difference.

**Lemma.** For $`\phi:[0,1]\to\mathbb R`$ continuous, the expected ordered pair measure per unit root time weighted by $`\phi(b_\omega(h,E))`$ has constant density in the positive gap and constant density in the negative gap. The conclusion holds for the indicator of a recurring profile. One may include any additional bounded measurable weight of the pair and the process which is translation invariant and preserved on each retained pair upon projection.

Here a weight is preserved if one uses the same measurable rule in the projected sample. All assertions are almost sure. If the weight uses the component, take the projected component to be the direct image of the original one, which is ergodic because the projections intertwine the flows up to rescaling.

For a fixed prime $`p`$ keep both endpoints only if $`p\in E`$, projecting to the root residue $`j\bmod p`$. The new gap is $`h/p`$ and the agreement set has changed at most at $`p`$. The new frequency is therefore

```math
b'=\Pr^*_\omega
\{\text{a point at gap } h,\ F\sim E,\ p\in F
\mid\lambda_{\mathrm{root}}\equiv j\bmod p\}, \tag{1}
```

where $`F`$ is the agreement set in this test. Nonrecurring profiles cannot become recurring. Let $`a_{p,j}`$ denote the same expression with the condition $`p\in F`$ deleted. At fixed $`\omega,h,E`$ orthogonality of the centered spaces of functions of the different prime residues gives

```math
\sum_p \frac1p\sum_{j\bmod p}
(a_{p,j}-b_\omega(h,E))^2\le1.
```

Suppose $`b=b_\omega(h,E)>0`$ and $`E`$ satisfies the count asymptotic above. Condition a first pair on this gap and equivalence class. Its root residue probabilities are at most $`1/(pb)`$. For each prime evaluate the right side of (1) at this residue, even when the first pair would be discarded. The expected absolute error in replacing $`a_{p,j}`$ by $`b`$ tends to zero. That in replacing (1) by $`a_{p,j}`$ is at most

```math
\frac{\Pr^*_\omega\{\text{a point at gap }h,\ F\sim E,\ p\notin F\}}
{b}.
```

Sum these estimates over $`p\in E`$ through $`P`$ and divide by $`L(P)`$. The first contributes $`o(1)`$ by the count asymptotic. The second does too by dominated convergence, since each such $`F`$ omits only $`o(L(P))`$ elements of $`E`$. Replacing $`E`$ in the sum of bounded errors by the actual set of the first pair costs $`o(1)`$ almost surely by equivalence. We obtain

```math
\frac1{L(P)}\sum_{p\le P,\ p\in E_{\mathrm{first}}}|b'-b|
  \longrightarrow0
```

in probability within each positive class.

In each bounded gap window, the positive classes of $`(h,E)`$ are countable in each component since they are disjoint sets of positive mass. The errors vanish on zero classes. Hence convergence in probability holds for the full pair law there by integrating the probability of exceeding any fixed tolerance, first within each component and then over components. The errors are dominated in the displayed average by $`\#(E_{\mathrm{first}}\cap[1,P])/L(P)`$, bounded in mean square under the full pair law. We obtain convergence in mean, also after applying $`\phi`$ by uniform continuity.

Now use the [change of real scale](../prime-atoms/frequencies.md#3-real-rescaling). For the bounded weighted density $`f`$ and compactly supported continuous $`g`$ on the positive half-line insert the normalized count of agreeing primes, make the replacement just justified and sum over root residues. Each projection uses an interval of root times of length $`1/p`$, so

```math
\int g(h) f(h)\,dh=
  \lim_{P\to\infty}\frac1{L(P)}
\sum_{p\le P}\frac1p\int g(h)f(h/p)\,dh.
```

The logarithmic block argument of the cited proof gives invariance under every fixed positive dilation of the left density, hence the assertion. Use reversal for negative gaps and increasing continuous approximation for the indicator.

## 2. Real classes and marking

Let $`\Gamma_\omega\le\mathbb R`$ be generated by the atoms of the component's **real** displacement measure, ignoring all marks. Its time cosets partition the points into real classes. Two points are in the same class almost surely exactly when their real difference is a component atom. Indeed the countably many nonatoms of this group have no observed pairs, by exhaustion on bounded windows. In any fixed residue projection this equivalence is preserved among retained pairs. The projected real displacement measure is obtained from a submeasure of the original one, multiplied by the modulus and with the real gap scaled down by that modulus. A nonatom remains a nonatom, and any atom observed among retained pairs occurs at a projected atom, by the same countability argument.

Use the [class marking construction](../prime-atoms/classes.md#1-weights-of-the-classes), here with rate $`W(C)`$ counted in points per unit time. It gives $`\sum_C W(C)\le c`$, with each rate the almost sure limit and the invariant projection on the space summed over real classes. For every speed set, the analogous rate on the class is the average of the rates on its projections to all residues of a fixed modulus, counting an empty projection as zero. By equality in law and Jensen applied to the sum over classes of squared rates, these rates are unchanged in every projection. This repeats [the rate transfer](../prime-atoms/transfer.md#2-classes-and-their-rates) using the equivalence just proved. In particular every positive class projects to one positive class, with a bijection at each residue.

We may mark a class above any fixed positive rate threshold by summing over choices and normalizing when nonzero. Its marginal on the original process is dominated by a fixed multiple of the original probability. We can then condition on the marked class speed intensity measure. The [colored product pair argument](../prime-atoms/transfer.md#3-a-product-formula-with-one-class-marked) applies verbatim since all rates are preserved. In every resulting component of the marked real flow, almost surely all observed real displacements within the selected class are atoms of its own displacement law. This follows because they belong to the countable set of original real atoms in the image component, as in [the tuple construction](../prime-lattices/classes.md#2-displacements-of-one-color-in-a-marked-component).

Almost surely no pair with recurring profile lies in a class of rate zero. Indeed use the last part of §1 with the extra indicator that the root's class has rate zero. The weighted pair density is constant on positive gaps. Its averages against a unit triangular window shifted to separations between $`1`$ and $`T`$ converge to zero as $`T\to\infty`$. They are bounded by the corresponding correlations for pairs in one class of rate zero, since recurring profiles require a common real class. On the space summed over classes the unit-window count multiplied by the zero-rate indicator has zero invariant projection, so mean ergodicity gives this bound. Reversal and exhaustion give the assertion.
