# Testing a second mark from a carrier root

[Results](README.md) · [The displacement theorem](coordinate.md)

## 1. Rooted counts

Use the [carrier setting](../prime-pairwise/marks.md#1-carrier-hypothesis). Thus with the affine symmetries of $`G`$, the background factor $`\mathcal B`$ specifies a simple carrier $`C`$ of finite positive intensity and second factorial measure bounded by a constant times product Haar. Its marks are pairwise independent given $`\mathcal B`$, and the residual measure $`Z`$ has constant conditional intensity unchanged when one mark is queried. This includes [recurring candidates at any fixed positive atom threshold](../prime-pairwise/recurrent.md#2-the-extended-setting) on the full extension, when that threshold gives a nonempty carrier with positive probability. Fix one determining test of the extra marks of $`Z`$ and write $`Z`$ for the restricted position measure. Its conditional intensity given $`\mathcal B`$ is $`c_B dg`$ for a bounded invariant $`c_B`$.

Use the finite measure $`\Pi`$ on samples with a distinguished point of $`C`$ at zero. It is the carrier Palm law multiplied by the intensity, so for measurable nonnegative tests

```math
\mathbb E\sum_{x\in C}\psi(x,\theta_x\omega)
  =\int_G\int \psi(x,w)\,d\Pi(w)\,dx,
```

where $`\theta_x`$ translates by $`-x`$. This product form is Haar uniqueness in $`x`$. The measure $`\Pi`$ is preserved by the dilations $`w\mapsto q w`$ since $`dg`$ is. Write $`\Pi_B`$ for its image in the rooted background. The previous conditional laws of the marks and of $`Z`$ hold also here given the rooted background. Indeed distinguishing and translating by a site of the known carrier gives exactly these conditional kernels by the displayed identity, using the background conditional law representation in [the factor construction](../prime-pairwise/factor.md#1-hypotheses). The root has mark $`m_0`$.

Consider the map on bounded compactly supported functions

```math
\mathcal L f= Z(f)-c_B\int f
  \quad\text{with values in }L^2(\Pi). \tag{7}
```

The following is a sufficient condition to allow a second query.

* Counts of $`Z`$ on compact sets have finite second moments under $`\Pi`$.
* The map (7) from its given dense domain in $`L^2(G)`$ is closable. Equivalently, whenever $`\|f_j\|_2\to0`$ and $`\mathcal L f_j`$ converges in $`L^2(\Pi)`$, the limit is zero.

**Theorem.** Under these two conditions we still have conditional intensity $`c_B dg`$ after observing any **two** distinct marks of $`C`$ in addition to $`\mathcal B`$ in the original stationary space.

The condition concerns the law seen **from a carrier point**. On the original space the residual count map in the recurring application is already bounded as in [the variance identity](../prime-pairwise/queries.md#4-two-queries-and-fourth-moments). The rooted map need not have an assumed norm bound.

For the Palm interpretation one may include the carrier explicitly in $`B`$ along with the conditional law. Under rooting, transport that probability by the same translation as the sample. Conditional on the rooted background, this transported law is exactly the rooted sample kernel. To see this, integrate first in the original conditional law, with the root sum taken on the known carrier. This argument avoids evaluating versions of conditional expectations on exceptional configurations having a point exactly at the origin.


## 2. Analysis using the other marks

Fix two Borel mark sets. Given the rooted background, write $`h_1(0)`$ for the centered indicator of the first test at the root, and $`h_2(y)`$ for the centered indicator of the second at another carrier site. Use

```math
dW(b,y)=d\Pi_B(b)\sum_{y'\in C(b)\setminus\{0\}}
\delta_{y'}(dy).
```

This measure is sigma finite. Its map $`d(b,y)=y`$ has image measure bounded by a constant times Haar by the factorial pair assumption and the rooting identity. It satisfies (3).

There is a contraction $`J:L^2(\Pi)\to L^2(W)`$ given by

```math
(JH)(b,y)=\mathbb E_\Pi[h_1(0)h_2(y)H\mid B=b].
```

Indeed $`h_2(y)`$ form an orthogonal family with norms at most one on each conditional space. Apply Bessel to $`h_1(0)H`$. This contraction commutes with dilation, with both the background and $`y`$ changing on the output.

By hypothesis $`\mathcal L`$ has a closed graph after taking its closure. The closure intertwines $`U_q`$ with the dilation representation on $`L^2(\Pi)`$. Thus (6) of [the displacement argument](coordinate.md#2-the-spectral-operator-on-the-output) holds for $`\mathcal L`$, including that its image lies in the range of $`P`$ there. This part of that argument requires no displacement map. Since $`J`$ also intertwines, it carries every bounded spectral function on the intermediate space through to the corresponding one on the output. It follows that

```math
T=J\mathcal L
```

satisfies (4) on the original domain. The reasoning through the intermediate space avoids needing the composition itself to be closed.

For each bounded compactly supported $`f`$ we have

```math
|(Tf)(b,y)|=
  \left|\mathbb E_\Pi[h_1(0)h_2(y) Z(f)\mid B=b]\right|
  \le \|c_B\|_\infty\|f\|_1.
```

Here the centering term vanishes by conditional pairwise independence. The shrinking argument using (5) therefore gives $`T=0`$ on the domain.

Using a countable algebra in each mark, this and the single mark identities prove the two-mark identity at the root and any other site. Use a countable family of boxes for the measures, so the conclusion holds simultaneously as an identity of measures. The rooting formula now gives the original assertion, exhausting the possible root positions. This proves the theorem.
