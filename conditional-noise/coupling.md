# Clocks with random unit multipliers

[Main results and proof index](README.md)

## 1. Selection and labels

Use the selection on $`Y`$ of [the normalized deletion argument](../conditional-lists/deletion.md#2-all-primes). Write $`D_{p,N}`$ for the set discarded at prime $`p`$ by rank cutoff. For every fixed $`p`$ it satisfies

```math
\frac1N\max_k\#\{v\in D_{p,N}:\nu_p(v)=k\}\to0. \tag{4}
```

Outside it use the countable valuation classes at that prime. Their centers $`m_{p,j,N}`$ have pairwise differences tending to positive or negative infinity. Write $`i<j`$ at $`p`$ when $`m_{p,i,N}-m_{p,j,N}\to-\infty`$. This order can differ from the index enumeration. For labels in a class the pairs of index and offset from the center are tight, taken on the whole list outside $`D_{p,N}`$. If all levels have population $`o(N)`$ use $`D_{p,N}=Y`$ with a dummy class.

The removed list $`D=Y\setminus W`$ is the union of $`D_{p,N}`$ over the first $`k_N`$ primes, with $`k_N\to\infty`$. Mark each removed label by its first prime of removal. These first primes are tight in units of $`N`$ by the diagonal choice in [the selection](../conditional-lists/deletion.md#2-all-primes). Retain the following data as auxiliary labels, with their natural compactifications.

* On $`W`$ use just the class indices and the unrotated tags $`u_{v,p}=v p^{-m_{p,j_p(v),N}}`$. At primes not yet processed one may use arbitrary indices. At every fixed prime all the $`W`$ labels are outside $`D_{p,N}`$ eventually.
* On $`D`$ use the first prime of removal, membership bits in $`D_{p,N}`$, and the indices and tags as above when outside those sets. When in $`D_{p,N}`$ record also $`\nu_p(v)-m_{p,j,N}`$ for every fixed class, in the integers with two infinite endpoints. By (4) only the endpoints occur there in the limit. Use fixed defaults on inapplicable coordinates.

In particular the extra data on $`D`$ are never supplied as observations for the earlier list. Use one-point compactifications of the tag fields and countable discrete index sets, where needed. The full auxiliary label spaces are compact metric.

## 2. Joint limits and clocks

Temporarily take independent Haar units $`\kappa_p\in\mathbb Z_p^\times`$, independent of the quotient sample. Use all the clocks of (2) with these units on $`W`$, and use clock zero only on $`D`$. The raw observations consist of the real time $`s=NA(t-z)`$, speed $`x_v`$, auxiliary label, and finite coordinate at every $`v`$ and $`z\in\mathbb Q`$. Write $`\omega_N`$ for this tuple of raw counting measures, $`\mu_N(\kappa)`$ for its law given the units, and

```math
\Xi_N=(\kappa,\mu_N(\kappa)).
```

The raw observations are in the product of the vague topologies. Use weak convergence for the probability measure coordinate of $`\Xi_N`$.

Pass to a subsequence with limiting label measures in compact speed ranges and a joint limit $`(\omega,\Xi)`$ with $`\Xi=(\kappa,\mu)`$. Indeed each clock is tight by its marginal law, which is the original one on its list. Then so is the tuple by using summable failure probabilities. The random conditional laws are tight as well. For example choose compact sets with unconditional failure probabilities below $`\epsilon 2^{-2j}`$, and use Markov's inequality to require all their conditional failure probabilities at most $`2^{-j}`$ except with probability $`\epsilon`$. This produces a tight family of probability measures and hence a relatively compact one. The joint limit satisfies

```math
\mathcal L(\omega\mid\Xi)=\mu, \tag{5}
```

by testing bounded continuous functions of each argument. The joint observations at clock zero on both lists are independent of $`\Xi`$, since their finite law does not depend on the units.

Group by equal time in each process separately. Denote the process on $`W`$ by $`X^\gamma`$ at clock $`\gamma`$, writing $`X=X^0`$, and the one on $`D`$ by $`Z_D`$. The full pair-height condition permits [compact grouping](../poisson-observers/process.md#3-passage-to-the-limit) and gives the exact factorial pair measure at each clock, with the usual raw bound $`ds\,\rho(db)\,da`$. Here $`b`$ includes the speed and $`\rho`$ is the limit in compact speed ranges of $`\sum_v (x_v/N)\delta_{b_v}`$ on the relevant labels. In particular $`\int x^{-1}\rho(db)\le C`$. These statements apply also to any further deterministic choices of the units with joint convergence. At every root of $`X^\gamma`$ the indices are ordinary indices and the tags are finite and nonzero. At each prime $`p`$ the roots of any one cluster of $`X^\gamma`$ have the same class and the same $`\lambda_p=a_p/u_p`$ by [the common-coordinate calculation](../profile-clocks/clocks.md#1-joint-limits). The same holds on $`D`$ for roots in tight classes at that prime.

## 3. Dilations that keep a finite set of clock names

Fix a finite set of clocks with support on primes in a finite set $`E`$. Call a positive rational $`h`$ permitted when $`\nu_p(h)=0`$ for all $`p\in E`$. Under simultaneous multiplication by $`h`$ on the real and finite coordinates of these processes and on the removed process, the law is invariant with a corresponding transformation of $`\Xi`$, without changing any clock names in the chosen set.

Here is the exact transformation. In the quotient sample multiply the real and finite coordinates by $`h`$ and independently transform the units by

```math
\kappa'_p=h p^{-\nu_p(h)}\kappa_p.
```

The quotient and product of unit laws are preserved. At each clock $`\gamma`$ the transformed observation is the dilation of the old observation at the clock $`\gamma'`$ with

```math
\gamma'_{p,j}=p^{-\nu_p(h)}\gamma_{p,j}.
```

Indeed $`c^\gamma(\kappa')=h c^{\gamma'}(\kappa)`$. For permitted $`h`$ this fixes each chosen clock. This action on the **full** tuple is continuous, and acts on the measure coordinate by pushforward. Hence it gives the assertion with $`\Xi`$ in the joint limit. Simultaneous translations of real time preserve the joint law with $`\Xi`$ fixed. On the finite quotient they translate the sample by a real constant divided by $`NA`$.

We will also use a different dilation action after selecting the units. Multiplication by $`h`$ on the quotient sample with units kept fixed uses the clock $`\gamma/h`$ in the old sample. This acts for every positive rational $`h`$. It preserves each conditional law on the full tuple, without the restriction to permitted dilations. The translations of finite coordinates by $`c^\gamma`$ act on the $`W`$ tuple alone by reindexing the clocks, with the corresponding invariance at fixed units.

## 4. Shears at a further prime

Let $`q\notin E`$ be a prime. At each fixed class $`j`$ at $`q`$, translate the quotient's finite component by $`c q^{-m_{q,j,N}}`$ at $`q`$ alone, for $`c\in\mathbb Q_q`$. On class $`j`$ this acts in the limit by the shear

```math
a_q\mapsto a_q+c u_q,
```

simultaneously at all the chosen clocks and on the removed process. It fixes each higher class and every set of removed labels with valuation difference from this class tending to $`+\infty`$. It fixes $`\Xi`$ in this marginal law. In fact it fixes the finite units, their conditional law coordinate is unchanged, and the added amount at label $`v`$ is $`c v q^{-m_{q,j,N}}`$. On compact cuts of the tags of each higher class this tends uniformly to zero in $`\mathbb Q_q`$. For a dispersed part one uses the growing gap from the given class. These conclusions pass on finite windows, first on compact cuts, as in [the triangular action calculation](../profile-clocks/clocks.md#2-actions-on-the-observations). No lower classes are included in this invariance assertion.
