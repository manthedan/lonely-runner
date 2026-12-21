# Gcd masks on arbitrary cyclic groups

[Main results and proof index](README.md)

Let $`v`$ be any positive integer. The Gowers norms on $`\mathbb Z/v\mathbb Z`$ are defined by the same cube averages as [in the mixing proof](mixing.md#2-approximation-of-the-bounded-factors), also when $`v`$ is composite. We will approximate a numerator mask on an arbitrarily large grid by one of bounded period. Two elementary facts give the approximation we need.

## 1. A uniform estimate by prime factors

Let $`a(j)=A(\gcd(j,v))`$, $`|A|\le1`$. Given a positive integer $`H`$, put

```math
L_H=\operatorname{lcm}(1,\ldots,H),\qquad
l=\gcd(v,L_H),\qquad
a_H(j)=\mathbb E_{u\bmod v:\ u\equiv j\bmod l}a(u).
```

For every fixed $`s\ge2`$,

```math
\sup_{v,A}\|a-a_H\|_{U^s(\mathbb Z/v\mathbb Z)}
  \longrightarrow0\quad(H\to\infty). \tag{1}
```

To prove this, take the $`2^s`$ cube vertices $`j_\omega=x+\omega\cdot h`$ for uniform $`x,h\bmod v`$. Each vertex is uniform and any two different vertices are independent, since one digit of $`\omega`$ differs by a unit from the corresponding digit of the other vertex. For each prime power $`p^e\Vert v`$ consider the vector of valuations of the vertices truncated at $`e`$. By the Chinese remainder theorem these vectors are independent over primes.

For $`p>H`$ replace the vector by independent copies of its single-vertex law. For both laws the probability that two or more entries are positive is $`O_s(p^{-2})`$ by pair independence. The probabilities for each specified nonzero value at a single vertex agree before imposing zeros elsewhere. Summing the errors in imposing these zeros costs $`O_s(p^{-2})`$ by the same pair bound, and the all-zero probability is then fixed up to this error. Thus the change in total variation summed over these primes is $`O_s(1/H)`$.

For $`p\le H`$ use the truncation $`b=\min(e,\lfloor\log H/\log p\rfloor)`$. Replacing each valuation by its truncation at $`b`$ changes any entry with probability at most

```math
2^s\sum_{p\le H}p^{-1-\lfloor\log H/\log p\rfloor}
  =O_s(H^{-1/2}).
```

Indeed the primes up to $`\sqrt H`$ each contribute at most $`1/H`$ and the larger ones at most $`1/p^2`$. Use the same truncation in defining a modified mask $`\tilde a`$ and write $`\tilde a_H`$ for its conditional expectation. Then $`\|a-\tilde a\|_1+\|a_H-\tilde a_H\|_1=O(H^{-1/2})`$. Consequently replacing $`a-a_H`$ by $`\tilde a-\tilde a_H`$ in the defining cube average costs $`O_s(H^{-1/2})`$ by telescoping.

Condition now on all the small prime residues and use the independent large-prime laws just constructed. The modified masks at different vertices are conditionally independent, with respective means $`\tilde a_H(j_\omega)`$. Thus the centered product has expectation zero. The two errors prove (1), with the $`2^s`$th power bounded by $`O_s(H^{-1/2})`$.

The same result holds when $`a`$ is an arbitrary bounded function of a fixed number of gcds $`\gcd(j-c_i,v)`$ with arbitrary translates. At each prime retain the full vector of valuations at a single vertex. Replace these vectors by independent copies across vertices for large primes. A vertex has any positive entry with probability $`O(1/p)`$, still with pair independence across vertices, and the small-prime truncation estimate only gains a fixed factor.

## 2. Testing by a polynomial orbit

For fixed nilsequence complexity bounds as [in the inputs](inputs.md#1-one-integer-variable),

```math
\lim_{H\to\infty}\limsup_{v\to\infty}
  \sup_{\Psi,a}
  \left|\frac1v\sum_{j=0}^{v-1}(a(j)-a_H(j))\Psi(j)\right|=0. \tag{2}
```

The product in this formula need not be periodic in $`j`$. We give the direct cube argument to track the uniformity in $`v`$ and the sequence.

Take $`s=d+1\ge2`$ where $`d`$ bounds the filtration degree. For the bounded complexity in question there are only finitely many relevant coordinate group laws, lattices and filtrations. Indeed the structure constants have bounded rational height, the dimensions and weights are bounded, and the ordered coordinates specify the lattice exactly. The exponential coordinate formula for the simply connected nilpotent group gives the law from these constants.

For one such space consider all configurations $`(g_\omega\Gamma)_{\omega\in\{0,1\}^s}`$ lifted to $`G`$ for which each Mal'cev coordinate of weight $`i`$ is a polynomial of degree at most $`i`$ on the Boolean cube. This includes $`(g(x+\omega\cdot h)\Gamma)_\omega`$ for all integer $`x,h`$ by GT Lemma 6.7. The family of lifted configurations is closed under pointwise multiplication and inversion. Indeed in a coordinate of weight $`i`$ these operations are polynomials of weighted degree at most $`i`$. This follows also by extending multilinear representatives to $`\mathbb Z^s`$, using GT Lemma 6.7 and closure of polynomial maps under group operations.

The family of coset configurations is compact. In the lift, take coordinates in order and write each as a multilinear polynomial in the digits of $`\omega`$. Right multiply by $`\exp(p(\omega)X_j)`$ for the current coordinate $`j`$ with $`p`$ an integer-coefficient polynomial of the allowed degree. This adds $`p`$ to that coordinate, leaves earlier ones unchanged and preserves all cosets. We can therefore reduce every coefficient into $`[0,1]`$, giving a compact parametrization.

The nonzero vertices determine the zero vertex. For two lifts agreeing modulo $`\Gamma`$ at nonzero vertices, take their pointwise quotient in the order giving an element of $`\Gamma`$ there. Each coordinate of that quotient has degree at most $`d<s`$, so its alternating sum over the entire cube vanishes. Its zero value is thus integral as well. This proves uniqueness, hence continuous dependence on the nonzero vertices by compactness.

It follows that for every $`\epsilon>0`$ we may approximate $`\Psi(x)`$, uniformly in integer $`x,h`$, by a bounded sum of products

```math
\sum_\nu c_\nu
\prod_{\omega\ne0}F_{\omega,\nu}
(g(x+\omega\cdot h)\Gamma) \tag{3}
```

with error at most $`\epsilon`$ and $`|F_{\omega,\nu}|\le1`$. Indeed the function of the nonzero vertices just described is continuous on a compact subset of their product. The algebra of products of continuous functions separates points and is closed under conjugation, so apply Stone–Weierstrass and normalize the factors. The sum $`\sum_\nu |c_\nu|`$ may be bounded in terms of $`\epsilon`$ and the complexity alone, by taking a finite uniform net for the possible original Lipschitz functions on each compact space.

Write $`f=a-a_H`$. Average first over $`0\le x<v`$ and $`0\le h_i<\lfloor\eta v\rfloor`$, for a small fixed $`\eta>0`$. Use (3), then change each $`x+\omega\cdot h`$ to its representative in $`[0,v)`$ modulo $`v`$. This second change costs $`O_s(\eta\sum_\nu|c_\nu|)`$ for all large $`v`$, since it only affects $`x\ge v-s\eta v`$. Now each product is on $`\mathbb Z/v\mathbb Z`$. Extend the $`h_i`$ averages to that group using interval indicators and a normalization at most $`(2/\eta)^s`$.

For each $`\omega\ne0`$ place its factor in any class $`i`$ with $`\omega_i=1`$. Place each $`h_j`$ indicator in any class $`i\ne j`$. Every factor in class $`i`$ is invariant under the shift $`(x,h_i)\mapsto(x+u,h_i-u)`$. With the same Cauchy–Schwarz argument as [in the mixing proof](mixing.md#2-approximation-of-the-bounded-factors), eliminating the $`s`$ classes one at a time, the normalized full-group average before the factor $`(2/\eta)^s`$ is bounded by $`\|f\|_{U^s}`$. First choose $`\epsilon`$, then $`\eta`$ and finally $`H`$ by (1). This proves (2), also for the translated masks of §1.
