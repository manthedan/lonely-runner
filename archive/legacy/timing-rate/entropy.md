# Additivity over the second coordinate

[Statement and proof index](README.md)

Use [the candidates](candidates.md) and their known masses and scales. We first allow a finite-alphabet symbol $`V_i`$ per candidate containing any fixed finite collection of tests of the following kinds.

* Finite Borel partitions of $`T_i/h_i`$, with an allowed value of infinity.
* Whether an actual $`S`$ point occurs at candidate $`i`$, with a separate empty symbol if it does not.
* At actual points, finite partitions by capped counts of roots with label in fixed finite-measure label bins, with $`|u_p|_p,|u_r|_r`$ bounded, and tests on the finite coordinates outside $`p,r`$. Use the cut $`a_l\in d^{-1}\mathbb Z_l`$ there and residues of $`da`$ modulo an integer prime to $`pr`$, using all residues in each such test. On each cut the root count is finite because the two omitted coordinates are bounded at the given pair and label cut.

The symbol is unchanged up to fixed permutations under the two translations and dilations by $`p,r`$. In the third type, the two dilations only permute residue bins. These symbols along with $`\mathcal G_0`$ generate all the future actual $`S`$ observations on any selected candidate list by countable refinement. In fact the exact $`p,r`$ root coordinates are determined by the label and the two supplied coordinates. The known scales give true times from relative times.

## 1. A conditional rate

Fix $`V`$ and $`\alpha>0`$. Write $`V_n(B,L)`$ for the vector of these symbols on the list

```math
m_i\ge\alpha,\qquad h_i\le L,\qquad
y_i\in B,\qquad x_i\in p^{-n}\mathbb Z_p.
```

Its conditional entropy given $`\mathcal G_0`$ is at most the expected size of the list times the logarithm of the alphabet size, and the vector even has finite unconditional entropy. Indeed the list length has finite mean and hence finite entropy by comparison with the geometric law. Any earlier-measurable ordering gives the same conditional entropy.

For bounded balls $`B\subset\mathbb Q_r`$ let

```math
H_B(L)=\lim_{n\to\infty}
p^{-n}H(V_n(B,L)\mid\mathcal G_0).
```

