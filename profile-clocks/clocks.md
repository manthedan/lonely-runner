# A countable family of observations with triangular shear actions

[Statement and proof index](README.md)

## 1. Joint limits

Take the selected sublists $`W_N`$ and indices from [valuation classes](classes.md). Record all clocks of [the experiment](README.md#2-observations-and-proof) as a countable tuple of raw counting measures. Use label

```math
b_v=(x_v,(j_p(v),u_{v,p})_p),
  \qquad u_{v,p}=v p^{-m_{p,j_p(v),N}}.
```

Compactify each countable discrete index space by adjoining one point if needed, and each tag space by taking $`\mathbb Q_p\cup\{\infty\}`$. Then the extra labels lie in a compact metric space.

Each clock separately has the [unshifted return law](../cluster-pairs/process.md#1-roots-and-clusters) at finite $`N`$, because adding $`c_N^\gamma\in\mathbb A_f`$ to the finite coordinate of a uniform quotient sample preserves its law. Changing representatives merely reindexes $`z`$. Consequently the individual laws are tight. Their countable tuple is tight by taking products of compact sets with summable failure probabilities. After passing to a subsequence, take a joint limit $`\omega=(X^\gamma)_{\gamma\in\Gamma}`$ and a vague limit $`\rho`$ of $`N^{-1}\sum_{v\in W_N} x_v\delta_{b_v}`$ on compact speed ranges. We group roots at equal times separately in each clock.

Use $`X=X^0`$ and $`\eta=ds\,\tau`$ for its cluster intensity. Each marginal has [the exact factorial pair measure](../cluster-pairs/README.md#1-the-theorems) and the raw bound $`ds\,da\,\rho(db)`$ for roots. All indices are ordinary finite indices and all tags are nonzero and finite at almost every limiting label, by the tightness of the index and offset pairs on each compact speed interval. Use compact open annuli for the tags and finite sets for the indices, then exhaust and take the countable intersection over primes. The same holds at every root almost surely by the raw bound.

At any one cluster and prime $`p`$ there is just one index $`j_p`$ among all its roots, and one common coordinate $`\lambda_p=a_p/u_p`$. Indeed for a given clock at a finite shared center $`z`$ two roots in the same class have this common coordinate. For a label of a higher class $`j'`$ the finite coordinate at that prime is

```math
a_p'=u_{v',p}\,p^{m_{p,j',N}-m_{p,j,N}}\lambda_p
```

if a lower class $`j`$ is also present. On fixed compact windows with tags on compact annuli this tends uniformly to zero, since the lower root there bounds $`|\lambda_p|_p`$. By convergence of grouped marks on these windows the limiting higher root would have $`a_p'=0`$, an event of zero intensity. Use countably many classes, annuli and compact windows, as in [the single-clock construction](../prior-coordinates/arithmetic.md#2-the-limit). This also gives equality of the coordinates in a common class. Thus the sequence

```math
R(C)=(j_p(C))_p
```

is a feature of the entire mark. We call it the profile.

## 2. Actions on the observations

Use the usual augmentation $`\mathcal G_t`$ of the real-time filtration of the whole tuple. It contains the original clock's augmented natural filtration. Simultaneous translations of time on all clocks preserve the law. So do the following transformations, where $`q>0`$ is rational and $`\xi\in\Gamma`$,

```math
(D_q\omega)_\gamma=D_q X^{\gamma/q},\qquad
(T_\xi\omega)_\gamma=X^{\gamma+\xi}.
```

In the first formula the operation on the right multiplies time and every finite coordinate by $`q`$. These formulas hold at finite $`N`$ by multiplication and translation of the quotient sample, and pass by continuity in the product of vague topologies before grouping. The transformations transport the full filtration with the time parameter changed as displayed. Dilation preserves clock zero and its profiles.

Fix a prime $`p`$, a class $`j\in J_p`$ and $`c\in\mathbb Q`$. Take $`\xi`$ supported only at $`(p,j)`$ with value $`c`$. The effect of $`T_\xi`$ on clock zero restricted to this class and all higher classes is exactly

```math
a_p\longmapsto a_p+c u_p\quad\text{on class }j,
  \qquad\text{identity on higher classes}. \tag{1}
```

The labels, real times and other finite coordinates are unchanged. In fact at finite $`N`$ the added quantity at class $`i`$ is $`c p^{m_{p,i,N}-m_{p,j,N}}u_{v,p}`$. For $`i=j`$ this is the desired shear. For any fixed higher class it tends to zero uniformly on compact tag annuli. Pass first on class cuts and such annuli, where a fixed compact observation has inverse images within another fixed compact window. For the equal-class case use the continuous shear, and for higher classes on any fixed compact open residue test the eventual change is identically invisible. Exhaust the labels, then group times using the common class property. Hence (1) holds as an identity of the jointly coupled observations, almost surely. The effect on lower classes is unrestricted in the proof.

Only rational parameters in (1) are needed on the enlarged space. Invariance statements on the restricted configuration alone extend to all $`c\in\mathbb Q_p`$ by density, using compact tag annuli as above. For operators on $`L^2(\eta)`$ of the restricted process, a rational shear converging to a given $`p`$-adic shear acts by operators converging strongly. Indeed on a dense set of cylinder tests reading roots with bounded tags, the transformations eventually agree exactly since the finite coordinate of the observation is read to fixed precision. Use unitarity for general tests.
