# An enlarged observation for the recurring points

[Results](README.md) · [Carrier marks](marks.md)

## 1. Setting and conclusion

Use the all-prime process with extra marks of [the conditional pair law](../prime-locality/recurrent.md#1-ordinary-process). The points with some recurring real gap form $`Y`$, and the remaining process is $`Z`$. Write $`\mathcal K`$ for the real Kronecker factor, including the real component. We construct an enlarged observation $`\mathcal B\supseteq\mathcal K`$, allowed on a stationary extension, with the properties below.

1. Given $`\mathcal B`$, the intensity of $`Z`$ is still

```math
dg\,\alpha_Z(dx) \tag{5}
```

on the ordinary positions $`g=(s,\lambda)\in\mathbb R\times\widehat{\mathbb Z}`$ and extra marks $`x`$. Here $`\alpha_Z`$ is its real component intensity on these marks.
2. The candidate positions for $`Y`$, taken from the atoms of $`\mathbb E[Y\mid\mathcal K]`$ on positions, carry **conditionally pairwise independent** observations. The observation at one position is whether it is occupied and, if so, the extra mark. The conditional law is given $`\mathcal B`$, so some of these observations can already be certain there.
3. Querying any one of the observations in addition to $`\mathcal B`$ still leaves (5) unchanged.

The construction can be made in the full adelic extension, with all three properties simultaneously on every ordinary cell and with $`\mathcal B`$ invariant as a factor under translations and positive rational dilations there.


## 2. The extended setting

Use [the full extension and Kronecker observation](../prime-locality/recurrent.md#2-the-extended-process-and-its-factor). On positions $`G=\mathbb R\times\mathbb A_f`$, the full real Kronecker factor $`\mathcal B_0`$ is an affine-invariant factor. Indeed these maps carry real ergodic components to real ergodic components and intertwine the time flows up to constant rescaling. It contains the invariant events and satisfies [the hypotheses (1) and (2)](factor.md#1-hypotheses) by the cited conditional intensity formula and broad count convergence there. Choose the maximal factor $`\mathcal B`$ as in [the relative square lemma](factor.md#1-hypotheses).

Let $`X=Y+Z`$ and take $`\Theta=\mathbb E[X\mid\mathcal B_0]`$ on positions without extra marks. Its atoms are exactly the indicated candidates, since (5) for $`\mathcal B_0`$ is diffuse. In the full space, with $`c`$ the intensity of $`X`$ per unit volume, there is a constant $`\gamma\in[0,c]`$ such that

```math
\mathbb E[\Theta(dg)\Theta(dh)]
  =c^2\,dg\,dh+\gamma\,dg\,\delta_g(dh). \tag{6}
```

For clarity, the proof of [the white covariance identity](../prime-entropy/white.md#2-a-conditional-mean) applies to any affine-invariant factor. The centered $`X`$ count map has squared norm $`c\|f\|_2^2`$ at test $`f`$ by product pairs. Its composition with conditional expectation gives a positive covariance form bounded by $`c`$ on $`L^2(G)`$. Translation symmetry gives a scalar Fourier multiplier. Rational dilation symmetry makes it constant on each real half-space by the invariant function lemma. Reality and symmetry make the two constants equal, proving (6).

At fixed $`\delta>0`$ use the carrier $`C`$ of atoms of $`\Theta`$ of mass at least $`\delta`$. Its intensity is finite and its second factorial measure is bounded by $`\delta^{-2}c^2`$ times product Haar measure by (6) away from coincident positions. Mark each such site by the observation in §1. These are equivariant marks. Apply [the marks theorem](marks.md#1-carrier-hypothesis) and decrease $`\delta`$ to zero. Almost surely all actual $`Y`$ points are on these lists by [the candidate construction](../prime-locality/recurrent.md#3-querying-the-atoms). This proves all three assertions in the extended setting, using countably many determining sets for the extra marks.


## 3. Returning to the original labels

On the ordinary cell of the extension the observed law has a common independent Haar translation of its finite labels incorporated. If the original process was already stationary under this translation, no further change is needed. In general let $`H`$ denote the random shift used to make this law. We explain how to retain the enlarged factor even when the unshifted process is desired.

Join the original process with $`H`$ to the full extension independently over their common translated ordinary process. This is a real stationary joining since the conditioning map intertwines real shifts. The conditional distribution of $`H`$ given the translated ordinary process is real-translation invariant, as $`H`$ is fixed by that action. It is thus measurable on the ordinary real invariant factor, which lifts into $`\mathcal B_0`$. Consequently giving $`H`$ as well as $`\mathcal B`$ does not change the conditional law of any full-space observations. We may undo the shift in the three identities and use $`\mathcal B\vee\sigma(H)`$ on this extension.

Here is why the original $`\mathcal K`$ is included and the candidate lists are indeed the asserted ones. The independent augmentation of the original process by $`H`$ has Kronecker factor $`\mathcal K\vee\sigma(H)`$. Equally, in the translated description that augmentation has Kronecker factor generated by $`H`$ and the Kronecker factor of the translated ordinary process. Indeed the conditional distribution of $`H`$ just described is constant on each real component of that process, so its addition gives the product with a time-invariant variable separately over each such component. In either description one obtains the components by first fixing the old component and the added variable. Use [naturality of Kronecker projections](../prime-peaks/prediction.md#1-the-factor) for the ordinary observations within the full extension. Thus the original conditional measures and component rates are just the translated ones with the shift undone. This gives the required interpretation without assuming finite-coordinate stationarity in the original process.
