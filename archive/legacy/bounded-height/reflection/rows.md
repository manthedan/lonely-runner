# The two row counts

[The theorem and notation](README.md) use the normalization before rescaling. Write $`q`$ for a denominator label with real position $`Q`$, and $`h`$ for an input with real position $`r`$. Both include all retained compact coordinates. A unit denominator here is prime to six and seven. At primes $`p\ge11`$ it can have any divisor mask $`T`$.

## 1. Lifts and the bit at five

We use [the conditional mark argument](../rows.md) and [the enlargement argument](../application.md). In the finite coordinates at primes at least seven, choose residues for $`h,q-h`$ with no common prime divisor of $`m`$. If their sum is the chosen denominator residue and $`F_m(q)<1`$, we have the implications of Section 2 of the application with $`F_m`$ in place of the original profile. For each implication we only need its displayed input and output labels. A bad input cell of the enlargement has value one, so cannot be a gap or contribute a positive deficit. A bad output cell proves its required lower bound automatically. At most five cells must be good for a given implication. Uniform independent lifts of the two input residues to the omitted digits give uniform lifts individually for each linear position used, as at least one coefficient is a unit at every omitted prime. The chance that an actual density exceeds the enlarged one in some required good cell is at most $`5/16`$. The cost of a common omitted prime is at most $`\sum_{p\ge7}p^{-2}<1/4`$. Thus compatible lifts exist. Null exceptional sets disappear by disintegration at almost every pair of the remaining labels. These arguments also apply to the implications below. The one-variable low pair test uses uniform lifts of the single input.

At five there are just two possible values of any profile after fixing the other coordinates. The directions $`h,q-h,q-2h`$ correspond to the three distinct slopes $`0,1,1/2`$ of $`h/q`$ giving a zero label modulo five when $`q`$ is a unit there. Thus one can assign the bit one to each of the three positions with probability $`\beta_0`$ and leave all bits zero with probability $`1-3\beta_0`$, the three single assignments being mutually exclusive. When $`5\mid q`$ take all bits zero. Every assignment used admits primitive labels of positive measure. The same construction works for the triple $`h,q-h,q+h`$ by using $`-1`$ in place of $`1/2`$. The joint distribution on the first two bits is identical in these two constructions. We will only use one triple at a time. Multiples by two and three keep the same bit.

For a fixed denominator residue at all finite primes from seven up, take $`h`$ uniformly subject to avoiding $`T`$. Each position $`h,q-h,q-2h,q+h`$ is individually uniform subject to the same avoidance. This also holds on the inactive coordinates if a single prime $`p\ge11`$ is treated by a table. With the bit assignment, every ordinary speed position then has the specified marginal. At the fold the first two roles at the child have the law of the first and third roles at the parent, in either order. This follows from the exchangeable law of the three bits, and at the finite primes from the bijections $`h\mapsto2h,q-2h`$ preserving the allowed residues for fixed $`q`$.

## 2. Below two

Let $`Q=2-s`$, $`0<s<c`$. Use the two ordinary positions $`h,q-h`$ on $`0<r<Q/2`$. If $`r>c`$ also count $`q+h`$ when within height. We claim that at a missing denominator the row costs have the following properties.

1. For $`r>c`$ the three positions cannot all be absent.
2. For $`0<r<c`$ absence of both ordinary positions forces both $`2h`$ and $`q-2h`$.

These are first integer assertions, with $`o(N^2)`$ exceptions. The same symbols in linear forms denote the positive integers before normalization. At the inverse fraction $`a/q`$, $`ah\equiv1\bmod q`$, clearance is strict unless a speed has residue zero or $`\pm1`$ after multiplication by $`a`$. The zero residue is absent since $`2Q>C`$. The only candidates are $`h,q-h,q+h`$, since $`2Q-r\ge3Q/2>C`$. This proves the first test. For the second use [the low pair test](../rows.md) to get $`2h`$. To force $`q-2h`$ move to

```math
\frac{a+z/N}{q},\qquad z=\frac{Q-1}{Q+r}+0^+,\qquad e=\frac{1+zr}{Q}.
```

At zero increment $`e=(1+r)/(Q+r)>1/2`$ and $`z+e=1`$. Just above, $`e>1/2`$, $`z<1/2`$ and $`z+e>1`$. A hit requires a speed $`v\equiv jh\bmod q`$ with $`|j+zv/N|\le Q`$, so $`-3\le j\le1`$. The term $`q+h`$ is excluded at $`j=1`$. For $`j=-1,-2,-3`$ the only possible representatives are $`q-h,q-2h,q-3h`$, respectively, since $`2Q-3r>C`$ and $`3r<Q`$. The last fails by $`z-3e<-1`$. These strict exclusions are uniform on compact trimmed ranges with sufficiently small fixed increment. The disjoint-interval argument of [the row tests, Section 2](../rows.md) gives the stated exception count, since failure produces strict clearance with a fixed margin in units of $`1/N`$ on the trimmed ranges.

