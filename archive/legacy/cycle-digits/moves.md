# Projecting to a single original row

[Main results and proof index](README.md)

## 1. How many moves start at one assigned row?

Take the transfers from [Lemma 3](degrees.md#2-two-orientations-at-each-row), using position zero as the starting row. By [Transport §2](transport.md#2-original-values) these are $`\gtrsim P^{26/3}`$ distinct transfers.

At a fixed assigned original row $`\gamma=(x,a/d)`$, fixing the extra first leg $`\lambda`$ prescribes the lifted system, the lift $`u`$ and its assigned value up to subpowers. Indeed the leg gives the two original edges and hence the lift by construction. The digit $`L`$ in Transport §2 gives $`u^\circ=(a/d+L)/p`$. Consequently by Lemma 3 for this choice of $`\gamma,\lambda`$ there are

```math
\lesssim P^{4/3}\ \text{transfers},\qquad
  \lesssim P^{2/3}\ \text{possible cycle legs at }x. \tag{16}
```

Here the cycle legs belong to the first cycle and are read outwards, in either direction. Each is obtained by projecting a lifted leg. The two lifted rows in it give the original rows and their edge labels fix the original edges.

For future use, fixing the first cycle and $`\lambda`$ gives only $`\lesssim1`$ transfers. At each of the four assigned original rows $`a_i/d`$ of this cycle, the lifted numerator $`b_i`$ satisfies $`p b_i\equiv a_i\bmod d`$. Thus $`b_i/d`$ is determined modulo one and the lifted row to within $`\lesssim1/T`$. Use the local count there and the labeled edge bound. This argument uses the coprimality of $`p`$ and $`d`$ at the final digit too.

The number of choices of $`\gamma`$ in our ranges is at most $`\lesssim K P^{3+g}\lesssim P^{19/3}`$ by [Degrees §1](degrees.md#1-the-planar-variance-estimate). We retain $`\gtrsim P^{26/3}`$ transfers with

```math
D(\gamma)\lesssim P,\qquad
\#\{\text{first cycles occurring at }\gamma\}\lesssim P^{5/3}. \tag{17}
```

For any fixed $`\delta>0`$, the choices with $`D>P^{1+\delta}`$ cost

```math
\lesssim P^{4/3-1-\delta}\sum_\gamma D(\gamma)^2
  \lesssim P^{26/3-\delta}
```

by (16) and [Degrees (10)](degrees.md#1-the-planar-variance-estimate). Then $`\gtrsim P^{5/3+2\delta}`$ first cycles at a single $`\gamma`$ occur for at most $`\lesssim P^{19/3-2\delta}`$ choices of $`\gamma`$ by [Transport (6)](transport.md#2-original-values). Each such $`\gamma`$ now has at most $`\lesssim P^{7/3+\delta}`$ transfers. Let $`\delta`$ go to zero sufficiently slowly to get (17).

Since the transfer count per retained $`\gamma`$ is now $`\lesssim P^{7/3}`$, there are $`\gtrsim P^{19/3}`$ choices each with $`\gtrsim P^{7/3}`$ transfers. Fix any such $`\gamma`$. We have $`D(\gamma)\asymp_*P`$ and $`\gtrsim P`$ different $`\lambda`$ by (16). The first cycle can be required to occur in $`\gtrsim P^{2/3}`$ transfers by dropping the less frequent ones via (17), preserving all the displayed count exponents. These transfers represent distinct moves.

## 2. Rectangles

Make the graph of [Theorem 1](README.md#2-forced-structure) from these transfers. The left degree bound follows from (16). For each first cycle $`C`$ let $`m_C`$ count the distinct $`\lambda`$ used with $`C`$. We have $`\sum_C m_C\gtrsim P^{7/3}`$ by the multiplicity bound in §1, so

```math
\sum_C m_C(m_C-1)\gtrsim P^3
```

by Cauchy–Schwarz and (17). Each choice of two distinct $`\lambda`$ gives a rectangle, using on the right the two ordered legs of $`C`$ from $`x`$, which are distinct. The right pair determines $`C`$ up to subpowers by [Transport §3](transport.md#3-two-prescribed-legs). This proves the required count and finishes Theorem 1.
