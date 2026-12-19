# The conditional law

[Results and proof index](README.md) · [White covariance](white.md)

Use the maximal selection $`C`$ of [Selections](selections.md) and write $`R=X-C`$. Set

```math
\Theta=\mathbb E[X\mid\mathcal P],\qquad
\Gamma=\mathbb E[C\mid\mathcal P].
```

All these measures include the marks. Fix once and for all a prime $`p\in T`$.

## 1. The law of the maximal selection

The conditional process $`C`$ has independent restrictions to disjoint residues of $`\lambda\bmod p^k`$ by [Selections §3](selections.md#3-information-between-lanes). Thus its conditional ordered factorial measures of every order $`r`$ agree with $`\Gamma^{\otimes r}`$ on tuples with pairwise distinct $`p`$-adic coordinates $`\lambda_p`$. Use independence on distinct cells first, then increase $`k`$. Countable determining families suffice for all these identities.

Almost surely every actual pair has distinct $`\lambda_p`$ by the pair law. Also, at different $`G`$ positions $`\Theta^{\otimes2}`$ gives zero mass to equal $`\lambda_p`$. To see this, use [the proof of (10)](white.md#2-a-conditional-mean) separately on each lane $`i\bmod p^k`$, restricting to the group $`U_{p^k}`$. The lane has intensity $`c/p^k`$ on $`G`$ and product pairs. Thus off the $`G`$ diagonal the expected product of its conditional intensity with itself has density $`c^2/p^{2k}`$ on $`G^2`$. Sum over the $`p^k`$ lanes and let $`k`$ increase.

In addition every time atom of $`\Gamma`$ is concentrated at a single $`(g,\lambda)`$. Uniqueness of $`g`$ follows from (10) for $`\Theta`$. Uniqueness of $`\lambda`$ holds since all distinct residues, for every modulus supported on $`T`$, give conditionally independent restrictions of $`C`$, and simplicity rules out simultaneous points from two residues at one time. The total mass at such a time is at most one, again by simplicity under the fixed conditional law.

It follows that the conditional factorial measures of $`C`$ are exactly

```math
\Gamma^{\otimes r}1_{\{\text{distinct real times}\}}.
```

Indeed the agreement on distinct $`\lambda_p`$ gives the identity on distinct times by the preceding pair assertion and $`\Gamma\le\Theta`$, and simplicity handles the rest. These measures are realized by independent marked Bernoulli choices at the time atoms of $`\Gamma`$ and an independent Poisson process of the remaining intensity. They determine the conditional law, since on every bounded window the factorial moments are bounded by the powers of its conditional first moment, giving absolutely convergent generating functions on all finite subdivisions.

The Poisson part here has zero intensity. Its directing measure off the time atoms has the form (11) by [White covariance §3](white.md#3-diffuse-submeasures), since it is a stationary equivariant submeasure of $`\Theta`$ without $`G`$ atoms. Write $`a`$ for its random point rate. For every $`m`$ the counts of $`C`$ in the $`m`$ real bins of the tile $`D`$ and their translates by $`L`$ contain independent Poisson increments of mean $`a/m`$ after conditioning on $`\mathcal P`$ and the Bernoulli outcomes.

Consequently

```math
h_C(m)\ge \mathbb E\,m H(\mathrm{Poisson}(a/m)).
```

This holds on each finite word by conditioning. Since $`H(\mathrm{Poisson}(v))\ge -v\log v`$, division by $`\log m`$ and Fatou give $`\mathbb E a=0`$ by [the sublinear bound (5)](selections.md#2-observation-rates).

Every point of $`C`$ therefore lies at a $`G`$ atom of $`\Theta`$. Conversely, [the prediction bound (8)](prediction.md) with $`n=1`$ includes all actual points at these atoms in $`C`$. Taking conditional expectations gives

```math
\Gamma=\Theta\big|_{\{\text{time atoms of }\Theta\}},\qquad
\mathbb E[R\mid\mathcal P]=\Theta-\Gamma
  =dg\,\beta(d\lambda,dx), \tag{12}
```

where the last equality is (11). In particular $`\Theta`$ and $`\Gamma`$ have the same time atoms.

## 2. The intensity left over

The measure $`\beta`$ is dominated by $`d\lambda\,\nu(dx)`$. In fact $`R\le X`$ and the average count of $`X`$ with marks in a given measurable set per lattice tile converges in $`L^2`$ to its intensity on growing collections of tiles. Its variance is bounded by $`c`$ divided by the number of tiles, using product pairs. Condition on $`\mathcal P`$ and use the bound for the corresponding average of $`R`$, whose conditional value is $`\beta`$ on that set. A generating algebra gives measure domination.

The joint law of $`X,R`$ is preserved by (1) by [the selection property (4)](selections.md#1-a-maximal-selection). The conditional mean of the retained $`R`$ transforms accordingly. Indeed the retained residual in the image is a factor of the retained process alone. One may use the Pinsker field of that process when conditioning, by [Entropy §4](entropy.md#4-projection-of-the-pinsker-field), since (1) intertwines the $`nL`$ action with the lattice. The scaling $`g\mapsto g/n`$ multiplies the intensity density on $`G`$ by $`n`$. Thus for fixed $`E_0\subseteq E`$ each variable

```math
n\,\beta(\{\lambda\equiv j\bmod n\}\times E_0)
```

has the same law as their average $`\beta(K_T\times E_0)`$. Equality in Jensen for squares makes all these bounded variables equal. Use a countable determining family to conclude

```math
\beta=d\lambda\,\nu_0(dx)
  \quad\text{with}\quad 0\le\nu_0\le\nu.
```

There is a conditional first moment identity even after revealing all other residues. Use any $`n=p^k`$ and write $`R_j`$ for the residual in lane $`j`$. For the field $`\mathcal B_j`$ of [Prediction](prediction.md),

```math
\mathbb E[R_j\mid\mathcal B_j]
  =\mathbb E[R_j\mid\mathcal P]. \tag{13}
```

Indeed all actual points of $`X_j`$ at $`G`$ atoms of its conditional mean given $`\mathcal B_j`$ belong to $`C`$ by (8). Hence the conditional mean of $`R_j`$ has no such atoms and is diffuse in $`G`$. It is a submeasure of $`\mathbb E[X\mid\mathcal B_j]`$ with precisely the symmetries required in [White covariance §3](white.md#3-diffuse-submeasures).

By (11) its density in $`G`$, as a measure on the marks, belongs to $`\mathcal P`$. This proves (13).

## 3. The Poisson process

Fix bounded nonnegative measurable tests $`f,h`$ supported over a bounded window $`W\subset G`$, and set

```math
U_j=\exp(-R_j(f)-C_j(h)),\qquad
a_j=\mathbb E[R_j(1-e^{-f})\mid\mathcal P].
```

Here $`C_j`$ is the part of $`C`$ in lane $`j\bmod n`$. We have $`0\le a_j\le c|W|/n`$. In conditional expectation given $`\mathcal B_j`$ the factor $`U_j`$ can be replaced by

```math
(1-a_j)e^{-C_j(h)}
```

with $`L^1`$ error $`O_{c,W}(n^{-2})`$. Indeed, writing $`N_j=X_j(W)`$,

```math
U_j=e^{-C_j(h)}-R_j(1-e^{-f})+O(N_j(N_j-1)).
```

This is exact for $`N_j\le1`$ and the bound for larger counts follows by the triangle inequality. The error has expectation $`O(n^{-2})`$ by product pairs. The middle term is replaced by $`-a_j`$ by (13). Multiplying this replacement by $`e^{-C_j(h)}`$ costs at most $`(c|W|/n)\,\mathbb E N_j=O(n^{-2})`$ in expectation.

All factors for the other lanes, before or after replacement, are $`\mathcal B_j`$-measurable by (4), and bounded by one for $`n`$ large. Apply the replacements one at a time, then condition on $`\mathcal P`$, at total $`L^1`$ cost $`O(n^{-1})`$. As $`k\to\infty`$ this gives

```math
\mathbb E[e^{-R(f)-C(h)}\mid\mathcal P]
  =\exp\left(-\int(1-e^{-f})\,dg\,d\lambda\,\nu_0(dx)\right)
\mathbb E[e^{-C(h)}\mid\mathcal P].
```

Thus the asserted independent Poisson law holds. The entire conditional law is determined by $`\Theta`$. In particular $`\mathcal P=\sigma(\Theta)`$ up to completion, by applying the conditional law to events in $`\mathcal P`$.

Finally every spatial-tail event has probability zero or one under almost every such conditional law. Use independent variables for the Bernoulli choices and for the Poisson process on successive bounded shells. Changing finitely many variables by independent resampling changes only finitely many points almost surely. A spatial-tail event is unchanged almost surely, by taking its countably many exterior versions and using a window containing all the changes. Thus it is independent of each finite family of the generating variables. This gives $`\mathcal T\subseteq\mathcal P`$, completing [the opposite inclusion](entropy.md#3-inclusion-in-the-tail).

A window of finite intensity has finite conditional intensity almost surely. The Poisson void probability is positive there. For the Bernoulli choices the probabilities of contributing to the window are summable, so the infinite product of miss probabilities can vanish only at a term of zero. This proves the last covering assertion of [Theorem 1](README.md#2-the-theorem).
