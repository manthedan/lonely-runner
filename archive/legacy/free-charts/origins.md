# Reanchoring a measurable map

[Theorems](README.md) · [Conditional moments](moments.md) · [Averaging](averaging.md)

## 1. Actions on charts

Use the space of measurable functions $`U\to U`$ modulo null sets with local convergence in measure. It is Polish, for example by using an equivalent probability on the input and a bounded complete metric on the output. We can keep the inverse as well. Being measure-preserving is tested on a countable generating ring, and the two composition identities almost everywhere are Borel conditions. In fact versions can be evaluated jointly measurably as follows.

Use averages over shrinking intervals on $`\mathbb R`$ and shrinking translates of $`(n!)K`$ on $`F`$. At an input take the approximate value, meaning the limit in probability of the output on these neighborhoods to a constant. Use zero where this fails. This is Borel by testing convergence of the output distributions to a point mass. These versions represent the original functions almost everywhere by differentiation, using martingale convergence on compact open sets in the finite case. One can check this on the inverse images of a countable open base. Translating the input and adding a constant to the output transports all existing approximate values.

We explain stationarity and group laws with almost sure identities for each fixed choice of parameters. They suffice for conditional expectations, and hold on the same full measure set for countably many chosen parameters. Use the convention that $`T_a`$ in the changed coordinate subtracts $`a`$ and reanchors all charts of this coordinate, using approximate values.

At zero the approximate values exist and equal zero almost surely. Indeed this is true after reanchoring at almost every $`a`$ by the preceding paragraph, and we can use invariance. For any fixed $`v`$, at almost every $`a`$ both $`a`$ and $`a+v`$ are good evaluation points almost surely, and

```math
T_v T_a=T_{a+v}.
```

Thus $`v`$ is a good evaluation point almost surely and $`T_v`$ preserves the law. Applying composition to good evaluations gives the group identities for all fixed arguments, including the rules with the other translations and dilations. The latter rules also follow first at almost every argument by Fubini, then at fixed arguments by taking differences. These statements apply to charts without a process as well.

## 2. The inverse action

For one chart $`J`$ change the translations in its coordinate to

```math
S_b\omega=T_{J^{-1}(b)}\omega. \tag{4}
```

Here all charts and the process are included in $`\omega`$, if present. For bounded nonnegative $`f`$ and nonnegative integrable $`w`$,

```math
\begin{aligned}
  \mathbb E\int w(b)f(S_b\omega)\,db
  &=\mathbb E\int w(J(a)) f(T_a\omega)\,da\\
  &=\mathbb E\int w(-J(-a)) f(\omega)\,da
    =\mathbb E f\int w(b)\,db.
\end{aligned}
```

The second equality uses the value at $`-a`$ of the reanchored chart. Hence $`S_b`$ is measure-preserving for almost every $`b`$. On that same set up to null sets the inverse map in the new sample is $`v\mapsto J^{-1}(v+b)-J^{-1}(b)`$, modulo null sets. This follows by inverting the reanchored map for almost every $`a`$ and changing variables. Thus the inverse chart is itself admissible under the new translations, and has approximate value zero at zero.

Here are details for using (4) at fixed arguments on the whole extension. For fixed $`v`$ and almost every $`b`$, both inverse values $`a=J^{-1}(b)`$ and $`a'=J^{-1}(b+v)`$ are good and are good evaluation points of all original charts, almost surely. After $`S_b`$ the inverse has approximate value $`a'-a`$ at $`v`$. Composition in (4) therefore gives $`S_v S_b=S_{b+v}`$ almost surely. In particular $`S_v`$ preserves the law. For fixed $`u,v`$ use this identity with a common generic $`b`$ and successive arguments $`v,u`$ or just $`u+v`$ to obtain the group rule. Commutation with unchanged translations and covariance under dilations likewise hold first almost everywhere in $`b`$ by the chart rules, then at each fixed argument by composition.

The two actions have the same invariant field, since almost sure invariance for almost every shift passes both ways by the volume change and gives invariance for every fixed shift by composition. The same argument transports equivariance statements about the points, carrying along their identities. Where a point action on a standard Borel factor is needed, use the [representation by translates in local function spaces](../pair-criteria/observations.md#1-mark-rates-and-invariant-data). It uses only joint measurability and identities almost surely for each fixed choice of group elements.

## 3. The changed process and the union

By [conditional moments](moments.md) the points avoid any null set prescribed by the charts, and their images have the same first and factorial pair intensities. In particular $`X^J`$ is locally finite and simple, and inversion recovers the points almost surely. Under $`S_b`$ this process translates by subtraction of $`b`$. Indeed the pointwise formula holds for almost every original reanchoring parameter by conditional first intensity and Fubini. Change variables and take differences to obtain it for every fixed $`b`$. The unchanged translations and dilations have the ordinary actions. This proves Theorem 1(2).

Apply [the maximizing union argument](../tree-charts/charts.md#2-the-union) to all real and finite lists. To spell it out, join countably many admissible couplings conditionally independently given $`X`$. The joined law is admissible by uniqueness of conditional kernels for each fixed translation and dilation. A list pulls back equivariantly by §2 and has intensity bounded by that of the original points. Take the supremum of expected counts in $`[0,1]\times K`$ over all such countable unions. Joining a sequence approaching the supremum attains it. Any further list adds no points by stationarity and countable exhaustion. In particular two conditionally independent copies of the maximizing family give the same membership bits at every point, proving measurability on $`X`$. This gives Theorem 1(3).
