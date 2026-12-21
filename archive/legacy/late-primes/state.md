# A displacement and its unit parts

[Main results and proof index](README.md)

Use the [narrow selections](scales.md#2-projection-to-a-narrower-window) at $`s`$ and put $`W_s=sX/N`$. Fix $`x,y`$ and choose integers $`P_0,Q_0`$ with $`X Q_0-Y_0 P_0=1`$. Write

```math
n_x=P_0 J+X l,\qquad n_y=Q_0 J+Y_0 l.
```

For fixed $`J`$ these describe all solutions, with $`l\bmod\gamma`$ corresponding to common lifts. Each choice has pair measure at most $`2/(N^2\gamma W_s)`$ before summing the pairs. Define

```math
E_x=\frac Ns(xt-n_x),\qquad v=E_x W_s/J
```

and likewise use $`E_y,E_z`$ for the other normalized errors. As in [coordinates at a pair](../prime-gap/inputs.md#1-projection-to-a-pair),

```math
\begin{aligned}
  E_x&=(J/W_s)v,\qquad E_y=(J/W_s)(Y_0 v/X-1),\\
  E_z&=-(a E_x+b E_y)/c,\qquad
    N^2\,d\nu_s=\frac{|J|}{\gamma W_s^2}\,dv.
\end{aligned} \tag{7}
```

The formula for $`E_z`$ assumes the normal vanishes on both rows. The measure here is on the branch at the fixed pair and $`J,l`$, using absolute differentials.

## 1. Pair deletions

At a total cost $`o(H^{-3})`$ in $`\nu_s`$, impose the following conditions on the pairs used for selection.

* No prime $`r`$ above $`B`$ divides $`J`$ twice, or divides both labels and both numerators of the anchor pair.
* Whenever $`r>B`$ is prime and divides $`(\gamma,J)`$, both

```math
P_0 J/r+X l,\qquad Q_0 J/r+Y_0 l \tag{8}
```

are units modulo $`r`$.
* Put $`\mathcal I=[P,P^{1+\epsilon/4})`$. No prime in $`\mathcal I`$ dividing $`J`$ divides $`XY_0`$. The number of primes in $`\mathcal I`$ dividing $`J`$ is at most $`P^{1-\epsilon/2}`$.

For the first condition sum the pair bounds for squares and for two divisible hits, at total cost $`O(\sum_{r>B}(r)^{-2})`$. For the second condition use the same bound for the cost. Indeed $`r\mid J`$ costs $`O(1/r)`$ and, with $`J`$ fixed and $`(r)^2\nmid J`$, each nonunit condition in (8) selects at most one class of $`l\bmod r`$. This is immediate if the coefficient of $`l`$ is a unit, and otherwise the constant term is a unit. Sum the branch upper bound over these classes and the multiples $`J`$ of $`r`$ to get the stated cost, without assuming conditional uniformity. For the last condition restrict first to pairs with $`\omega(XY_0)\le P^{1-\epsilon/2}`$ as (5) requires. The first failure costs $`O(P^{-\epsilon/2})`$ by the pair bound summed over those factors. The count of prime factors in the interval has bounded integral by Mertens' estimate, which gives the other deletion.

Choose one witnessing extension with its prime $`p`$ and divisor $`R`$ at each retained pair and time by a fixed measurable rule. On this input all three labels have rank at most $`K`$ among the list multiples of the reduced denominator at their own center, ordered by label. Indeed any earlier such label hits too.

## 2. Matching the residues

Write

```math
S=|J|/(pR),\qquad U=J/S=\pm pR.
```

For each prime power $`r^{\,e}`$ exactly dividing $`\gamma`$, define $`l_0`$ by

```math
l_0\equiv \left(U/r^{\,\nu_{r}(U)}\right)^{-1}l
\pmod{r^{\,e}}. \tag{9}
```

These congruences give a bijection of residues modulo $`\gamma`$ for each $`U`$. Keep the state $`(S,l_0,v)`$ and the index $`i=(z_i,a_i,b_i,c_i,p_i)`$ with $`p_i=p`$. Subscripts distinguish extensions, including $`u_i=\gamma/(x,y,z_i)`$ and $`f_i=c_i/u_i`$.

Consider two indices $`i,j`$ with inputs at this same pair and state, allowing different original $`U_i,U_j`$. Require

```math
p_i\ne p_j,\qquad p_i\nmid u_j,\quad p_j\nmid u_i.
\tag{10}
```

Use

```math
U'=p_i p_j,\qquad J'=S U',
```

and obtain the residue $`l'`$ from (9) in reverse at $`U'`$ and the common $`l_0`$. Then all four output numerators are integral with the two normals still vanishing on their respective triples. The ranks of the first two labels remain at most $`K`$ at their new centers, whenever these centers occur as hits.

**Integrality.** Write $`A_i=a_i P_0+b_i Q_0`$ and $`D_i=a_i X+b_i Y_0`$, so

```math
D_i\gamma=-c_i z_i,\qquad
c_i\mid A_i J_i+D_i l_i
```

at the input for $`i`$. The second test gives the integrality of the third numerator, and the first identity shows that it is independent of the lift of $`l_i`$.

At every prime $`r`$ with $`\nu_r(U_i)=\nu_r(U')`$, the entire test persists. Indeed $`J'`$ is $`J_i`$ multiplied by the $`r`$-adic unit $`U'/U_i`$, and $`l'`$ is $`l_i`$ multiplied by that unit modulo $`r^{\nu_r(\gamma)}`$ by (9). The lift ambiguity in the second term is divisible by the $`r`$-part of $`c_i`$.

If a prime occurs in $`U_i`$ but not in $`U'`$, it divides $`R_i`$, hence divides the common displacement of the input. It cannot divide $`f_i`$ since $`J_i`$ has no repeated prime above $`B`$. Nor can it divide $`u_i`$. Otherwise both anchor labels have higher valuation than $`z_i`$, so agreement of each anchor with $`z_i`$ would give divisibility of both anchor numerators, excluded in §1. Thus $`r\nmid c_i`$.

The only possible new prime is $`p_j`$. Here $`p_j\nmid S`$ by the square deletion for input $`j`$, so if new then $`p_j\nmid J_i`$ and $`p_j\nmid f_i`$. By (10) it is again coprime to $`c_i`$. This proves integrality for $`i`$, and interchanging $`i,j`$ gives the other extension.

**Ranks.** For $`r\nmid U_i U'`$ the gcd of each anchor label with its numerator has unchanged valuation from the input $`i`$. This follows from the same unit scaling, since the ambiguity for $`X l'`$ has valuation at least $`\nu_r(X\gamma)=\nu_r(x)`$, and likewise at $`y`$.

At either output prime $`r=p_k`$, $`k=i,j`$, the same argument compares with input $`k`$ because $`\nu_r(U_k)=\nu_r(U')=1`$. Neither anchor has gcd divisible by $`r`$ on that input. Indeed $`r\nmid XY_0`$ by §1, so the labels have equal valuation. If it is positive, divisibility of one numerator would imply divisibility of both by $`r\mid J_k`$.

Finally if $`r\mid U_i`$ but $`r\nmid U'`$, then $`r\nmid J'`$. When $`r\nmid\gamma`$, any anchor whose label is divisible by $`r`$ has unit numerator by the displacement equation. When $`r\mid\gamma`$, (9) gives modulo $`r`$

```math
n'_x\equiv \frac{U'}{U_i/r}(P_0 J_i/r+X l_i),
  \qquad n'_y\equiv \frac{U'}{U_i/r}(Q_0 J_i/r+Y_0 l_i).
```

Both expressions are units by (8). Thus both output gcds divide their counterparts from input $`i`$. The reduced denominators can only increase by divisibility, proving the rank assertion.
