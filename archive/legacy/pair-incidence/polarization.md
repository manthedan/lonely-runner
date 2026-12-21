# Removing the mixed coefficients on the plane

[Main results and proof index](README.md)

We identify the [empirical density](plane.md#4-identifying-the-joint-density) for two columns in one primary factor. At this step the two arbitrary horizontal weights must be a product. All limits may be taken along subsequences fixing the finitely or countably many joint laws in use.

## 1. Sampling several independent horizontal indices

In the primary factor the logarithm of the original physical coefficient at a point with horizontal position $`Bj`$ is

```math
\sum_i P_{i,N}(j)Y_i,
```

where the scalar sequences are [independent within each homogeneous degree](../nil-marks/reduction.md#2-independent-scalar-coefficients) with degrees $`b_i\ge1`$. Use the notation $`V_a`$ for the rational span of brackets of total degree $`a`$ in these directions. Let $`U_s`$ be the polynomial coefficient group in $`s`$ real variables $`t=(t_1,\ldots,t_s)`$, with logarithm

```math
\bigoplus_a \mathcal P_a(\mathbb R^s)\otimes V_a.
```

It carries the same period convention $`\Lambda_s(m)`$ using $`mL`$ times integral coordinates in the chosen bases. Put

```math
C_{s,N}(j_1,\ldots,j_s)(t)
  =\exp\left(\sum_i P_{i,N}\left(\sum_{\ell=1}^s t_\ell j_\ell\right)Y_i\right)
\ \in U_s. \tag{9}
```

**Sampling lemma.** For each fixed $`s\ge1`$ take independent horizontal indices $`j_\ell`$, counting on bounded physical windows in units $`1/N`$ per index. In the limit their positions and finite coordinates have product Lebesgue and integral Haar law. Conditional on these, (9) has Haar law modulo $`\Lambda_s(m)`$ for each fixed $`m`$.

Here are details avoiding the need for any separate equidistribution theorem for boxes. Use a single auxiliary presentation with horizontal dimension $`sd`$, horizontal matrix

```math
\widetilde B=\operatorname{diag}(B,\ldots,B),
  \qquad \det\widetilde B=N^{-s},
```

and parameter $`N^s`$. Choose an integral row giving no relation in a physical box of radius tending to infinity. This is possible by using successive powers of an integer larger than twice the maximum absolute index in that finite box plus one. No upper height bound is needed.

Write $`P_{i,\beta,N}`$ for the coefficient of $`t^\beta`$ in the $`i`$th scalar polynomial in (9), for $`|\beta|=b_i`$. These are homogeneous of degree $`b_i`$ in the auxiliary index. They satisfy scalar independence for $`\widetilde B`$. Indeed suppose a nonzero fixed integral combination in a single degree has bounded physical norm along a subsequence after adding a polynomial with integral coefficients. Substitute $`j_\ell=r_\ell j`$ for fixed integers $`r_\ell`$. This preserves integrality of the correction and boundedness of the physical norm, since the same substitution acts on the physical variables. The substituted coefficient of $`P_{i,N}(j)`$ is the corresponding combination of $`\binom{b_i}{\beta}r^\beta`$. At least one such polynomial in $`r`$ is nonzero, so some fixed integral tuple $`r`$ contradicts the original scalar independence.

Use these scalars and directions $`t^\beta Y_i`$ in the auxiliary [coefficient lemma](../nil-marks/coefficients.md#3-the-limiting-measure). Its value group is the rational nilpotent group $`U_s`$. Indeed the directions and their brackets span each of the indicated spaces since products of monomials of prescribed degrees span all monomials of their sum. This application can be made directly with the rational Lie algebra in the coefficient construction. Choose the auxiliary scaling and principal level sufficiently divisible that evaluation of its periods at any integral column belongs to $`\Lambda_s(m)`$, using fixed rational basis changes. Evaluation at any nonzero physical point maps the real auxiliary coefficient group onto $`U_s`$, since in each homogeneous degree a polynomial in the auxiliary point coordinates can be prescribed to have value one there. It is a homomorphism and sends periods into periods at an integral column, so it sends Haar to Haar on the indicated quotient.

Sample a nonzero full integral auxiliary column in a bounded physical horizontal window and a vertical interval of length one. The unmarked incidence passes to the Haar limit by first-moment uniform integrability as in [ordinary incidence](../progressions/incidence.md#1-conditional-counts). The auxiliary coefficient evaluation is precisely (9), independent of the vertical integer and of time before changing frames. For each nonzero horizontal tuple the finite mean count in this vertical window is exactly $`1/N^s`$ by integration in time. The zero tuple is negligible. The finite horizontal residues are read at the appropriate levels, and their empirical position laws follow from the shrinking mesh. This proves the sampling lemma, including joint convergence at all fixed levels by compatibility.

## 2. A four-index calculation

Fix $`m`$. For a continuous test $`F`$ on $`U_2/\Lambda_2(m)`$ subtract its conditional Haar mean given the restrictions to the two coordinate axes, obtaining $`F_0`$. These restrictions take values in $`U_1/\Lambda_1(m)`$. The conditional mean is continuous. Indeed the restriction homomorphism is surjective both on the real groups and on the period lattices, by extending the two pure-axis logarithms. Its kernel acts transitively on each fiber in the quotients. Local sections of the target product and translation of the compact fiber therefore give a continuous choice of invariant fiber probabilities.

Take independently four horizontal indices in bounded boxes of positive volume with uniform counting probability, grouped into two pairs $`j_1,j_2`$ and $`j_3,j_4`$. Use two copies of the first box for the first pair and two of the second for the other pair. For any complex weights of modulus at most one on the two boxes, Cauchy–Schwarz twice gives

```math
\begin{aligned}
  \left|\mathbb E_{j,j'} f_N(j)g_N(j')
    F_0(C_{2,N}(j,j'))\right|^4
    \le \mathbb E\big[F_{13}\overline{F_{14}}\,
    \overline{F_{23}}F_{24}\big],\\
  F_{ij}=F_0(C_{2,N}(j_i,j_j)).
\end{aligned} \tag{10}
```

Equivalently first average in the second variable, remove the first weight by Cauchy and expand the square. The second application removes the two copies of the second weight. The weights can include all separate real and finite horizontal tests.

By the sampling lemma with $`s=4`$, the right side tends to the corresponding Haar integral for the four coordinate planes of a coefficient from $`U_4/\Lambda_4(m)`$. Conditional on the four coordinate-axis restrictions, the four plane restrictions are independent with their usual invariant conditional laws. In fact the kernel of the four-axis restriction maps onto the product of the four separate plane kernels. Given four logarithms vanishing on the axes, insert each mixed monomial on its own two variables and set all other monomials to zero. This proves surjectivity in real logarithmic coordinates, and the maps are homomorphisms by pointwise multiplication. Periods map into the indicated periods. Each separate kernel acts transitively on its plane fiber as above, so the invariant probability on the product of the four fibers is the product probability. The conditional law is invariant under this product by the kernel action. Thus the integral in (10) tends to zero.

We conclude that throughout the two-index empirical average we may replace $`F`$ by its conditional mean given the two axis restrictions, even beside the two arbitrary separate weights. The two axis observations of (9) depend separately on $`j,j'`$ and are exactly $`C_{1,N}(j),C_{1,N}(j')`$. A continuous function of them can be uniformly approximated by finite sums of products of continuous functions. Thus the weighted plane law of (9) relative to the unweighted one has density equal to the product of the two single-index densities given the separate line observations, horizontal positions and horizontal residues. To see this at all levels first do it at fixed levels, including any prescribed finite horizontal residues, and then increase the levels. Equivalently the conditional Haar law of the mixed coefficients remains the same at every stage by (10), and the two weighted axis marginals are independent already in the finite horizontal averages. In particular no uniformity assumption on the weights is needed.

## 3. Conditional independence and one-column laws

By [Plane §4](plane.md#4-identifying-the-joint-density) this empirical density is the entire density when conditioning on the columns and $`Z`$. It factors into two single-axis densities by §2 for the same primary factor and directly by independent sampling for different factors. Taking either weight equal to one identifies the corresponding single conditional density. This proves [conditional independence (1)](README.md#2-conditional-independence) and completes the proof.

The single-column conclusion holds on every layer, including a zero layer with $`d=1`$ and no second factor given. Indeed adjoin one auxiliary factor of horizontal dimension $`d_*`$ larger than every dimension in the system, with matrix $`N^{-1/d_*}I_{d_*}`$ and no offsets. As in §1 choose an integral row avoiding relations in the physical box of radius $`N`$. This factor is noncomparable with all the others by dimension. Take a further joint limit and choose an auxiliary nonzero column measurably in the limiting ordinary observation, for example by taking the first basis vector in each piece of a countable partition by local frame charts. Apply the separate-factor theorem with auxiliary mark one. The single density uses only the original column's horizontal empirical variables, including its line restriction if present. Forgetting the auxiliary observations gives precisely the same density.
