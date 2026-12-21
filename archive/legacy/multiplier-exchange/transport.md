# The change of time

[Main results and proof index](README.md)

Use [the coordinates of the incidence](incidence.md). Fix $`P>1`$, $`0<\epsilon<1`$, and a block $`S`$ with the coupling of [the assignment lemma](assignments.md#1-the-finite-experiment). We keep $`P,\epsilon`$ fixed while taking limits over these blocks. We use $`o(1)`$ for errors tending to zero in that order, after the initial limit in $`N`$.

## 1. States and admissibility

On the block let $`v_*=s u_*+h`$. Define

```math
\tau_p=\begin{cases}l_p/(v_*)_p,&(v_*)_p\text{ a unit},\\
  0,&\text{otherwise},\end{cases}
\qquad N_{i,p}=n_i-w_i\tau_p\quad(i=1,2).
```

Use the actual speed $`v`$ of the column in this prescription before the limit. At each prime consider the three valuations of $`d,N_{1,p},N_{2,p}`$. Allow all three zero, or exactly one equal to one with the other two zero. On allowed states write $`A`$ for the primes with $`p\mid d`$ and $`D`$ for those with $`p\mid N_{2,p}`$. Thus $`\Omega=A\cup D`$ as in the assignment lemma. Also require the marker speed to be a unit at every prime in $`\Omega`$.

Read $`F`$ in (4) from the second sparse table on $`S`$. On the allowed states it has $`F(D)=f_{w_2}(n_2)`$. Indeed at $`p\mid w_2`$ the shifted and unshifted numerators agree modulo the full $`p`$-part of $`w_2`$, and otherwise their valuations there do not enter the mask. This observation also proves the equality if $`p`$ is a nonunit prime of the marker.

The cost in (11) of forbidden states and missing marker units is $`o(1)`$. To see this, bound using (10), drop the bounded horizontal weights and remove the sparse masks for an upper estimate. Conditional on the marker and both labels, the shifted numerator digits are independent Haar. The multiplier $`d`$ has the uniform finite marginal by [the first label law](incidence.md#1-coordinates-of-the-sparse-hits). Thus the forbidden valuations cost $`O(\sum_{p>R}p^{-2})`$. At each prime the unconditioned probabilities of the two occupation types are exactly $`r_p`$ each. The marker speed is a nonunit with probability at most $`1/p`$ at every prime in $`S`$ since these exclude $`\mathcal B`$. The additional cost is therefore also $`O(\sum_{p>R}p^{-2})`$.

Given $`\Omega,F`$ use a transition matrix $`Q_{\Omega,F}(D,D')`$ from the assignment coupling. Each row and column sums to one. It vanishes unless $`F(D)=F(D')`$. Use only successful transitions, meaning those satisfying (5), and write $`Q^+`$ for the resulting matrix. We may insert the sum of $`Q^+(D,D')`$ over $`D'`$ in (11) on allowed states with an additional cost $`o(1)`$. Indeed in the same raw upper estimate the table $`F`$ is independent of the occupation and assignment. This follows by conditioning on the second label and its numerator outside $`S`$, since the other shifted digits have independent Haar laws. To see the assignment experiment exactly in that estimate, put forbidden local valuations in the unoccupied state. Dropping the global restrictions only increases the bound on the lost mass. Apply the assignment lemma.

## 2. A fixed exchange

Consider a successful transition. Set

```math
\rho=P_{D'}/P_D=a/b
```

in lowest terms. Thus $`a`$ is the product of primes moving from $`A`$ to $`D'`$ and $`b`$ that of primes moving from $`D`$ to the new multiplier. At finite size take an integer $`r_0`$ representing $`\tau`$ to a sufficiently high level on the marker unit primes in $`S`$ and zero modulo $`m`$ and to sufficiently high precision at the other primes of $`S`$. Change variables by

```math
\begin{aligned}
  t'&=\rho(t-r_0)+r_0,& l'&=\rho(l-vr_0)+vr_0,\\
  d'&=d/\rho,& w_1'&=b_i d',\\
  n_1'&=n_1-w_1r_0+w_1'r_0,&
  n_2'&=\rho(n_2-w_2r_0)+w_2r_0.
\end{aligned} \tag{13}
```

The second label and the column's horizontal index are unchanged. The integrality of $`d'`$ and $`n_2'`$ follows from the states at primes dividing $`a,b`$ respectively. At units of the marker the new $`\tau'_p`$ is $`\rho(\tau_p-r_0)+r_0`$. Therefore the shifted numerators become $`N_{1,p}`$ and $`\rho N_{2,p}`$ respectively. At other primes of $`S`$ the three tested valuations stay unchanged by the precision of $`r_0`$ and since $`\rho`$ is a unit there. In particular the swapped assignment is exactly $`D'`$, the states remain allowed, and the same rule with inverse ratio recovers the original data.

Outside $`S`$, the valuation of $`n_2`$ truncated at the prime part of $`w_2`$ is unchanged. Hence the whole table on $`S`$ stays the same. The second mask still holds by the transition rule. The first within-group election also persists. This is clear on the block from the allowed states and outside it from the equal prime parts of $`d,d'`$ and the formula for $`n_1'`$. The condition $`m\mid l`$ is unchanged since $`r_0`$ is zero modulo $`m`$ and the primes dividing $`m`$ are outside $`S`$. The two original centers map by the same invertible affine function of time, so distinct centers stay distinct. The error coordinates satisfy

```math
z'=\rho z,\qquad y_1'=y_1,\qquad y_2'=\rho y_2. \tag{14}
```

We have $`\rho>1`$ so the new multiplier is in its group. In the reverse direction the condition is $`d'\le L_i/\rho`$.

## 3. The incidence identity

For each fixed pair of assignments the original integral is $`1/\rho`$ times the target integral of its transported tests. We give details because the identity is needed for arbitrary horizontal bits in limiting third products.

At finite size partition by the marker unit set in $`S`$. Choose a fixed integer $`D_0`$ supported on those units and divisible by sufficiently high powers of all of them. Sum over representatives $`r_0`$ of the residues modulo $`abD_0`$, taking them zero modulo $`m`$ and to the required precision at the other primes of $`S`$ by the Chinese remainder theorem. Impose

```math
l-vr_0\equiv0\bmod bD_0.
```

This gives the requisite residues of $`\tau`$. The map (13) at a fixed $`r_0`$ sends this condition bijectively to $`l'-vr_0\equiv0\bmod aD_0`$. Each original column occurs $`a`$ times in the sum over representatives, each target column $`b`$ times. A change of variables between uniform time in the original interval and uniform time in its image contributes no further factor to the normalized averages. The target interval gives the same averages as time uniform modulo $`N!`$ for all large $`N`$ since the fixed tests in use have fixed periods dividing both interval lengths. Indeed the integral masks and the table tests are periodic under integer time shifts, and the finitely many residue tests and rational copies have bounded fixed periods. The ratio $`b/a`$ is the asserted factor. The calculation holds with the bit $`r_N(j)`$ or without, and with any fixed horizontal tests on the column.

Here is the passage to limiting incidence. One may first require global first winners on both sides in addition to within-group winners, and bound the unmarked column counts in both relevant windows by a fixed integer. This gives an exact bijection under (13) with the additional conditions on both sides. In the original variables the extra failure of the target global election requires a suppressed primitive hit in the target window. At each fixed rational copy of time this has probability tending to zero by (1) of the statement. There are only finitely many representatives and ratios for this block. The converse holds in the target variables. Thus these extra failure events cost $`o_{N\to\infty}(1)`$ under the column count cutoffs by uniform integrability of the corresponding sparse products. Include all the unmarked counts at the finitely many time changes in the extraction. They converge to finite counts in law. The cutoffs can now be removed in the limiting laws by domination by the integrable incidences in (10). The same reasoning permits arbitrary fixed cylinder tests of the assignments and table, and the cut at $`d'/L_i=1/\rho`$ has null boundary. These arguments give the identity for $`k`$, and also for $`\bar r`$ by the unmarked identity with a horizontal weight, using bounded approximation on $`x,u_*`$.

## 4. The resulting weight

Return to unprimed notation on the target. Compute $`\Omega,D,F`$ there. Insert the weight

```math
H=1_{\{\text{allowed states and required units}\}}
\sum_{E\subset\Omega}
Q^+_{\Omega,F}(E,D)\,
1_{\{d\le L_i/\rho\}}a_1(b_i\rho d),
  \qquad \rho=P_D/P_E\text{ in the summand}. \tag{15}
```

Every nonzero term uses an integral old multiplier. Thus $`0\le H\le1`$ by the column sums, and $`H=0`$ unless $`d/L_i\le1/P`$. After the transfers, (11) is

```math
\frac1P\int (k-\bar r)1_{\{z\in PJ,\ m\mid l\}}
a_2(w_2) H\,1_{\{y_1\in I_1,\ y_2\in P I_2\}}\,d\Lambda
  +O(\epsilon)+o(1). \tag{16}
```

Indeed each successful ratio is in $`[P,(1+\epsilon)P]`$. Replace $`1/\rho`$ by $`1/P`$ and the windows $`\rho J,\rho I_2`$ by $`PJ,P I_2`$. The changed regions are bounded by endpoint strips of total length $`O(\epsilon P)`$ in either expanded coordinate. Apply the column-sum bound and (10), using that $`d/L_i\le1/P`$ costs $`O(1/P)`$ of the first label mass. Thus the $`O(\epsilon)`$ constant is independent of $`P`$. The order of the limits does not require any uniformity in the number of assignments for the earlier passage from finite size.
