# A dual relation law on a prescribed phase

[THM_ESCAPE_PSD](../claims.jsonl) · AI-assisted proof for independent review.

**Existing theorem.** This is the circle specialization of [Yi–Gill–Kim–Bu, Theorem 19.1](https://arxiv.org/pdf/2610.40694v3#page=93). Their result covers arbitrary closed subgroups. The derivation here records the normalization for [the height iteration](THM_ESCAPE_HEIGHT.md).

**Step 1 [OBJ_DUAL_LATTICE_ZONOTOPE].** Suppose $`v\in\mathbb Z_{>0}^n`$, $`L(v)\le\delta<1/2`$. Prescribe $`\tau\in\mathbb T^n`$ with $`0<h_i\le\|\tau_i\|-\delta`$, and set $`D=\operatorname{diag}(1/(4h_i^2))`$. There is one probability on relations $`m\in\mathbb Z^n`$, supported on

```math
m\cdot v=0,\qquad m\cdot\tau\ne0\bmod1,
```

with

```math
\mathbb E mm^\top\preceq 2\left(D-\frac{Dvv^\top D}{v^\top Dv}\right).
\tag{1}
```

In particular $`\tau=(1/2,\ldots,1/2)`$ requires odd sum. More generally every relation in a prescribed span annihilating $`\tau`$ is excluded.

**Step 2 [cosine windows].** Use the windows of [Beck and Everett, §2](https://arxiv.org/pdf/2609.06259#page=4), here with individual widths. On $`\mathbb T`$ set

```math
\psi_i(x)=(2/h_i)^{1/2}\cos(\pi x/h_i)\mathbf 1_{|x|\le h_i/2}.
```

Take independent integer $`X_i`$ with probabilities $`|\widehat\psi_i(k)|^2`$. Parseval gives total mass one, mean zero by symmetry, and covariance $`D`$ by the squared derivative formula. Thus $`F_i(x)=\mathbb E e^{2\pi i x X_i}`$ is $`C^2`$, and by autocorrelation vanishes when $`\|x\|\ge h_i`$. Its first derivative vanishes there too.

**Step 3 [1,2].** For every real $`t`$ some $`\|v_i t\|\le\delta`$. Hence $`\prod_i F_i(\tau_i-v_i t)`$ and all first partials in $`\tau`$ vanish. Extract each Fourier coefficient in $`t`$ using finite first moments. For $`Q=v\cdot X`$, $`Z=e^{2\pi i\tau\cdot X}`$,

```math
\mathbb E[Z\mid Q]=0,\qquad\mathbb E[XZ\mid Q]=0.
```


**Step 4 [3, OBJ_ESCAPE_COUPLING].** Draw $`X,Y`$ independently given the same $`Q`$, both from that conditional law. Put $`m=X-Y`$, weighting the joint law by $`1-\cos(2\pi\tau\cdot m)`$. The weight is nonnegative, has conditional mean one and imposes the stated support. It preserves the conditional second moment of $`m`$. Indeed when expanding $`mm^\top e^{2\pi i\tau\cdot m}`$ each term pairs a vanishing zeroth or first moment in Step 3 with another finite moment. Thus

```math
\mathbb E_{\mathrm{weighted}} mm^\top=2\mathbb E\operatorname{Cov}(X\mid Q).
```

Conditional expectation has no greater squared error in any direction than the linear predictor $`Dv Q/(v^\top Dv)`$. This proves (1) simultaneously for every positive semidefinite quadratic test.

**Step 5 [1–4].** For common $`h_i=h=1/2-1/(n+1)`$ and $`\tau_i=1/2`$, any $`L(v)\le1/(n+1)`$ therefore has an odd relation with squared Euclidean length at most $`(n-1)/(2h^2)`$. For general $`\tau`$ the trace can instead be taken after projecting off all previously supplied relations provided they annihilate $`\tau`$. The [rank iteration](THM_ESCAPE_HEIGHT.md) uses this freedom.
