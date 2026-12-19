# The full common part in the lift average

[Main results and proof index](README.md)

Use [the character expansion](../slope-radial/phases.md). The fixed small-prime cutoff is $`P\ge2`$. At primes $`p\mid\beta`$ or $`p\le P`$ prescribe exact gcd valuations for both numerators. Cap them at $`J_p=J`$ if $`p\le P`$, and at $`J_p=1`$ otherwise. Here $`J`$ is a fixed positive integer. Omitting larger valuations costs arbitrarily little weighted mass by the [marked pair estimate](../scale-mass/README.md#3-marked-pair-correlation-away-from-identical-centers) after sparse deletion, since for a uniform numerator the omitted probability is at most

```math
\sum_{p\le P}p^{-J-1}+\sum_{p>P}p^{-2}.
```

We can choose $`P`$ large and then $`J`$ large. All estimates in this chapter allow constants depending on these fixed choices. We write $`\mathcal T(\beta)`$ for any bound $`O(\tau(\beta)^{O(1)})`$, allowing different fixed exponents at different occurrences.

## 1. Statement

Write

```math
D=(m,C),\quad R=C/D,\quad \alpha=(D,A),\quad
a_*=D/\alpha,\quad \beta_*=\beta/a_*,\quad
i=\alpha j',\quad s=\beta_* j',\quad D\mid\eta_\xi.
```

Thus $`R/\beta_*\mid A`$ and $`j'`$ is coprime to $`R/\beta_*`$. At fixed $`v,G,\beta`$, put

```math
L_0=\prod_{\substack{p\mid\beta,\ p\nmid A\\
w_p=\nu_p(W)\le J_p}}p^{w_p}.
```

Split by the indicated valuations $`w_p`$ using a single class when $`w_p>J_p`$ at each prime.

At a character as in [the lift formula](../slope-radial/lifts.md#1-the-signed-count) take the average over the lifts of $`i=mW-nA`$, with the prescribed gcd valuations, the fixed $`D`$ restriction and the auxiliary mask of [the expansion §1](../slope-radial/phases.md#1-auxiliary-mask). Leave out the two factors in its formula (2) that are already independent of the lift. Then the average has, on $`\mathcal T(\beta)`$ pieces, the form

```math
\begin{aligned}
  &h(i,u,\xi)\ e\left(\frac{\lambda W}{R L_0}\right),\qquad
    e(x)=\exp(2\pi i x),\\
  & |h(i,u,\xi)|\ll\frac{\mathcal T(\beta)}{a_* F},\qquad
    F=\frac{\beta_*}{(\beta_*,u\eta_\xi/D)},\\
  &j'\lambda\equiv L_0 a_*u(\eta_\xi/D)\pmod {R/\beta_*}.
\end{aligned} \tag{1}
```

The coefficient, integer frequency and modulus are independent of $`W`$ on each class. The classes can be chosen before $`D,i,u,\xi`$, with only the fixed gcd prescriptions and the indicated valuation splits, including those for $`p\le P`$ if needed. We have $`L_0\mid W`$, $`L_0\ll\beta`$, $`(L_0,A)=1`$. All prescribed valuation choices are included in the bound on the number of pieces. At zero frequency in the horizontal lattice, the lift factor before summing prescriptions is a nonnegative scalar bounded by $`1/a_*`$.

For a reduced ratio $`u/s=a_1/c`$, write $`u=a_1 n_1`$, $`s=c n_1`$, and take $`k_0=(n_1,\beta_*)`$. Then

```math
B_*=\beta_*/k_0\mid c,\qquad F\mid B_*,
  \qquad D B_*/F\mid\eta_\xi. \tag{2}
```

Indeed $`B_*`$ divides $`c`$ so is coprime to $`a_1`$, and $`F=B_*/(B_*,\eta_\xi/D)`$. Also the congruence in (1) implies

```math
c\lambda\equiv L_0\beta\,a_1(\eta_\xi/D)
\pmod {R/\beta_*}
```

by multiplying the original congruence by $`c`$ and using $`c u=a_1\beta_* j'`$, then cancelling $`j'`$.

## 2. A single prime in the common part

All calculations are local by the Chinese remainder theorem. Fix $`p\mid\beta`$ and write

```math
e_p=\nu_p(C),\quad b_p=\nu_p(\beta),\quad
a_p=e_p-b_p=\nu_p(A),\quad d_p=\nu_p(D),\quad
l_p=(d_p-a_p)_+,\quad b_p^*=b_p-l_p.
```

Thus $`l_p=\nu_p(a_*)`$ and $`b_p^*=\nu_p(\beta_*)`$. Put $`t_p=\nu_p(F)=(b_p^*-\nu_p(u\eta_\xi/D))_+`$. We use $`\nu_p(0)=+\infty`$. With $`x=m/D`$, the phase locally is the additive character with residue $`u(\eta_\xi/D)x^{-1}`$ modulo the $`p`$-part of $`R`$, incorporating the fixed Chinese remainder unit. A trivial modulus gives a constant.

We use a simple character sum. In a $`p`$-adic ball of units at depth $`h\ge1`$, inversion maps uniform measure onto the ball about the inverse center with the same depth. This follows by reduction modulo each prime power, since inversion permutes units preserving distances. A character of conductor $`p^f`$ is zero on average there if $`h<f`$, and otherwise is constant. Thus a shell about a unit center can be treated by two balls. For the entire unit set use the full ring minus the depth-one ball about zero, and note that inversion preserves uniform measure on the unit set. In these statements a ball of depth $`h`$ has mass $`p^{-h}`$ before normalization. One may use uniform $`p`$-adic lifts of the free variable, since all restrictions and phases below use only digits available modulo the periods of the two numerators.

Suppose $`d_p<a_p`$. Then $`W`$ is a unit at $`p`$ and the lifts are parametrized by uniform $`n`$ modulo the $`p`$-part of $`w`$. The condition on $`m=(i+A n)/W`$ forces $`\nu_p(i)=d_p`$, and $`x^{-1}= W/(i/D+(A/D)n)`$. The exact gcd valuation on $`n`$ prescribes one ball or shell about zero. At depth $`h\ge0`$ its ball gives a uniform distribution, after the affine map and inversion, on the ball about $`(i/D)^{-1}`$ at depth $`a_p-d_p+h`$. Thus its phase is the central one, linear in $`W`$, times a coefficient independent of $`W`$. This coefficient vanishes unless $`h\ge t_p`$, since $`e_p-d_p=(a_p-d_p)+b_p^*`$. Its magnitude is at most $`p^{-h}\le p^{-t_p}`$. The central phase gives the congruence in (1) since $`i/D=j'`$ up to the unit $`a_*^{-1}`$ at $`p`$.

Now suppose $`d_p\ge a_p`$. Write $`W=p^{w_p}W_0`$ locally and use $`z=W_0 x`$. The initial condition $`p^{d_p}\mid m`$ has probability $`p^{-l_p}`$ provided $`p^{a_p}\mid i`$, which is necessary. When $`a_p>0`$ this is because $`w_p=0`$ and we use uniform $`n`$, and when $`a_p=0`$ we use uniform $`m`$. In either case $`z`$ is then uniform before the further restrictions, and

```math
n=\frac{p^{w_p+l_p}(D/p^{d_p})z-i/p^{a_p}}
{A/p^{a_p}}. \tag{3}
```

For $`d_p=e_p`$ the character is trivial. Both prescribed gcd valuations can be read from $`z`$ and (3) without using $`W_0`$. For $`w_p>J_p`$ the second prescription depends only on $`i/p^{a_p}`$, since $`\nu_p(w)\ge w_p>J_p`$, so the single class suffices even then.

For $`d_p<e_p`$ the restriction on $`m`$ is exactly the unit condition on $`z`$ after consistency of the prescriptions. The phase is evaluated on $`x^{-1}=W_0 z^{-1}`$ and its conductor there is $`p^{t_p}`$ since $`e_p-d_p=b_p^*`$. The second valuation in (3) leaves the full unit set, its intersection with a ball or shell about a unit, or the empty set. This follows by solving a single divisibility first and, for exact valuations below the end of the modulus, excluding the next one. A full unit set gives a scalar independent of $`W_0`$. The other nonconstant phases have the form of a character at the inverse center multiplied by $`W_0`$. In particular they can occur only for $`w_p\le J_p`$. Each surviving ball costs at most $`p^{-t_p}`$ by its depth, and the same bound applies to each term in the difference for an unrestricted unit set. With the initial cost this gives $`O(1)`$ pieces with coefficient at most $`p^{-l_p-t_p}`$. The congruence in (1) is vacuous here since $`\nu_p(R/\beta_*)=0`$.

## 3. Combination

At primes outside $`\beta`$ the character is fixed over the lifts since the local part of $`C`$ divides $`A`$. Whenever nontrivial it is evaluated at $`W/(i/D)`$ locally, with the congruence of (1) before inserting $`L_0`$. This uses that $`D`$ divides $`i`$ locally and that $`i/D`$ is a unit whenever $`R`$ has a nontrivial local part. At the finitely many further primes prescribed in advance, [the expansion §2](../slope-radial/phases.md#2-character-dependence-on-w) allows finitely many classes of $`W`$ independent of $`i,u,\xi,D`$. The other primes use the auxiliary probabilities in §1 there.

Now $`W_0=W/p^{w_p}`$ contributes only at $`p\mid L_0`$ when $`w_p>0`$, so all terms are characters in $`W/L_0`$ modulo $`R`$. The Chinese remainder theorem gives (1), multiplying the local congruences by $`L_0`$. Since the number of prescriptions and choices per prime is bounded and $`L_0\ll\prod_{p\mid\beta}p\le\beta`$, all assertions follow. At zero frequency only the initial probability bound $`\prod p^{-l_p}=1/a_*`$ is needed.

If the common part was divided by a prime power before this calculation, we may also retain prescriptions at that prime when it no longer divides $`\beta`$. In the case used below its removed exponent is one. If $`p\mid A`$, the lifts are uniform in $`n`$, $`W`$ is a unit and the local phase on the $`p`$-part of $`R`$ is fixed as above. Its magnitude and the prescribed valuations on both numerators are independent of $`W`$. When $`p\nmid A`$ there is no local character, and the change from $`m`$ to $`W_0m`$ removes $`W_0`$ in (3). Thus $`\nu_p(W)\le J_p`$ and the single further class suffice, with a bounded number of extra pieces.
