# Arithmetic progressions and a low-energy remainder in Lonely Runner

**AI-assisted preprint for independent review, 17 December 2026.** Suppose the bad intervals at the conjectured radius almost cover the circle. We prove that if almost all the speeds can be organized into a few generalized arithmetic progressions, a positive fraction of the speeds must already lie among the first $`CN`$ multiples of one integer. The steps and translates can be arbitrarily large. The proof also locates a necessary contribution from speeds outside all such progressions when there is no short grid.

## Results

Let $`N\to\infty`$. For sets $`V=V_N`$ of at most $`N`$ distinct positive integers write

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}(\|vt\|>1/N\text{ for every }v\in V).
```

Here time is uniform and $`\|s\|`$ denotes distance to an integer. An almost cover means $`p_N(V)\to0`$. The bad intervals have centers $`j/v`$ and radii $`1/(Nv)`$. Let $`\omega_v`$ be the fraction of its $`v`$ centers modulo one where $`v`$ is the **least** label in the full list having that center. These are the centers won by $`v`$. At a shared center the winning interval contains every other interval there. Define

```math
M_V(W)=\frac2N\sum_{v\in W}\omega_v,\qquad
E_+(W)=\#\{(a,b,c,d)\in W^4:a+b=c+d\}.
```

The first quantity is the sum of the winning lengths assigned to $`W\subseteq V`$. The second is the additive energy. A generalized arithmetic progression of rank $`j`$ and volume $`\prod_i L_i`$ has the form

```math
\left\{h+\sum_{i=1}^j a_i u_i:0\le u_i<L_i,\ u_i\in\mathbb Z\right\}
```

with integral data, $`L_i\ge1`$. Repeated representations are allowed. An ordinary grid $`g[L]`$ consists of the positive multiples $`gi`$ with $`1\le i\le L`$ and $`g`$ a positive integer.

**Theorem 1.** Suppose $`V`$ almost covers and for each $`\eta>0`$ all but at most $`\eta N`$ terms lie in a union of at most $`K_\eta`$ generalized progressions of rank at most $`K_\eta`$ and volume at most $`K_\eta N`$ each, for all sufficiently large $`N`$. Then some $`c>0`$ and $`C<\infty`$ satisfy

```math
\max_{g\ge1}|V_N\cap g[CN]|\ge cN
```

for all sufficiently large $`N`$. There is no restriction on the growth of $`K_\eta`$ as $`\eta\downarrow0`$.

In particular, for each fixed $`K`$ there exist $`\epsilon>0`$ and $`C`$ such that, for large $`N`$, if $`p_N(V)<\epsilon`$ and at most $`\epsilon N`$ terms are outside the union of $`K`$ progressions of rank at most $`K`$ and volume at most $`KN`$, then $`\epsilon N`$ terms lie in one $`g[CN]`$. Indeed failure would give a sequence with $`\epsilon\downarrow0`$ and $`C\to\infty`$ contradicting the theorem. The same implication holds for boundedly many subsets of $`V`$ of bounded additive doubling by Freiman's theorem.

**Theorem 2.** Suppose $`V`$ almost covers and satisfies the opposite hypothesis on grids,

```math
\sup_{g\ge1}|V_N\cap g[CN]|=o_C(N)
  \quad\text{for every fixed }C. \tag{G}