For the limiting tests, write $`X,Y`$ for the two ordinary densities. Conditional on absence of the denominator, the two ordinary marks are independent. Thus when $`r>c`$ the third density is at least $`(1-X)(1-Y)`$, with zero for an out-of-height term. When $`r<c`$ and $`X,Y<1`$, the densities of $`2h,q-2h`$ are at least $`1-X,1-Y`$ respectively, using the low pair test for the first and conditional independence of the last mark from the first ordinary mark for the second. All these inequalities persist on enlarging the densities by Section 1.

Set $`L_h=(1-X)(1-Y)`$ for $`r<c`$ and zero otherwise. With $`m_h`$ the sum of counted densities we have $`m_h-1\ge XY-L_h`$. Where $`L_h`$ can be positive, it is at most the product of the ordinary densities at the successor $`2h`$, since $`2r<Q/2`$. Take expectations over the bit and finite coordinates, using the three roles with $`q+h`$ only where $`r>c`$. The law of the child ordinary pair suffices for this comparison. The map $`h\mapsto 2h`$ preserves product measure onto its image in the remaining coordinates by the factor two of real expansion and the index two at the two-adic coordinate. Consequently the integral of $`L_h`$ is at most that of $`XY`$, and the row mass is at least $`Q/2=1-s/2`$.

The speeds charged lie below $`Q`$ or above $`Q+c=C-s`$. Their images are disjoint. Thus with $`M_v,H_v`$ denoting mass and upper mass in the speed law at $`v`$, the unused upper interval pays at least $`(H_v-s)/3`$. In the unused interval $`(Q,2)`$ retain just the speeds in $`U_6`$ prime to seven. These pay at least $`\alpha K_v\min(s,b)/3`$, by the definition of the lower widths. The two intervals are disjoint. Hence

```math
3M_v\ge3-3s/2+H_v-s+\alpha K_v\min(s,b).
```

This is (1) of the main proof.

## 3. Above two

Let $`Q=2+d`$, $`0<d<c`$. Apply [the application, Sections 2–3](../application.md) with the bit assignments of Section 1. At an individual missing residue the fixed-sum pairing works in every finite coordinate at primes from seven up. For the extra tests of [the tail argument](tail.md), keep all inactive coordinates fixed as specified there and use the indicated table at one active prime. Write $`w`$ for the resulting speed law. These laws are invariant under multiplication by two and three, including when the weight at one prime depends on divisibility at another.

For clarity, the quantities transported by the table are the threshold sets of the two positive-part deficits of the application. The compatibility conditions use the allowed missing sums in the active coordinate. An admissible pair of positive deficits forces the second output density to be at least the second deficit, and away from the terminal rows it forces the first output density to be at least the first deficit. The consequences for a common threshold $`z`$ are that the child at $`1-z`$ avoids the two projections, and the terminal difference mass is paid by the terminal density after integration over $`z`$. On inactive labels these implications are evaluated on the fixed-sum pairs. The bit law is unchanged when the new pair consists of the first and third bits in either order. The finite table bounds therefore telescope under the same fold, with the same low-pair reservation, as in the application. In particular the unused part of a row with no predecessor is at least the sum of the ordinary densities less one, since the potential is nonnegative. No pure-bin enlargement is needed in these tables.

With $`A(w)`$ the price in this law, we get

```math
d\ge A(w)+3\int_{d<j<2d,\ 0<\nu_2(j)\in2\mathbb Z} F_{m,w}(q-j)\,dj,
```

where the integral is in the $`\mathcal X`$ coordinates and $`F_{m,w}`$ is the profile averaged with $`w`$. All finite-coordinate averages in this expression are on the reflected speed. Restrict the integral to speeds $`q-j\in U_6`$ prime to seven. Under $`w`$ the seven coordinate is independent and uniform. At two the specified positive even valuations have measure $`1/6`$ and imply $`q-j`$ is odd. The unit test at three contributes $`2/3`$. The guaranteed lower interval in each speed class then gives

```math
d\ge A(w)+\rho\,\mathbb E_w\min(d,b).
```

This use of the lower widths is uniform in the two-adic label of $`q`$ up to null sets. The width $`b`$ depends only on the bit and the tail mask. Replacing $`d`$ inside the minimum by $`x`$ costs at most $`\rho(x-d)_+`$. Thus

```math
\phi(d)\ge A(w)+\rho\,\mathbb E_w\min(x,b). \tag{11}
```

For the basic law this is (2). The right side of (11) is the expectation of a single modified price on speed labels. At the cap let $`d`$ decrease to $`c`$ from above, where all sums are available. The discarded row errors tend to zero at each fixed quotient and fixed table, as in the application, and the same reflected subintervals are available up to a vanishing loss. This gives (11) also at $`d=c`$ for every test used here.
