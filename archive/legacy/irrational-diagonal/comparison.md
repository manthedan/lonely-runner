# Comparison and passage to the sampled times

[Main results and proof index](README.md)

[Sampling statement](README.md#2-local-sampling)

## 1. Approximating the transported law

Take the limiting variables of [transport §3](transport.md#3-transport-along-a-column) with the independent $`t`$ uniform in $`B`$. For the comparison keep $`s,t`$, the profinite matrix and the transported coefficient $`z`$. Independently choose $`\xi`$ uniform on $`[\lambda-\eta,\lambda+\eta]`$, $`0<\eta<1`$. Use the ordinary real frame

```math
(m,n)\longmapsto (ls,(lt+n)/s),
  \qquad l=m+\xi n. \tag{1}
```

These are smooth coordinates for a determinant-one frame with positive upper left entry. The latter is $`s`$ and the upper right and lower left entries are $`\xi s,t/s`$. Thus the choice is absolutely continuous relative to ordinary Haar measure, including the independent profinite levels. Use the indicated basis, splitting into ordinary charts as needed.

Smooth $`z`$ at a finite stage by an independent small left translation with probability density, lifting higher stages by Haar conditionally on the chosen point. As in [the shifted comparison](../shifted-diagonal/comparison.md#1-absolutely-continuous-approximations), increase the stage and decrease the size of the translation so that the coefficient converges weakly along with all the other variables as $`\eta\downarrow0`$. The resulting laws are absolutely continuous relative to the original joint frame and coefficient law. Conditional on the ordinary data, **all** nonzero single-column restrictions still have Haar law $`\nu`$. Indeed [transport (4)](transport.md#3-transport-along-a-column) supplies this law at columns with $`m+\lambda n>0`$. Irrationality excludes equality for every nonzero column. Restriction at the opposite column is obtained by the measure-preserving substitution of the negative formal variable. The preservation argument of the shifted comparison now applies, using the integral restriction sections at primitive columns and polynomial substitution at multiples.

For these changed laws take bits by the original conditional distribution in [transport (2)](transport.md#1-one-line-information). In the original ordinary marked limit there is almost surely a successful column. Here success means the bit at numerator column $`c=(m,n)`$ and denominator $`d`$ equals one, with $`ls>0`$, and

```math
d\mid K_c,\qquad |lt+n|\le sd,\quad
K_c=m\gamma+n\delta.
```

Indeed a fixed cutoff from (1) of the statement confines the corresponding positions to a compact rectangle away from the horizontal origin, at finitely many residue levels. Its event passes to the limit by the Haar boundary condition. All omitted labels in the prelimit cost at most twice their number divided by $`N`$ by the union bound over their full periods. Now let the cutoff grow. By absolute continuity the almost-sure assertion holds for every changed law.

## 2. The product of miss probabilities

At each primitive column $`c=(m,n)`$ with $`l=m+\xi n>0`$, put

```math
D_c(C)=\{(r,d)\in\mathbb N^2:
d\le C,\ C^{-1}\le rls/d\le C,\
d\mid r K_c,\quad |r(lt+n)|\le sd\}.
```

Only boundedly many pairs and columns can enter, for fixed $`C`$. Write $`J_c=m\alpha+n\beta`$. The conditional probability of missing all the cutoff candidates is

```math
\prod_c H_{D_c(C)}(ls,J_c,R_c z), \tag{2}
```

using the line independence of the original conditional distribution. Empty factors are one. The expected product is at most

```math
\tau_C=C_0\sum_{d\ge1} d\int
1_{\{d>C\ \text{or}\ x\notin[C^{-1},C]\}} f_d(x,J)\,dx\,dJ
\ \longrightarrow\ 0. \tag{3}
```

In fact a miss requires a hit outside the cutoff. Each bit at a column $`c`$ of positive horizontal position has mean $`f_d(ls/d,J_c)`$ given the ordinary data, by preservation of the restrictions and [transport (3)](transport.md#1-one-line-information). Hence [tail (4)](tail.md#3-integrating-the-profile) gives (3), including all nonprimitive positions. The constant $`C_0`$ is independent of $`\eta`$ and the smoothing stage.

The same bound on the expected product holds with $`\xi=\lambda`$ under the transported law. For the finite list at fixed $`C`$ each column has fixed nonzero $`m+\lambda n`$, so stays bounded away from horizontal slope zero as $`\eta\to0`$. For each positive one the arguments in (2) have uniformly bounded density relative to $`dy\,dJ\,d\nu`$ on compact horizontal boxes. Indeed $`s`$ is uniform, the first profinite entry of the primitive column has bounded density and the coefficient restriction keeps its exact conditional marginal. This also holds in the transported law. Replace each measurable factor for each possible list by a continuous approximant in $`[0,1]`$, with uniformly small $`L^1`$ error. The choices of lists have null boundary by continuity of the $`s,t`$ distribution and the finite residue tests. Weak convergence proves the bound.

## 3. Actual bits

Now use $`\xi=\lambda`$ throughout. Take $`D_c(\infty)=\bigcup_C D_c(C)`$ and define the corresponding void probabilities by decreasing limits. The infinite product in (2) is zero almost surely by (3). But the sum of deficits from one is finite almost surely. In fact by [transport (4)](transport.md#3-transport-along-a-column) the expected deficit on each line is at most the expected number of candidate bits equal to one there, adjoining independent $`t`$ and the conditional completion. The candidate count in the transported law has finite expectation by [tail (4)](tail.md#3-integrating-the-profile) applied with $`\xi=\lambda`$. To see the mean of an individual bit, at a primitive $`c`$ and positive multiple $`rc`$ use (4) of transport with $`D=\{(r,d)\}`$ and integrate the restriction. Its mean given the ordinary inputs is $`f_d(rls/d,rJ_c)`$, by the identical reading at that multiple in the original law and (3) of transport.

A product of positive probabilities with summable deficits is positive. Thus some line has limiting miss probability zero. On each fixed line this zero event uses only the ordinary inputs and that line's restriction. Conditional on these data the limiting void probability equals the actual conditional probability of missing along the line, by the finite lists in (4) of transport and monotone convergence. The union over possible lines is countable. Hence the actual transported bits give a successful candidate almost surely.

For a fixed cutoff $`C`$, success as in (6) of [the statement](README.md#3-the-geometric-test) is a continuity event for the transported variables, since $`\lambda_N\to\lambda`$ uniformly and again the boundaries are null. This proves (4) of the statement. More explicitly, a violating sequence of cutoffs tending to infinity could be bounded from above in miss probability by every fixed-cutoff test on an extracted sequence. The latter probabilities in the limit tend to zero.

With the first moment hypothesis (5) of the statement, the final assertion of [tail §3](tail.md#3-integrating-the-profile) gives finite expectation even for the number of selected candidates that can work anywhere in $`B`$. Hence there are almost surely only finitely many of these. Conditional on the data other than $`t`$, their closed intervals cover almost every $`t`$ by the result just proved and Fubini. Consequently the intervals cover all of $`B`$. For fixed $`C`$ the full-coverage event still has null boundary. In addition to the cutoff boundaries, for each choice of a nonempty finite pattern of retained positions $`(m,n,d)`$ only the threshold

```math
s=\max_{t\in B}\min_{(m,n,d)}
  \frac{|(m+\lambda n)t+n|}d
```

is relevant. This quantity varies continuously with the slope and the marginal of $`s`$ has no atoms. An empty pattern fails identically. Thus the same limiting argument proves the stronger conclusion.
