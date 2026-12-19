# A large prime separates unequal valuation levels

[Statement and proof index](README.md)

## 1. The setting

Use the [projected model, covariance and signed measure](covariance.md) for any fixed label subset. In particular $`K`$ is a positive contraction commuting with the shears, $`\Delta(f,g)=\langle Kf,g\rangle`$, and $`\Delta^-\le\eta^2`$. We will show that a nonzero negative part would force the levels $`v_l`$ to concentrate on a positive set of labels. The [next chapter](blocks.md) strengthens the quantitative conclusion.

## 2. Mismatch at one prime

Fix a root window $`V=d^{-1}\widehat{\mathbb Z}\times B`$ with $`\rho(B)<\infty`$, and write $`U`$ for the clusters meeting it. Choose a designated root of each such cluster measurably using just the eligible roots, and write $`b(C)`$ for its label. We claim that on any bounded future interval $`I`$,

```math
|\Delta|\big\{(s,C),(t,C')\in I\times U:
v_l(b(C))\ne v_l(b(C'))\big\}\longrightarrow0
  \qquad (l\to\infty). \tag{1}
```

Here $`|\Delta|`$ is total variation. No rate of convergence in (1) is claimed.

First take a bounded cylinder test $`f`$ supported on $`I\times U`$. It can read labels and fixed finite residues of the roots in $`V`$. For sufficiently large $`l`$ these residues concern primes other than $`l`$ and $`l\nmid d`$. At the chosen prime put

```math
j(C)=\max_{(a,b)\in C\cap V} v_l(b).
```

Call a cluster mixed if more than one of these levels occurs. Its intensity in $`U`$ is $`O_{V}(1/l)`$, since a highest-level root in a mixed cluster has $`a_l\in l\mathbb Z_l`$ by the common coordinate, and the raw first moment suffices. Thus the testing error on replacing $`f`$ by the test $`f^*`$ which reads only eligible roots at the highest level is $`O_{f,V,I}(l^{-1/2})`$ in $`L^2`$. This replacement uses the same bounded cylinder rule on the smaller eligible mark and gives zero if no root is eligible. Set $`f_e^*=f^*\mathbf1_{\{j=e\}}`$.

The test $`f_e^*`$ is invariant under every shear with $`c\in H_e=l^{-e}\mathbb Z_l`$. Such a shear preserves all eligible roots of tag level at least $`e`$ and cannot create any of these from ineligible roots. More precisely it preserves eligibility, and the read residues are unchanged. If a higher level occurs, the test vanishes. The support is contained in $`\lambda_l\in H_e`$ since there is an eligible root of level $`e`$.

For $`h>e`$ average $`f_e^*`$ over shears by $`H_h`$, calling this projection $`P_h f_e^*`$. It is the average of $`l^{h-e}`$ translates with disjoint supports, so

```math
\|P_h f_e^*\|_2=l^{-(h-e)/2}\|f_e^*\|_2.
```

For a second test $`g`$ of the same type, $`g_h^*`$ is fixed by $`P_h`$. Thus by shear commutation,

```math
|\Delta(f_e^*,g_h^*)|
  \le l^{-(h-e)/2}\|f_e^*\|_2\|g_h^*\|_2.
```

The reverse ordering uses the same argument. Summing at each positive gap and using Cauchy–Schwarz bounds the sum of absolute values over all $`e\ne h`$ by $`2\|f^*\|_2\|g^*\|_2/(\sqrt l-1)`$.

Consequently the integral of $`f(s,C)g(t,C')`$ against $`\Delta`$ on the mismatch in (1) tends to zero. Indeed the starred tests and the use of the highest rather than the designated level differ only at mixed clusters. Their total variation cost tends to zero by [the small-set estimate (4)](covariance.md#4-the-representing-measure) on either mixed coordinate. This statement for cylinder products also holds if the cylinder tests read any **larger** fixed root window $`V_0`$ containing $`V`$. To check it use the same proof on $`V_0`$, defining the level there, and include the test of membership in $`U`$ among the cylinder observations. The designated level in $`V`$ still agrees with that on $`V_0`$ outside the enlarged mixed set. Eligibility for $`V`$ is read from the larger window by the label cut and a fixed residue test.

Finite linear combinations of these cylinder products on the two copies of $`I\times U`$ are dense in $`L^1(|\Delta|)`$ there, by exhaustion, generation of the sigma field and finiteness. Approximate the sign of $`\Delta`$ by one such fixed combination before taking $`l\to\infty`$. This gives (1).

## 3. Consequence of a negative part

The negative part $`\Delta^-`$ is at most $`\eta^2`$. If nonzero, restrict to one of the preceding finite windows in both coordinates with positive mass. The image of $`\Delta^-`$ under the two designated-label maps then has a nonnegative density $`h(b,b')`$ against $`\rho|_B\times\rho|_B`$. Indeed each designated-label marginal of $`\eta`$ in the window is dominated by $`|I|d\,\rho|_B`$ by the raw root bound. Thus $`h`$ is integrable and has positive integral. By (1),

```math
\int h(b,b')\mathbf1_{\{v_l(b)\ne v_l(b')\}}
\,d\rho(b)d\rho(b')\longrightarrow0. \tag{2}
```

There is a positive-measure $`W\subseteq B`$ and $`c>0`$ such that for all $`b_1,b_2\in W`$,

```math
\int_B\min(h(b_1,b'),h(b_2,b'))\,d\rho(b')\ge c.
```

For example take rows with $`L^1`$ norm at least $`2c`$ on a positive-measure set, then restrict to a ball of radius $`c/2`$ in the separable space $`L^1(\rho|_B)`$ capturing positive mass. Use measurable versions of the rows after dropping any null sets.

For a pair $`b_1,b_2\in W`$ with different levels, at least one of the two differs in level from every tested $`b'`$. Thus $`c`$ times the measure of unequal pairs in $`W^2`$ is bounded by $`2\rho(W)`$ times the left side of (2). The pair mismatch probability in the normalized measure of $`W`$ tends to zero. As the sum of squared level probabilities is at most their supremum, there is a unique choice $`d_l`$ with more than half of $`W`$ for each sufficiently large $`l`$, and

```math
\rho\{b\in W:v_l(b)\ne d_l\}\longrightarrow0.
```

Use arbitrary integer levels at the finitely many remaining primes.