The limit exists. Partitioning the first-coordinate ball into its $`p`$ children gives nonincrease of the normalized entropies by conditional subadditivity. Each child gives the same entropy by translation symmetry. Rational translations suffice since the balls are open. This symmetry also proves the assertion on the expected list size in [the theorem](README.md#3-zero-conditional-entropy-per-unit-volume).

Take first $`B=\mathbb Z_r`$ and put $`H(L)=H_B(L)`$. Under $`D_p`$ the time bound $`L`$ becomes $`pL`$, the first-coordinate ball becomes $`p^{-(n-1)}\mathbb Z_p`$, and the second-coordinate ball stays fixed. Conditional entropy is preserved by the bijection of earlier information and the known permutations. Thus

```math
H(pL)=pH(L). \tag{3}
```

Under $`D_r`$ the time bound becomes $`rL`$, the first ball remains fixed and the second becomes $`r\mathbb Z_r`$. It follows that $`H_{r\mathbb Z_r}(rL)=H(L)`$. By subadditivity and translation symmetry on the $`r`$ children,

```math
H(rL)\le rH(L). \tag{4}
```

These relations force $`H(L)=cL`$ for some finite $`c\ge0`$. The function is nondecreasing in $`L`$ because the list cut is known earlier. For any $`s>0`$ choose integers $`a_j`$ and nonnegative integers $`b_j`$ with $`s_j=p^{a_j}r^{b_j}\ge s`$ and $`s_j\to s`$. This is possible by density of the multiples of $`\log r/\log p`$ modulo one, since $`p,r`$ are distinct primes. Then (3) and (4) give $`H(sL)\le H(s_j L)\le s_j H(L)`$. Passing to the limit and interchanging $`L,sL`$ proves equality. By translations and all integral powers of $`D_r`$ we have

```math
H_B(L)=c |B| L \tag{5}
```

for every bounded ball $`B`$ of positive radius.

## 2. Two disjoint regions

For nested balls $`B\subset B'`$ let $`V_n(B'\setminus B,L)`$ have the analogous meaning. The sum of the conditional entropies over a finite ball partition of $`B'`$ exceeds the conditional entropy of $`V_n(B',L)`$ by $`o(p^n)`$ according to (5). Taking the partition to include $`B`$ and using conditional subadditivity on the rest gives

```math
I\big(V_n(B,L);V_n(B'\setminus B,L)\mid\mathcal G_0\big)=o(p^n), \tag{6}
```

where $`I`$ is conditional mutual information. This persists on discarding any information on either side, allowing earlier-measurable choices of the sublists and of tests on their symbols. In particular (6) holds for any fixed bounded time and mass cuts on each side and any of the indicated finite symbols. Take a common larger $`L`$, smaller positive $`\alpha`$ and a common refinement first.

## 3. Applying the recovery

For the target vector $`Y_n(B,L)`$ use $`Y_i=g(T_i/h_i)`$ only. By [recovery outside a ball](recovery.md#3-deleting-an-entire-ball), $`Y_0(B,L)`$ is measurable in $`\mathcal G_0`$ and all actual future $`S`$ points with $`y_i\notin B`$. By increasing the available outside lists and refining the finite symbols, for every $`\delta>0`$ there are a bounded ball $`B'\supset B`$, a positive mass cut $`\alpha'`$, a finite $`L'`$, a finite symbol $`V`$ and an integer $`k\ge0`$ such that

```math
H\big(Y_0(B,L)\mid\mathcal G_0,V_k(B'\setminus B,L')\big)
  \le\delta. \tag{7}
```

Here the outside vector uses $`\alpha'`$. Indeed the lists exhaust all candidates on that region and the observations recover the indicated process. Conditional entropy of a finite-valued variable converges by martingale convergence of its conditional probabilities. For a countably valued variable of finite entropy first aggregate a tail into one symbol, at cost bounded by its unconditional entropy loss. This proves (7).

Partition $`p^{-n}\mathbb Z_p`$ into its $`p^n`$ translates of the integral ball for $`n\ge k`$. In each of these unit balls the analogous conditional entropy bound holds by translation, using a translate of the outside observation in (7). All its first-coordinate positions still belong to $`p^{-n}\mathbb Z_p`$, which contains the translating element and the entire subgroup $`p^{-k}\mathbb Z_p`$. Therefore

```math
H\big(Y_n(B,L)\mid\mathcal G_0,V_n(B'\setminus B,L')\big)
  \le p^n\delta
```

by conditional subadditivity. By (6), dropping the outside observation increases this bound by only $`o(p^n)`$. Divide by $`p^n`$ and let $`\delta\downarrow0`$. This proves (1).

For a fixed finite time partition applied to $`T_i`$ directly, approximate $`Y_0(B,L)`$ conditionally using $`\mathcal G_0`$ and increasingly fine finite partitions of $`T_i/h_i`$ on the same unit ball. The conditional entropy tends to zero as before since $`h_i`$ is known. Apply the same unit-ball summation, now with (1) for the approximating symbol. This proves the fixed-bin extension, and it also permits any fixed joint finite test of the known $`h_i`$ and $`T_i`$.

Finally take all answer vectors whose earlier conditional probability is at least $`\exp(-\epsilon p^n)`$. There are at most $`\exp(\epsilon p^n)`$ such vectors, with measurable enumeration by testing countably many possibilities. For the realized vector, the negative logarithm of that conditional probability has mean the conditional entropy. By Markov's inequality the omission probability tends to zero for each fixed $`\epsilon>0`$. This proves the menu statement.
