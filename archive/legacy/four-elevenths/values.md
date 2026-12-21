# Rational values along a projected path

[Ordinary lines](lines.md#2-agreement-of-lines) · [Returning to the original bins](return.md)

## 1. Short lists of possible values

For each retained projected path use its line from [Lines §2](lines.md#2-agreement-of-lines). Its primitive integer coefficient triple $`(D_0,D_2,E)`$ has height at most $`P^9`$ since a cross product of two distinct point representatives specifies it up to scaling. For every retained auxiliary label of this path,

```math
(D_0,D_2,E)\equiv E(c_p(v_0),c_p(v_2),1)
\pmod{p^\sharp},
  \qquad p^\sharp\nmid E.
```

Thus we have rational values $`v_i^*=D_i/E`$ at the two ends agreeing with the digits $`c_p(v_i)`$ modulo $`p^\sharp`$. In this chapter the values may depend on the projected path. Congruence of a rational number is used only at moduli coprime to its reduced denominator.

Because the projective point (15) lies on the line, we have

```math
A v_0^*-B v_2^*+C=0.
```

Consequently

```math
v_1^*=\frac{q(v_0^*+J_r)}r-J_q
  =\frac{u(v_2^*+J_w)}w-J_u \tag{19}
```

is well defined and has height at most $`P^{13}`$. The first two edges used in (16) give $`v_1^*\equiv c_p(v_1)\pmod{p^\sharp}`$ for every retained auxiliary label of the path, since $`r`$ is a unit at that prime.

At each $`v`$ list the rational values used there in any of the three roles. The list has size

```math
\lesssim P^{1-\eta}
  \lesssim P^{2T}. \tag{20}
```

Indeed each value agrees with the digits there at $`\gtrsim P^\eta`$ distinct auxiliary labels and two distinct values agree simultaneously at $`\lesssim1`$ labels, by a nonzero cross determinant. For a list of size $`L`$, Cauchy–Schwarz over the $`\lesssim P`$ labels bounds the incidence number $`S`$ by $`S^2\lesssim P(S+L^2)`$. As $`\eta>1/2`$, the second term is absorbed and $`S\lesssim P`$, giving (20).

## 2. The middle edges

For a projected edge $`(v,q,y)`$ say a value $`A_0/E_0`$ in the list at $`v`$ prescribes the edge if

```math
q^\sharp\mid A_0+E_0 J_q \tag{21}
```

with the fraction in reduced form. Thus it is congruent to $`-J_q`$ at this prime.

If $`v_1^*`$ fails to prescribe the edge labeled $`q`$ at $`v_1`$, the prime $`q^\sharp`$ must divide the reduced denominator of $`v_0^*`$. Indeed otherwise the first expression in (19) is congruent to $`-J_q`$ modulo $`q^\sharp`$, since $`(r,q^\sharp)=1`$. This membership of $`q^\sharp`$ in the denominator permits $`\lesssim1`$ choices of $`q`$ given $`v_0^*`$, by (3).

Count the incidences exhibiting this failure by their paths **in the auxiliary graphs**. Choose the auxiliary label $`p`$, the right vertex $`v_0`$ and one of its listed values. There are $`\lesssim P^{1+\tau}`$ choices for the edge on the first step, and then only $`\lesssim1`$ choices of the next edge since the label $`q`$ has the restriction just proved and each left vertex has at most one edge of that label. The last two steps have $`\lesssim P\ell`$ choices. By (20) this gives at most

```math
\lesssim P R P^{-2\tau}\cdot P^{2T} P^{1+\tau}\cdot P\ell
```

incidences. This saves a power against $`P R P^{-2\tau}(P\ell)^2`$ since $`3T+\tau\le4T<1`$ by (6). Starting at $`v_2`$ proves the same bound for failure to prescribe the edge with label $`u`$. Retain $`\gtrsim P R P^{-2\tau}(P\ell)^2`$ incidences with both middle edges prescribed by $`v_1^*`$.
