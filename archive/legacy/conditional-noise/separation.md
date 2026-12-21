# Which translated observations are additional?

[Main results and proof index](README.md)

Use the notation and the joint limit of [the coupling](coupling.md). We first work under the joint law with the randomized units.

## 1. Active and inactive classes

For a clock $`\gamma`$ and a prime $`p`$ with nonempty support in that clock, let $`i_p`$ be the highest class on which its coefficient there is nonzero. Call an observed $`W`$ root **active** in this clock if $`j_p(v)<i_p`$ for at least one such prime. This is a property of a cluster in the limit, by the common classes. Write $`A^\gamma`$ for the active part of $`X^\gamma`$. Clock zero has no active part.

The rest of $`X^\gamma`$ is determined from $`X`$ and $`\kappa`$ by a time-preserving transformation. Restrict to the same inactive labels of $`X`$, and at each prime of the clock's support use the change

```math
a_p\longmapsto
\begin{cases}
  a_p+\kappa_p\gamma_{p,i_p}u_p,&j_p=i_p,\\
  a_p,&j_p>i_p.
\end{cases} \tag{6}
```

Indeed all lower coefficients disappear on compact tag cuts by separation of the levels. At the finite stage the change at class $`j`$ is the sum of $`\kappa_p\gamma_{p,i}p^{m_{p,j,N}-m_{p,i,N}}u_{v,p}`$ over coefficients at $`p`$. Restrict first to given classes and compact open tag annuli, so both forward and inverse changes of any compact window stay within fixed compact windows. Continuity in the tags and units gives (6), then exhaust. These statements involve the joint observations on $`W`$ and the units, and hold simultaneously by countability.

## 2. Shared centers

Use a compact speed range, real times in $`[-T,T]`$ and the gate $`a\in d^{-1}\widehat{\mathbb Z}`$, with $`T,d`$ fixed. In clock $`\gamma`$ the gate at $`v`$ gives exactly the centers

```math
z\in[c^\gamma]+(dv)^{-1}\mathbb Z,
```

where brackets select a rational representative of the finite adèle modulo the integer subgroup, defined modulo one. All estimates below allow two clocks with arbitrary fixed shifts, even if the representatives depend on the units.

A useful bound holds at any prime $`p`$. Consider a shared center at labels $`v,w`$ with $`\nu_p(v)-\nu_p(w)\ge J>0`$. Write $`z=\sigma+n/(dv)`$ at $`v`$ and use $`\sigma'`$ for the other shift. Necessarily

```math
n+dv(\sigma-\sigma')\in p^J\mathbb Z_p.
```

Since $`p^J\mid dv`$, this uses at most $`p^{-J}`$ of the numerators at $`v`$, **simultaneously** for all such $`w`$. The expected number of these $`v`$ roots on our compact window, summed over $`v`$, is $`O(p^{-J})`$ by the lengths of the intervals. The constant can depend on the fixed window. The reverse order uses the corresponding bound at $`w`$.

This proves the following two exclusions of exact common centers on fixed windows, up to $`o(1)`$ in probability.

* A clock on $`W`$ against the original removed list $`D`$. Keep finitely many possible first primes of removal, losing arbitrarily little by tightness. At each fixed first prime the removed labels are dispersed by (4), while the $`W`$ valuations lie on finitely many levels up to arbitrarily small losses. The dispersed labels within $`J`$ of these levels number $`o(N)`$ for fixed $`J`$. Apply the preceding bound to the others and take $`J`$ large.
* The active part of clock $`\gamma`$ against clock zero on $`W`$. Keep finitely many indices and offsets throughout the support of $`\gamma`$, again with an arbitrarily small loss. At a prime witnessing activity, if the two indices differ, apply the preceding bound since the levels separate. If the indices at this prime agree, the difference of the shifts has denominator at $`p`$ of exponent

```math
m_{p,i_p,N}-\nu_p(\gamma_{p,i_p})
```

  for all large $`N`$. Indeed the top term dominates the finitely many lower terms and the exponent tends to infinity by activity. It exceeds the exponents of $`dv,dw`$ since the indices are both lower. Thus the cosets have empty intersection.

The first argument also applies between labels of a fixed first prime of removal and those with later first prime. At the earlier prime these latter labels are outside its dispersed set.

## 3. No common normalized coordinate at a further prime

Take $`E`$ containing the clock supports and a further prime $`q\notin E`$. We claim that in either comparison of §2 no two points in a given class $`j`$ at $`q`$ have the same $`\lambda_q`$. The comparison is between the two processes and allows arbitrary times. Here use only the roots on which this class is defined.

In the finite lists put $`b=m_{q,j,N}`$ and restrict offsets at $`q`$ to $`[-R,R]`$. Since both shifts vanish at this finite component, coincidence to $`J`$ digits at centers $`z,z'`$ requires

```math
q^b(z-z')\in q^J\mathbb Z_q. \tag{7}
```

For different centers in the real window we have $`0<|z-z'|\le 2T/(NA)`$. Average the difference of the shifts over the units. As in [the shifted pair estimate](../clock-occupancy/election.md#2-different-centers), its law is bounded by $`B_E=\prod_{p\in E}(1-1/p)^{-1}`$ times uniform on the subgroup of some order $`D_0`$, the order of the difference modulo one. Thus the displacements at $`v,w`$, counted modulo one with total weight $`d^2vw`$, are dominated by that weight times $`B_E`$ times uniform on the subgroup of order

```math
L=\operatorname{lcm}(dv,dw,D_0).
```

Write the short signed representative of a displacement as $`k/L`$. By (7) the nonzero integer $`k`$ must be divisible by $`q^{J-b+\nu_q(L)}`$, hence by $`q^{J-R}`$ for $`J>R`$. The shortness condition leaves at most

```math
4TL/(NA q^{J-R})
```

such integers, with no rounding term because zero is excluded. Each pair of centers has a common observation interval of length at most $`2T/(NA)`$ modulo one. This period calculation is valid also for intervals crossing zero since the actual difference $`z-z'`$ in the real window is the short signed representative. The expected count of such pairs is at most

```math
\frac{8 B_E T^2 d^2 v w}{(NA)^2 q^{J-R}}
  =O(q^{R-J}/N^2)
```

on the fixed compact speed range. Summing and using §2, the probability of any such pair, including coincidences, has upper limit $`O(q^{R-J})`$. At the first comparison the offsets can be required just on the chosen class of $`D`$.

The test of equal residues is open and closed on the bounded annuli of tags. On fixed windows with continuity boundaries one passes by joint convergence of the raw observations, using finitely many classes at the support primes first. Let $`J\to\infty`$ before exhausting the tag cuts and compact windows. This proves the claim. We also obtain that the two processes have no common times, since the nonzero displacements of size at most $`\delta/(NA)`$ cost $`O(\delta)`$ by the same count without the digit restriction. This latter argument requires no class restriction at $`q`$.
