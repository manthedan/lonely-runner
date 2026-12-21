# Shift averaging with arbitrarily deep common divisors

[Main results and proof index](README.md)

Use a sparse list $`W`$ satisfying the pair condition and the sparse hypotheses of [the conditional pair theorem](../level-pairs/README.md). Use the ordinary least-speed election in $`W`$. The following estimates themselves need only $`|W|\le N`$, polynomial labels and $`o(N^2)`$ pairs below height $`N^{1+\delta}`$ for a fixed $`\delta>0`$.

Write $`X_f(t)`$ for the weighted count of winning hits with $`N(vt-n)\in I_v\subset[-K,K]`$ and complex label weights $`f(v)`$. Put $`\|f\|_N^2=N^{-1}\sum_{v\in W}|f(v)|^2`$ and let $`B_f=X_f-\mathbb E X_f`$. All asymptotic assertions concern bounded weights with a fixed bound independent of $`N`$. Constants on norms below depend only on $`K`$. The vanishing errors may depend on the weight bound but are uniform in the integer $`D`$ below. We write $`t`$ uniform modulo one for sparse counts. One may as well use any integral number of periods.

For any integer $`D\ge1`$ let $`M_D`$ average over translations of $`t`$ by $`j/D`$, $`0\le j<D`$.

**Lemma.** Let $`p`$ be prime and $`k=\nu_p(D)>0`$. If $`\nu_p(v)<k`$ on the support of $`f`$, then

```math
\|M_D B_f\|_2^2
  \le \frac{2K}{p}\|f\|_N^2+o(1). \tag{1}
```

For $`D=p^k`$, if $`\nu_p(v)\ge k`$ on the support of $`f`$, then

```math
\sup_j\|B_f(t+j/D)-B_f(t)\|_2^2
  \ll_K p^{-1}\|f\|_N^2+o(1). \tag{2}
```

In particular these estimates allow $`k`$ to depend arbitrarily on $`N`$.

In the proof of (1) we can replace $`1/p`$ by $`p^{-b}`$ if $`\nu_p(v)\le k-b`$ on the support, $`1\le b\le k`$.

## 1. Distinct pulled centers

A hit at $`t+j/D`$ is pulled back to a center $`c=n/v-j/D`$ for time $`t`$. Use centers modulo one with the appropriate local real lifts. We claim that in the product of two shift averages, the terms with distinct pulled centers sum to the product of the means up to $`o(1)`$. This holds also for two different interval families and weights.

For one pair $`v,w`$, independently uniform shifts, and numerator tests $`d\mid n_v`$, $`e\mid n_w`$ with $`d\mid v,e\mid w`$, put $`u=v/d`$, $`u'=w/e`$. The two pulled centers individually range over uniform grids of sizes $`\operatorname{lcm}(u,D),\operatorname{lcm}(u',D)`$, with total masses $`u,u'`$ per unit period. Indeed the unshifted centers are full grids and each shift is independent uniform. Their difference ranges over the uniform grid of size $`A=\operatorname{lcm}(u,u',D)`$ with total mass $`uu'`$.

The overlap length as a periodic function of center difference has supremum and variation $`O_K(1/(N\max(v,w)))`$, since the original time intervals have lengths $`|I_v|/(Nv)`$ and $`|I_w|/(Nw)`$. Summation on this grid omitting difference zero therefore gives the product of the means with error

```math
O_K\left(\frac{uu'}{NA\max(v,w)}\right)
  =O_K\left(\frac{1}{N H(v,w)}\right).
```

Here $`uu'/A\le\gcd(u,u')\le\gcd(v,w)`$. Divisor inversion of the two winner masks loses only a subpower by the polynomial label bound. This proves the claim on pairs of height at least $`N^{1+\delta}`$.

For other pairs drop all numerator tests and take the full centered error intervals of radius $`K`$. A nonzero grid difference producing overlap has circular norm at most $`(K/N)(1/v+1/w)`$. The number of such grid points is at most twice this bound times $`A`$. Thus the total contribution per pair is $`O_K(N^{-2})`$ uniformly, by the overlap supremum and the grid masses $`vw/A`$. These pairs cost $`o(1)`$ including their nominal means. This finishes the distinct-center assertion. Taking $`D=1`$ and retaining the single common-center diagonal also gives

```math
\|B_f\|_2^2\le 2K\|f\|_N^2+o(1). \tag{3}
```

## 2. Same pulled center

At a fixed $`c`$ a label contributing to (1) and shift $`j`$ must satisfy $`v(c+j/D)\in\mathbb Z`$. Thus $`Dc+j`$ lies in $`p^b\mathbb Z_p`$. All contributing shifts for this center lie in a *single* residue class modulo $`p^b`$, independent of the label. At each shift and center there is at most one winner. By Cauchy–Schwarz the squared modulus of the shift-averaged contribution at that center is bounded by $`p^{-b}`$ times the shift average with weights $`|f|^2`$. Sum and integrate, using the raw single means on the right. This gives $`2K p^{-b}\|f\|_N^2`$. Together with §1 and subtraction of the mean it proves (1).

## 3. The higher part

For (2) a shift matches all potential hits, without moving their errors, by $`n_v\mapsto n_v+jv/D`$. This preserves all parts of $`\gcd(v,n_v)`$ away from $`p`$. A change in winner status therefore requires $`p`$ to divide the old or new numerator. Count losses using the old winners and gains using the new winners. In each list the numerator is restricted to at most two residues modulo $`p`$ depending on the label and shift.

The diagonal in the second moment of either positive upper count using weights $`|f|`$ costs $`O_K(p^{-1}\|f\|_N^2)`$ by single means. All nondiagonal terms are at distinct centers. On the large-height pairs the two residue restrictions cost at most $`4/p^2`$ times the product of raw interval lengths in units $`N^{-2}`$, with total error $`o(1)`$. Indeed the residue at a label fixes a translate of a grid of size $`v/p`$ in the original center, and the variation estimate of §1 is unchanged by translation. We may omit the election here since the centers are required distinct. The pairs of small height cost $`o(1)`$ by the old distinct-center upper bound, with tests dropped. Thus Cauchy–Schwarz on the label sum proves (2).

## 4. A common-coefficient consequence

Let $`G_N(t)`$ be uniformly bounded, $`M`$-periodic for fixed positive integer $`M`$, and unchanged under $`t\mapsto t+M/p^k`$, $`p\nmid M`$. Then with $`f`$ on the lower part and $`g`$ on the higher part,

```math
|\mathbb E[G_N B_f \overline{B_g}]|
  \ll_{K,\|G\|_\infty}p^{-1/2}\|f\|_N\|g\|_N+o(1).
\tag{4}
```

Take time modulo $`M`$, insert the average of these shifts and replace $`B_g`$ by its original value using (2)–(3) and Cauchy–Schwarz. For the remaining average of $`B_f`$ use (1), since multiplication by $`M`$ permutes the shift set modulo one. In particular (4) holds for any bounded test on the ordinary lattices, finite-level polynomial observations and arbitrarily marked columns, all of whose observed speed rows and offsets are divisible by $`p^k`$, taking $`M`$ a common level. Indeed the numerator change is an integral vertical shear vanishing modulo $`M`$, the physical column and all original horizontal variables being unchanged.
