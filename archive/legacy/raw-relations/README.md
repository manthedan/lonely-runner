# A raw count for three short harmonics above quadratic height

**AI-assisted research preprint for independent review, 19 December 2026.** [Repository index](../../../README.md)

For comparable positive integer speeds above quadratic height and with small pairwise gcds, we bound the number of coincidences

```math
a x+b y+c z=0.
```

At coefficient height $`H\le N`$ the bound is $`N^{2+o(1)} H`$. It counts **all** harmonics, including the multiples of primitive relations, with no weight, degree, energy or coverage hypothesis.

We also give a power saving when one specified coefficient is smooth, under additional arithmetic and energy assumptions. In this setting the [earlier smooth estimate](../smooth-slopes/README.md) required two smooth coefficients.

## 1. Statements

Use a list $`V`$ of at most $`N`$ distinct positive integers. Write $`[t]`$ for a uniform limit of $`\log_N|t|`$ and call an upper bound $`N^{o(1)}`$ subpower. Suppose

```math
[v]=\mu>2,\qquad
(v,w)\le N^{o(1)}\quad(v\ne w\in V), \tag{1}
```

where the exponent $`\mu`$ is finite and parentheses denote gcd. A common factor may first be divided out.

Use ordered **records**

```math
(x,y,z,a,b,c),\qquad
x,y,z\in V\ \text{distinct},\quad
a,b,c\in\mathbb Z\setminus\{0\},\quad
ax+by+cz=0. \tag{2}
```

Their height is $`H=\max(|a|,|b|,|c|)`$. Both signs are counted.

**Theorem 1.** Under (1), for $`1\le L\le N^{1+o(1)}`$,

```math
\#\{\text{records}:H\le L\}
  \le N^{2+o(1)} L. \tag{3}
```

The exponent is sharp even at any prescribed $`\mu>2`$. See the [example](consequences.md#1-the-scale-of-the-count).

For a list as above set

```math
E(V)=\#\{(x,y,z,t)\in V^4:x+y=z+t\},\qquad
A=(\mu-1)/2.
```

Write $`P^+(a)`$ for the largest prime factor of $`|a|`$, with $`P^+(\pm1)=1`$.

**Theorem 2.** In addition to (1) assume $`\mu>5/2`$ and $`E(V)\le N^{3-\kappa}`$ for some fixed $`\kappa>0`$. For every fixed $`\epsilon>0`$ and $`1\le L\le N^{1+o(1)}`$ we have

```math
\#\{\text{records}:H\le L,\
\min_{u\in\{a,b,c\}}P^+(u)\le N^{A-\epsilon}\}
  \le N^{2-\delta}L \tag{4}
```

for some $`\delta>0`$ along the sequence. If $`\mu>3`$ there is such a saving for all records.

In fact in (4) we can test the prime factors of the three **primitive** coefficients, after removing the gcd of all three. We may also count records failing $`\min(|a|,|b|,|c|)>H N^{-\epsilon}`$ on the left. When $`L\asymp N`$ these are power savings compared with $`N^3`$.

## 2. Proof

1. [Equal multiplicities](rows.md) uses a family maximizing the excess over (3), with minimal coefficient height exponent among maximizers. Pairing completions with the same opposite coefficient transfers the multiplicities after a change of positions. All three coefficient sizes and all three multiplicity exponents must agree.
2. [Pairing at a divisor](divisor.md) costs a second moment of smaller harmonic records. The extremal choice saves a power against the maximal excess. This rules out divisors in a whole interval. In particular, apart from a subpower cofactor, each reduced multiplier has no small prime factors.

3. [A forced prime](forced.md) puts one small prime into the new multiplier, at the same extremal count and height. This contradiction proves Theorem 1.
4. [The smooth estimate](smooth.md) uses the one-cap result on [prime factors](../prime-floor/README.md) for small multiplicities. With large multiplicities it suffices to create two copies of the same smooth coefficient by the first pairing.
5. [Sharpness and a Fourier application](consequences.md) gives the example and an interpretation in terms of the trigonometric sums associated to the individual speeds.

Run the [finite checks](checks.md) with Python 3.10 or later and assertions enabled. The limiting arguments require separate verification. Neither result here bounds the miss probability for unrestricted lists.

OpenAI Codex and collaborating AI agents developed these arguments and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