```

Then there are sublists $`W_N\subseteq V_N`$ such that

```math
E_+(W_N)=o(N^3),\qquad
\omega_v>1/2\quad(v\in W_N),\qquad
\sum_{v\in W_N}(2\omega_v-1)\ge N-|V_N|-o(N). \tag{A}
```

In particular $`|W_N|\ge N-|V_N|-o(N)`$. Moreover **every subsequence** admits a further subsequence and a constant $`\alpha>0`$ on which one can choose $`W_N`$ with

```math
E_+(W_N)=o(N^3),\qquad
\omega_v>1/2+\alpha\quad(v\in W_N),\qquad
\sum_{v\in W_N}(2\omega_v-1)\ge N-|V_N|+\alpha N. \tag{B}
```

Thus even at $`|V_N|=N-1`$ there must be a positive-density remainder on that extraction. The constant in (B) can depend on the extraction. These results do not prove that $`W_N`$ itself almost covers, or that (G) is impossible. The Lonely Runner Conjecture remains open in this work.

### How the proof works

A speed part in a generalized progression can be represented by the horizontal coordinates of a lattice. The additional vertical coordinate records the error at a return, multiplied by $`N`$. Moving from $`t`$ to $`pt`$ for a prime $`p`$ changes the lattice by a finite-index operation. Averaging these operations identifies conditional **first moments**, even for arbitrary choices of occupied sites in the progression. It also controls a separate list whose intersections with all bounded-complexity progressions are small.

We test those moments on lattices nearly aligned with the horizontal hyperplane. This brings the mean contribution of a structured family down to at most half its usual value, apart from a tail of arbitrarily small mass. Equality would impose a constant horizontal sum. The last case is a two-dimensional lattice with no offsets. Choosing a singular horizontal block at one finite prime removes the contribution of a line, breaking that equality.

1. [From progressions to lattice observations](bases.md). Reduction, independence and qualitative mixing.
2. [The conditional count inside a progression](incidence.md). Prime averaging on the stabilizer of a primitive point, with all congruences retained.
3. [Shared rational centers](coincidence.md). The low-energy remainder rarely shares centers with a whole progression window.
4. [The conditional count outside the progressions](external.md). A dual calculation and Poisson summation show that the first moment of the remainder is constant.
5. [A horizontal test for countably many parts](horizontal.md). A finite-prime density computation bounds the tails without any rate of approximation.
6. [Equality and enlargement](rigidity.md). Changing an integral presentation preserves the horizontal law on each fixed subfamily. Only the centered plane can survive.
7. [Removing a line in the plane](plane.md). One exceptional prime rules out that last case.

The proof uses [Mozes and Shah's theorem on unipotent flows](https://people.math.osu.edu/shah.595/limitmeasures.pdf#page=2), Siegel's mean value formula, Mahler compactness, Dirichlet's theorem on primes in arithmetic progressions and standard facts about Haar probability and Lie algebras. The [finite checks](check.py) test specific algebraic calculations. No computer search is needed for the proof. The results are qualitative and have no claimed effective constants.

## Proof of the results

### 1. Separating the speeds

Call $`W`$ sparse here if for each fixed rank and volume bound $`CN`$ its intersection with every such progression is $`o(N)`$ uniformly. This is equivalent to $`E_+(W)=o(N^3)`$. For the forward implication, energy at least $`cN^3`$ gives $`|W|\ge c^{1/3}N`$ and $`E_+(W)\ge c|W|^3`$, hence a positive fraction in a bounded-rank progression of volume $`O_c(N)`$ by [Balog–Szemerédi–Gowers](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf#page=282) and [Freiman](https://ocw.mit.edu/courses/18-225-graph-theory-and-additive-combinatorics-fall-2023/mit18_225_f23_lec_full.pdf#page=256). For the converse, a subset of size $`\gg N`$ in such a progression has a sumset of size $`O(N)`$, so Cauchy–Schwarz gives energy $`\gg N^3`$.

Assume (G). On any subsequence extract limits of $`|V|/N`$ and of the maximal fractions of $`N`$ captured by unions of at most $`j`$ progressions of rank at most $`j`$ and volume at most $`jN`$ each, for every fixed $`j`$. Write $`\rho`$ for the speed density and $`\sigma`$ for the increasing limit of the captured densities. Take maximizing families for all $`j`$ in order. Partition their union by assigning a speed to the first progression containing it. On further extraction all the individual part densities exist and sum to $`\sigma`$. Indeed each fixed prefix has fixed complexity and the prefixes include every fixed maximizer.

Remove an increasing number of these families sufficiently slowly that the actual removed density tends to $`\sigma`$. The remaining list $`R`$ has limiting density $`r=\rho-\sigma`$ and is sparse. Otherwise adding a single further progression to a sufficiently large **fixed** prefix would exceed $`\sigma`$ on a subsequence. Pass to a further subsequence with $`M_V(R)\to M_R`$. Throughout the argument assignment of winners uses the original $`V`$.

Each part of positive limiting density has the presentation of [Bases §1](bases.md), with horizontal dimension $`d\ge1`$ and finitely many offset directions. Group the parts by comparability of their horizontal bases. By diagonal extraction each pair is comparable or remains noncomparable on every further subsequence. Let $`\sigma_1`$ be the density of the one-dimensional classes and $`\sigma_2`$ the density of all the higher-dimensional classes. Thus

```math
\rho=r+\sigma_1+\sigma_2.
```

We prove the sharper intermediate statement

```math
1\le M_R+\sigma_2,\qquad
1<M_R+\sigma_2\quad\text{if }\sigma_2>0. \tag{C}
```

### 2. Turning coverage into a conditional inequality

Fix presentations of the classes as in [Horizontal §1](horizontal.md). Each class may begin with an arbitrarily large finite prefix whose indices are integral. All later parts are included using rational coordinates with individually bounded denominators. Extraction of further limits preserves $`\rho,r,\sigma_1,\sigma_2,M_R`$. We can do this afresh for different choices of the prefixes.

Take joint limits of the lattice observations, each fixed part's count of hits, and the count of hits won by $`R`$. Use product spaces of countably many observations and finite congruence levels. A fixed positive-density part has a uniformly integrable count by [Incidence §1](incidence.md). Its raw count includes all its centers. For $`R`$ count only the global winners, which have bounded second moment by [External §1](external.md). Counts are nonnegative integers. At a covered time a global winner hits. For any fixed prefix the chance of missing both that prefix and the winners in $`R`$ is bounded by $`p_N(V)`$ plus twice the normalized number of omitted speeds. The omitted fraction tends to $`\sigma`$ minus the prefix density. Taking limits and exhausting the prefix gives coverage almost surely. Parts of limiting density zero do not affect this argument.

Condition on all observations including levels of the classes with $`d\ge2`$, and only on the **linear** lattice with its levels in each class with $`d=1`$. The expected contribution from $`R`$ is $`M_R`$ by [External](external.md). Write $`F_i`$ for the conditional **signed** raw count in higher-dimensional class $`i`$, of unsigned density $`\rho_i`$. We include the indices for both signs, so each hit is counted twice. By [Incidence (2)](incidence.md) and [Horizontal §1](horizontal.md), $`F_i`$ is a nonnegative function of its own class observation, of mean $`4\rho_i`$. The class observations are independent.

For the one-dimensional classes use the conditional probability of at least one hit. Given any $`\eta>0`$ this probability is at most $`\eta`$ on a positive-probability event depending only on the one-dimensional linear data. Indeed omit a tail of density below $`\eta/4`$. For the remaining finitely many parts require a sufficiently short lattice vector in each of the corresponding linear lattices. Their offset layers then have small hit probability by [Horizontal §2](horizontal.md), and the omitted parts have total conditional expected unsigned count below $`\eta/2`$ by integration of their offsets. Only this upper bound has to depend on the linear data.

Thus, almost surely on this event,

```math
1\le M_R+\tfrac12\sum_{i:\,d_i\ge2} F_i+\eta.
```

The right side is independent of the event. Letting $`\eta`$ decrease gives

```math
\sum_{i:\,d_i\ge2} F_i\ge2(1-M_R)
  \quad\text{almost surely}. \tag{D}
