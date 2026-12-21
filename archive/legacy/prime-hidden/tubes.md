# A real direction of finite rational dimension

[Statement and proof index](README.md)

Mark one positive real class as [in the class construction](profiles.md#2-real-classes-and-marking), condition on its speed intensity and now write $`c`$ for the selected rate. Work in an ergodic component $`\xi`$ of this marked process, in which all observed displacements of the selected points have real gaps in a fixed countable group. Let $`a(h)`$ denote the frequency of a real gap $`h`$ between selected points, per selected point, including $`a(0)=1`$. Let $`V\subset\mathbb R`$ be the rational span of the support of $`a`$. Give it the discrete topology.

## 1. Tightness

Let $`z_t`$ be the real gap from the first selected point at or after zero to the first at or after $`t`$. This is a measurable cocycle into $`V`$ under time translations. We say the class is tight in this component if

```math
\lim_{T\to\infty}\frac1T\int_0^T
\sum_h\Pr_\xi(z_t=h)^2\,dt>0. \tag{2}
```

The limit exists by [the difference cocycle argument](../prime-atoms/cocycles.md#1-a-difference-cocycle). By the [countable cocycle lemma](../prime-atoms/cocycles.md), tightness is equivalent to having centers $`b(t)`$ in a finitely generated subgroup $`D`$ of $`V`$, and a vector $`u\in D\otimes\mathbb R`$, with

```math
b(t)=tu+O(1),\qquad
z_t-b(t)\text{ uniformly tight in the discrete group }V. \tag{3}
```

Indeed the converse follows by Cauchy on any fixed finite set carrying more than half of the centered mass at all times. Write $`L`$ for the linear extension of physical evaluation to $`V_\mathbb R=V\otimes_{\mathbb Q}\mathbb R`$. We have $`L(u)=1`$ by tightness of the two waiting times. The vector $`u`$ is unique, since any two centers differ in a fixed finite set by the same tightness.

Under projection to residue $`j\bmod d`$ the new cocycle in the projected samples is $`(z_{dt}+e_{dt}-e_0)/d`$, where $`e_s`$ is the gap between the old reference and the first reference at or after $`s`$ having residue $`j`$. These variables are uniformly tight in $`V`$ by stationarity and positive rate. Thus the projected cocycle has centers $`b(dt)/d`$, giving (2) in the projection. Conversely (2) there implies (2) here by the same formula. The drift is unchanged by uniqueness, using the canonical inclusion $`V'\subseteq V`$ for the projected span. In particular tightness is a measurable property preserved in every projection.

## 2. Recurring profiles force tightness

In a component where (2) fails, fix any $`\delta>0`$. Choose $`\tau>0`$ so that points with preceding gap less than $`\tau`$ in this class have rate below $`\delta c/4`$. This is possible by simplicity. For any $`h`$ with $`a(h)\ge\delta`$, pairs at this gap with both preceding gaps at least $`\tau`$ have rate at least $`\delta c/2`$, since each point can rule out at most two occurrences. Whenever $`|t-h|\le\tau/2`$ these pairs give

```math
\Pr_\xi(z_t=h)\ge\tau\delta c/4.
```

Indeed use the intersection of the two preceding intervals of length $`\tau`$ after shifting the second by $`-t`$. These intervals of acceptable reference times are disjoint for different first points. Integrating the sum of squares in (2) shows there are $`o(T)`$ such gaps in $`[0,T]`$. The negative side follows by reversal. Hence

```math
\frac1T\sum_h(1-|h|/T)_+a(h)^2\to0. \tag{4}
```

For the small amplitudes bound $`a(h)^2`$ by $`\delta a(h)`$ and let $`\delta`$ tend to zero. The sum with $`a(h)`$ replacing $`a(h)^2`$, divided by $`T`$, equals $`\mathbb E_\xi N_T^2/(cT^2)`$ for the selected count on $`[0,T]`$. This tends to $`c`$ by mean-square ergodicity. Its expectation over components is $`c+1/T`$ by the product pair formula. Thus it converges in mean and (4) holds in mean upon inserting the indicator that (2) fails.

Apply the [profile comparison](profiles.md#1-a-comparison-of-profiles) to the selected process with weight the profile frequency itself, multiplied by the indicator of failure of (2). Its density per unit root time is constant on each half-line. On averaging against $`T^{-1}(1-|h|/T)_+`$ the result is bounded by $`c`$ times the mean in (4) with this indicator, since the profile frequency is at most the real frequency. Thus no such profiles recur. In using the selected process alone, a marked component projects to an ergodic component of this factor. The frequencies and (2) use only that factor.

Every pair with a recurring profile for the original process which lies in the selected class has a recurring profile also after selection almost surely. In a marked component there are only countably many positive original classes of $`(h,E)`$ in the image component. The union of those with zero mass in the selected pair law has no observed selected pairs. Equivalently, one can test the measurable conditions of positive original and zero selected frequency first within each marked component. Exhausting the selection thresholds proves that every original pair with recurring profile belongs to a positive tight real class almost surely.

## 3. Splitting into rational cosets

In the tight case let $`U\subseteq V`$ be the smallest rational subspace with $`u\in U_\mathbb R`$. It has finite positive dimension $`r`$. In a rational basis of any finite-dimensional space containing the drift, take the common kernel of all rational linear equations vanishing on the drift. This construction is independent of the ambient space. It gives the same $`U`$ in every projection, and the coordinates of $`u`$ in any rational basis of $`U`$ are rationally independent.

The objects above are measurable using countable enumerations. For example one can take the first finite set such that for every positive integer $`n`$ a translate carries more than half the mass of $`z_n`$, then the first translating center $`b_n`$ in a fixed enumeration. By (3) these centers differ from $`b(n)`$ in a fixed finite set, hence span a finite-dimensional rational space and $`b_n/n\to u`$ there. Membership and limits in any finite span can be read using rational linear combinations of the enumerated atoms and coordinate limits.

Partition the selected points into time cosets of $`U`$. Almost surely **every occupied coset has positive rate**. To see this, project (3) to $`V/U`$. The image of $`D`$ lies in a lattice in its real span, and the centers have bounded images there. Thus the image of $`z_t`$ is uniformly tight in the discrete quotient. For any $`\epsilon>0`$ discard points with preceding selected gap less than $`\tau`$, choosing $`\tau`$ so the discarded rate is at most $`\epsilon`$. Choose a finite subset $`F\subset V/U`$ missing $`z_t\bmod U`$ with probability at most $`\tau\epsilon`$ uniformly in $`t`$. Apart from the discarded points, the expected number in $`[0,T]`$ outside the cosets obtained by adding $`F`$ to the reference coset at zero is at most $`(T+\tau)\epsilon`$. Integrate over their disjoint preceding intervals as in §2. Each coset has an almost sure limiting rate by the [class marking argument](../prime-atoms/classes.md#1-weights-of-the-classes) within this component. Consequently zero-rate cosets among the indicated finite collection contribute $`o(T)`$ in expectation, by uniform integrability of $`N_T/T`$. The union of all zero-rate cosets is stationary. Its rate is at most $`2\epsilon`$ for each $`\epsilon>0`$, proving the claim.

Membership in one such coset is preserved on retained points since $`U`$ is rational and unchanged. Hence rates in these cosets on each speed set are preserved in every projection by the same sum-of-squares argument as [for the real classes](profiles.md#2-real-classes-and-marking). Apply this on the marked law restricted to tight classes. Any of the cosets can now be selected by the same threshold construction. We may also mark finite tuples, as in [the tuple construction](../prime-lattices/classes.md#1-marking-a-tuple), summing over the relevant choices and conditioning on their speed intensities. The product pair law and residue projection invariance still hold.

In a component with one such coset marked, the new reference displacement $`w_t`$ in that coset differs from $`z_t`$ by a uniformly tight variable in $`V`$, using the two reference times as in §1. The image component on forgetting the coset is an original marked component, using domination by the finite threshold bound. In particular (3) remains valid for $`w_t`$. We have $`w_t\in U`$. After choosing a rational projection of $`V`$ onto $`U`$ to apply to both sides of (3), the centers can be taken in a lattice in $`U`$ of full rank, still with drift $`u`$. In fact $`U`$ is the rational span of observed displacements of this new color. Otherwise (2) applied inside their rational span supplies a smaller space containing the drift, contradicting minimality. This shows that all data needed below can also be recovered in the factor consisting of the new color alone.
