# Limits, coincidences and rates

[Theorems](README.md) · [Sampling](sampling.md) · [Minimization](minimum.md)

## 1. Weak convergence

Use locally finite integer point measures on $`G\times S'`$ with vague convergence, allowing multiplicity. A uniform first intensity bound $`dg\,\alpha`$ with finite mark measure implies tightness in law. Indeed Markov's inequality on relatively compact open sets exhausting the space gives simultaneous count bounds with summable exceptional probabilities. These bounds give relative compactness by vague selection on an exhaustion, and limits are still integer point measures.

Take a subsequential weak limit $`\Xi`$ from [Sampling](sampling.md). The fixed affine transformations act continuously on point measures, so the limit has all the invariances from §2 there. The integer translations in finite coordinates are dense in $`K`$. Invariance under each division gives invariance under its inverse too, so conjugation gives a dense group of translations in the finite adèles. The listed time translations are dense as well. Continuity gives full affine invariance.

For the first version of Lemma 4 the bounds on the first intensities converge vaguely to $`dg\,\beta_0`$. The pair bounds in (5) converge to the integrals against $`(dg\,\beta_0)^{\otimes2}`$. Indeed multiplication of finite measures on the compact mark space is weakly continuous and the events $`E_n`$ shrink in the weak topology. For the second version we get the two stated averages instead.

Nonnegative continuous compactly supported tests preserve the first bound in the limit by truncating their integrals. For the second bound truncate the integral of $`f_i`$ against the square of the point measure at a fixed number. It is a bounded continuous function of that measure. This follows by approximation by sums of product functions on a compact neighborhood of the support, using local mass bounds along every vaguely convergent sequence. Apply (5) with $`n`$ larger than the truncation, then take the limit and remove the truncation. By the choice of the tests the pair bound holds on the open set of distinct times. In particular there are almost surely no individual marks outside $`S`$ by the first bound.

Coverage passes even for measurable shapes. Put $`u(g,x)=1_{\{-g\in D_x\}}`$. Given $`\varepsilon>0`$ pick a continuous compactly supported function $`v:G\times S'\to[0,1]`$ with

```math
\int |u-v|\,dg\,d\alpha<\varepsilon.
```

This is possible by regularity and integrability. The expectation of $`(k-\int v\,d\Xi_n)_+`$ passes to the limit by continuity. Replacing $`v`$ by $`u`$ costs at most $`\varepsilon`$ in expectation on either side by the uniform first bound. From (6) the expected deficit for $`\Xi`$ is at most $`2\varepsilon`$, and hence zero. This proves Lemma 4.

The same closedness argument applies to any sequence satisfying fixed first and off-diagonal bounds as in Lemma 4 and almost sure coverage. In particular it imposes no uniform bound on the diameters of the shapes.

## 2. Grouping coincident points

Consider any affine-invariant law of a point measure as in §1 with first intensity bounded by $`dg\,\alpha`$, and pair intensity on distinct real times bounded in positions by $`c^2\,dg\,dg'`$ after forgetting the marks. Here $`c<\infty`$. Group all points at each position into one point carrying the nonempty finite multiset of individual marks there, called a cluster. This is measurable by enumerating points in bounded windows. The mark space of clusters is standard Borel by sorting in a Borel realization.

In fact almost surely two different clusters cannot have the same real time, by the [projection argument](../prime-removal/transfer.md#1-two-facts-about-projection-laws). Let $`r`$ be the expected number of occupied real times per unit time in the finite cell $`K`$. It is finite. In each of the $`d`$ residues modulo $`d`$ in this cell the analogous number is $`r/d`$ by translation and dilation invariance. Thus the sum counts each occupied time just once almost surely, using integer translates of the unit time window. Exhaust positive integers $`d`$, then exhaust the finite coordinates by $`(n!)^{-1}K`$ using dilation. Only one finite coordinate is possible at each occupied time.

It follows that cluster counts on compact windows have finite second moment. Their first intensity is bounded by that of the individual points in positions, and their ordered factorial pair intensity in positions is bounded by $`c^2\,dg\,dg'`$ on the entire space.

## 3. Recovering the product

We give the argument to handle arbitrary cluster marks. Take the real translation component intensity of clusters per unit time in the cell $`K`$, a random finite measure $`\eta`$ on cluster marks. For each residue $`j`$ modulo $`d`$, take the corresponding measure times $`d`$, denoted by $`\eta_j`$. Then

```math
\eta=\frac1d\sum_{j=0}^{d-1}\eta_j.
```

Each $`\eta_j`$ has the same distribution as $`\eta`$, by transforming the cell and using the time averages for the real action. Every bounded mark test on these measures has finite second moment. Thus equality in the square inequality gives $`\eta_j=\eta`$ almost surely by countable determination. Consequently the rate is unchanged by division by $`d`$ and by translations in $`K`$, as well as by real translations. This suffices for invariance under the full affine action. Conditioning on $`\eta`$ preserves the symmetries and gives first intensity $`dg\,\eta(dC)`$. One can first condition for a countable dense group of translations and then use continuity, realizing the cluster marks in a compact space.

For bounded nonnegative $`u(\eta), f_1(C), f_2(C)`$, weight the ordered pairs of clusters by their product, with $`f_i`$ applied to the respective members of the pair. The expected measure in positions has bounded density by §2. Simultaneous translation removes the first coordinate from this density in the variables root and difference. Simultaneous dilation and [one-variable ergodicity](../ratio-root/palm.md#2-a-one-variable-ergodicity-argument) make the remaining function of the difference constant on each real sign.

Both constants equal

```math
\mathbb E[u(\eta)\eta(f_1)\eta(f_2)].
```

Indeed integrate over two unit time intervals with finite labels in $`K`$, averaging the second interval over positive real shifts from $`2`$ to $`T`$ and taking $`T\to\infty`$. The mean ergodic theorem applies by the second moments and gives this formula for the positive sign. Reverse the shifts for the other sign. Testing on countable determining families proves that the cluster pair intensity given $`\eta`$ is exactly $`(dg\,\eta(dC))^{\otimes2}`$.

After flattening again, with $`\gamma=b(\eta)`$, we therefore have first intensity and ordered pair intensity at distinct real times given respectively by

```math
dg\,\mathbb E\gamma,\qquad
\mathbb E\big[(dg\,\gamma)^{\otimes2}\big]. \tag{7}
```

This follows by summing over members using monotone convergence. In the applications the individual rates are finite almost surely by the first intensity bound and positive by the covering requirement. Equation (7) identifies both bounds needed in [the minimization](minimum.md).
