# Strips on a translated prime grid

[Main results and proof index](README.md)

## 1. A comparison at a common angle

Use [the height representation (1)](mixed.md#1-statement) on a list of at most $`N`$ distinct speeds. Let $`\theta\in[0,1)`$ and suppose $`k`$ distinct rationals $`r_j`$ have witnesses $`v_j`$ in the list with

```math
v_j r_j\in\mathbb Z,\qquad |v_j(\theta-r_j)|\le1.
```

Write $`s_j=\operatorname{den}(r_j)`$, $`u_j=(s_j,s_j r_j)`$. Take a sublist with assigned rationals $`r(v)`$ satisfying

```math
r(v)\ne r_j\ \text{for all }j,\qquad
q_v=\operatorname{den}(v r(v))\le N,\qquad |v(\theta-r(v))|\le1.
```

Here $`k\ge1`$ is fixed. Use the integral covectors

```math
w_v=(q_v v,q_v v r(v)),\qquad c_v=\gcd(w_{v,1},w_{v,2})>0.
```

For any fixed $`D\ge1`$ take half-open real intervals $`I_v`$ of lengths $`\ell_v\in[N^{-D},1]`$ and arbitrary complex functions $`\omega_v`$ of modulus at most one on the divisors of $`c_v`$. As in [the strip estimate](../fixed-tests/planes.md#1-the-estimate), write

```math
Y_v(x)=\ell_v^{-1}\sum_{n\in\mathbb Z}\omega_v(\gcd(c_v,n))
\mathbf1_{I_v}(w_v x-n),\qquad
\mu_v=\int_{\mathbb T^2}Y_v.
```

**Lemma.** For any measurable $`B_j`$ on the circle bounded by one in modulus, uniformly,

```math
\frac1N\sum_v\left|\int_{\mathbb T^2}(Y_v(x)-\mu_v)
\prod_{j=1}^k B_j(u_j x)\,dx\right|=o(1). \tag{6}
```

All sums here use the assigned sublist. There is no variation hypothesis on the $`B_j`$.

## 2. Choosing a prime

Write $`[u,w]`$ for the determinant of the two rows. Put $`L_0=N^{2D+3}`$. We use the two collections of integers

```math
w_{v,1},\qquad [u_j,w_v]\quad(j\text{ fixed}).
```

The integers are nonzero. For any given nonzero value of $`m w_{v,1}`$, $`0<|m|\le L_0`$, there are at most $`N^{o(1)}`$ choices of both $`m`$ and $`v`$ together. Indeed for each $`e=e_v`$ multiply that value by $`e/S`$. This gives $`m q_v a_v`$, a polynomially bounded integer. Factorization leaves $`N^{o(1)}`$ possibilities, each determining the speed, and $`e`$ has only $`J=N^{o(1)}`$ choices.

For the second collection we need only that each value of $`m[u_j,w_v]`$ determines at most $`N^{o(1)}`$ possible $`m`$ in the same range. Multiply by $`e_v a_{v_j}/s_j`$. The result is

```math
m e_v a_{v_j}\,q_v v(r(v)-r_j),
```

an integer since $`v/v_j=a_v e_{v_j}/(e_v a_{v_j})`$ and $`v_j r_j`$ is integral. It is polynomially bounded, since $`v|r(v)-r_j|\le1+v/v_j`$. As before, for each choice of $`e_v`$ the divisor estimate applies to this fixed scaled value.

Choose a prime $`P\in[N^A,2N^A]`$, with $`A>10D+20`$ fixed, preserving every inequality between different integers in each multiplied collection, including zero. Also require $`P\nmid [u_i,u_j]`$ for $`i\ne j`$. This is possible by the prime number theorem. There are $`O_k((N L_0)^2)`$ differences and each nonzero one has $`O_C(J+\log N)=N^{o(1)}`$ prime factors by the height bounds and the common angle. Thus the same counts of multipliers and indices hold for values in $`G=\mathbb Z/P\mathbb Z`$. In particular $`P`$ is coprime to every $`c_v`$.

## 3. Replacing the arbitrary tests

Write

```math
x=x_0+x'/P
```

with $`x_0`$ uniform on the torus and $`x'`$ independent uniform in $`G^2`$. This gives the exact integral after averaging over $`x_0`$. By the triangle inequality it suffices to bound the average of the expression with each absolute value taken after averaging just in $`x'`$.

For fixed $`x_0`$ we obtain arbitrary bounded functions of $`u_j x'`$ and the functions $`H_v=Y_v(x_0+x'/P)-\mu_v`$ of $`w_v x'`$ in $`G`$. Indeed $`(w_v/c_v)x'`$ in $`G`$ is determined by $`w_v x'`$, so these data determine $`w_v x'/P`$ modulo $`c_v`$. The dominating weight for $`|H_v|`$ is

```math
W_v=1+\ell_v^{-1}\mathbf1_{J_v}(w_v x'),
```

where $`J_v`$ is the cyclic interval defined by $`t/P\in I_v-w_v x_0`$ modulo one. This weight has mean $`2+O(N^D/P)`$ and changing $`w_v x'`$ by at most $`\delta P/N^D`$ in $`G`$ changes it by at most $`2\delta`$ in $`L^1`$.

Order the tests by [the determinant rule](../fixed-tests/planes.md#2-ordering-the-tests), with multiplicity bound $`N^{1/2}`$ for each vector, valid by §2. The determinants remain nonzero and each value in $`G`$ of $`m[u_j,w_v]`$, $`0<|m|\le N^{D+1}`$, determines $`N^{o(1)}`$ choices of $`m`$. These are precisely the inputs of the rule. Thus after discarding $`o(N)`$ indices and ordering separately on each of the $`k`$ parts, the required [box hypothesis (1)](../fixed-tests/boxes.md#1-setting) holds on every part of size $`\gg N`$. Smaller parts can be treated by taking subsequences as there.

Now [the replacement argument](../fixed-tests/planes.md#3-replacing-a-test) applies unchanged. It needs the dependence on $`w_v x'`$ in the first translation, the displayed envelope and its translation bound, independence of the required pairs of forms over $`G`$, and the box hypothesis. For any prescribed error tolerance this reduces the claim to products of structured replacements, uniformly in $`x_0`$. Their product is a periodic polynomial nilsequence $`\Psi`$ on $`G^2`$ of bounded complexity depending only on the tolerance and fixed parameters. The choice of $`\Psi`$ may depend on $`x_0`$.

## 4. Testing the structured terms

Expand $`\omega_v(\gcd(c_v,n))=\sum_{d\mid(c_v,n)}\lambda_{v,d}`$ by Möbius inversion, with $`|\lambda_{v,d}|\le\tau(d)`$. For each $`d\mid c_v`$ the resulting term in $`H_v`$ is

```math
\frac{\lambda_{v,d}}d
  \left(\frac d{\ell_v}
  \mathbf1_{\{(w_v/d)x'/P\,\bmod 1
\in (I_v-w_v x_0)/d\,\bmod 1\}}-1\right).
```

For $`d>N`$ use the pointwise absolute majorant before testing against $`\Psi`$, then average in $`x_0`$. The mean of the absolute value of the parenthesis is at most two under this averaging. The cost is thus $`o(1)`$ uniformly in $`v`$ by [the weighted divisor estimate (3)](mixed.md#3-small-divisors-and-positive-errors), which holds also for $`c_v\mid q_v v`$ since $`\log(q_v v)\ll_C J+\log N`$.

For each fixed $`d\le N`$ on the sublist with $`d\mid c_v`$ use [the periodic comparison (5)](../fixed-tests/periodic.md#1-the-comparison) for the forms $`w_v/d`$ over $`G`$. The intervals have densities at least $`1/(2N^{2D})`$, and replacing the normalizing constant by the actual reciprocal density costs $`O(N^{2D}/P)`$ after averaging against the bounded test. Here is the only change for the large covectors. Use [the nonconstant character argument](../fixed-tests/periodic.md#3-the-nonconstant-characters) with the first coordinate nonzero modulo $`P`$. The size bound on the covectors there is used to control the number of labels giving

```math
\xi=m(w_v/d)\bmod P,\qquad 0<|m|\le N^{2D+1+o(1)}
```

for each nonzero frequency $`\xi`$. In our case the first coordinate gives $`m w_{v,1}=d\xi_1`$ in $`G`$. This has at most $`N^{o(1)}`$ possibilities by §2, uniformly in $`d`$. The character descent, block lengths and polynomial substitutions use only the group data, the interval lower bound and $`P`$. Hence we have the same estimate with some uniform power saving $`N^{-c}`$.

Summing the absolute errors costs at most

```math
\sum_{d\le N}\frac{\tau(d)}d
(O(N^{-c})+O(N^{2D}/P))=o(1).
```

The bound for $`d\le N`$ is uniform in $`x_0`$ and the structured test. The error for $`d>N`$ is bounded by an explicit measurable function of $`x_0`$ independent of this test. Thus no measurable choice of replacements is needed. Integrate the bounds and let the tolerance tend to zero to prove (6).