```

No joint independence of the hit counts themselves has been used.

### 3. The bound and the exclusion of equality

Take finitely many higher-dimensional classes and merged integral prefixes leaving total higher-dimensional density $`\kappa`$ outside these prefixes. Use independently in these classes the changes of probability of [Horizontal §§3–5](horizontal.md). Each is absolutely continuous. In the indicated order of limits the expected left side of (D) has upper limit at most $`2\sigma_2+2\kappa`$. Indeed the signed expectation costs twice the prefix density and at most four times the remaining density. Let $`\kappa\downarrow0`$ to obtain the weak bound in (C).

Suppose equality holds. Fix a higher-dimensional class $`i`$ with its entire presentation and limiting densities. Test the **other** higher-dimensional classes as above, leaving arbitrarily little density untested. These other presentations may use further extractions, preserving all the fixed limits of class $`i`$. By (D) and independence, integrating over the other classes gives

```math
F_i\ge 2\rho_i\quad\text{almost surely}. \tag{E}
```

Indeed the total on the left of (D) is at least $`2\sigma_2`$ and the other terms can have mean arbitrarily close to or below $`2(\sigma_2-\rho_i)`$. This argument works for **every** fixed presentation, without requiring simultaneous versions of (E) on a common probability space.

For an integral prefix in class $`i`$ of density $`\rho_i-\kappa_i`$, the horizontal test inside that class therefore satisfies

```math
F_i-2\rho_i\ge0,\qquad
  \limsup_{\delta\downarrow0}\limsup_{P\to\infty}
\mathbb E_{\mathrm{test}}(F_i-2\rho_i)\le2\kappa_i.
\tag{F}
```

Here $`\delta`$ controls the real vertical spacing, the real shear width is chosen for each $`\delta`$, and $`P`$ is a prime cutoff. By [Equality and enlargement](rigidity.md), every fixed integral subfamily keeps the same limiting horizontal law through all later prefix enlargements. Formula (F) forces its horizontal sum to be at most $`2\rho_i`$ almost surely. This is impossible in dimensions above two or for a nonzero affine layer. In dimension two with only the homogeneous layer, [Removing a line](plane.md) contradicts (E) itself. Thus there is no such $`i`$, proving the strict part of (C).

### 4. Winners and quantifiers

We always have

```math
M_R-r>1-\rho.
```

This follows from (C) and $`\rho=r+\sigma_1+\sigma_2`$ if either structured density is positive. If both are zero then $`R`$ omits only $`o(N)`$ terms, so $`M_R\ge3/2`$ by the [scale-mass theorem, (2)](../scale-mass/). This last input is needed only for the strict saving when the entire structured part has density zero.

Put $`\alpha=(M_R-r-1+\rho)/4>0`$. Eventually the sum of $`2\omega_v-1`$ over $`R`$ is at least $`N-|V|+3\alpha N`$. Deleting terms with $`\omega_v\le1/2+\alpha`$ costs at most $`2\alpha N`$ in this sum. The remainder is still sparse, proving (B). For (A) minimize over sublists $`W`$ with $`\omega_v>1/2`$ the maximum of

```math
\frac{E_+(W)}{N^3},\qquad
  \frac{\big(N-|V|-\sum_{v\in W}(2\omega_v-1)\big)_+}{N}.
```

Every subsequence has a further one where these minima tend to zero, so this holds on the original sequence. This proves Theorem 2.

If Theorem 1 failed, take a subsequence satisfying (G) by diagonal selection. Apply (B) and choose $`\eta<\alpha/2`$. The approximating family captures at least $`\alpha N/2`$ elements of $`W_N`$ on that extraction, contradicting sparsity by pigeonhole. This proves Theorem 1. $`\square`$
