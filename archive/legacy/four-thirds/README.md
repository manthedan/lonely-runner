# Nearly cubic energy below the four-thirds height exponent

**AI-assisted research preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Take at most $`N`$ distinct positive integer speeds $`V`$, all starting at zero. Write

```math
p_N(V)=\Pr_{t\in\mathbb R/\mathbb Z}
(\|vt\|>1/N\text{ for all }v\in V),\qquad
E(V)=\#\{(a,b,c,d)\in V^4:a+b=c+d\},
```

using uniform time and distance to the nearest integer. The second quantity counts repeated pair sums with multiplicity, including the trivial solutions.

**Theorem.** For fixed $`0<\alpha<1/3`$ and $`\kappa>0`$ there are $`\delta>0`$ and $`P_0`$ such that

```math
P_0\le P\le N^\alpha,\qquad V\subset[1,NP],\qquad
p_N(V)<\delta\qquad\Longrightarrow\qquad E(V)>N^3P^{-\kappa}.
```

In particular, for every fixed $`0<\beta<1/3`$,

```math
\max V/\gcd V\le N^{4/3-\beta},\qquad p_N(V)\to0
  \quad\Longrightarrow\quad E(V)=N^{3-o(1)}.
```

Indeed divide by the common factor, which preserves both quantities, and take $`P=N^{1/3-\beta}`$. Use every fixed $`\kappa>0`$ and the upper bound $`E(V)\le N^3`$.

Thus almost coverage in this range forces nearly the largest possible **exponent** of additive energy. The theorem leaves open a constant lower bound on $`E(V)/N^3`$, the height endpoint, unrestricted speeds and the Lonely Runner Conjecture.

## 1. A moment for the contrary regime

We may decrease $`\kappa`$ to lie in $`(0,1)`$. Choose $`0<\xi<1/10`$ with $`3+\xi\le1/\alpha`$. We prove that if

```math
P\to\infty,\qquad N\ge P^{3+\xi},\qquad V\subset[1,NP],
  \qquad E(V)\le N^3P^{-\kappa},
```

then one can delete $`o(N)`$ labels so that for **every** sublist $`V'`$ of the remaining list, the expected number of ordered triples of hits at three distinct centers equals

```math
(2|V'|/N)^3+o(1). \tag{1}
```

A hit is $`(v,m)`$ with $`v\in V'`$, $`m\in\mathbb Z`$, $`|vt-m|\le1/N`$ and center $`m/v`$ modulo one. Count the hits before merging. The error is uniform over the sublists. As in [the determinant reduction and displacement argument](../energy-height/README.md#1-the-moment-to-be-proved), (1) precludes almost coverage. Failure of the theorem would give a sequence with these hypotheses and $`p_N(V)\to0`$, by taking $`P_0\to\infty`$ and $`\delta\downarrow0`$.

## 2. What changes in the proof

The [nine-sevenths proof](../below-four/README.md) uses $`N\ge P^{7/2+\xi}`$. We keep its reduction of (1) to trigonometric sums. Two different kinds of overlap become more serious as $`N`$ decreases for a given $`P`$.

* A path in an incidence graph assigns a rational approximation to each endpoint. Different paths can make different assignments to the same small interval of angles. [Weighting the assignments](families.md) bounds the total weight lost by keeping one rational per interval. This uses a product of the weights of two conflicting assignments. Counting only the number of rational choices would lose too much.

* Even for a consistent assignment, nearby frequencies can give a poor bound on a squared norm summed over moduli. In [the finite estimates](finite.md) we first bound their cost in absolute integral on the selected angular sets. We can then remove them in the angular estimates, including the application of the [Weyl bound of Petrow and Young](https://arxiv.org/pdf/1908.10346#page=1). We keep the original density in the physical estimate.

A further step ties the two estimates together. We [test a positive majorant made from the original labels](raw.md) with a factored trigonometric polynomial. We choose the short factor coprime to the modulus. After dividing out a common divisor in the long factor, we can use physical path counts to bound that divisor, remove nearby frequencies again on the quotient, then use angular path counts on each factor separately. The resulting [exponent inequalities](exponents.md) are incompatible.

## 3. Assembly of the moment

We specify the substitutions into [the earlier assembly, §§2–4](../below-four/README.md#2-common-arcs-for-the-central-terms) to check all uses of its height restriction. Use its deletion, roles, notation, sums $`B`$ and common arcs. Take

```math
0<\epsilon<\min(10^{-4},\xi/200),\qquad
0<\eta<\min(\kappa/2000,\epsilon/20).
```

The common arcs are disjoint since $`2H^3P^{2\epsilon}<N`$ eventually, where $`P^{\kappa/8}\le H\le P`$. Define $`Z,R`$ there as before. In a role of height $`Nh`$ put $`Y=Nh`$, $`M=H/Q`$ and $`U=\max(1,YM\|\theta-a/q\|)`$ at $`a/q`$. Use the same eligibility condition $`qU\le hH^2P^\epsilon/Q^3`$.

The mixed bound (3) in the earlier assembly follows from [the first two finite estimates](finite.md#1-low-bands-and-mixed-squares). For the cubic bound (4) there we use the same split.

1. If some eligible fraction has $`q^2 U\le YP^{-4\epsilon}`$, it must agree with any common center at this angle. Indeed the spacing check still gives

```math
\frac{HP^\epsilon}{N}
  \left(\sqrt{Nh}P^{-2\epsilon}+H^2P^\epsilon\right)
  \le P^{-\epsilon-\xi/2}+P^{2\epsilon-\xi}.
```

Apply the low-band bound and the unchanged square calculation (6) there. Outside the common arcs any such eligible fraction has $`q>H^2P^\epsilon`$, so the local central term is $`\lesssim H^{-1}P^{-\epsilon}`$, enough against the square estimate.
2. Otherwise, if the cubic integral of $`B`$ failed to save a fixed power relative to the role mass, apply [the weighted extraction](families.md#1-extraction) with $`c=1-\xi/2`$ and its positive margin equal to $`\xi/2`$. Indeed $`4-c+\xi/2=3+\xi`$. It produces a band, a multiplier restriction and denominators satisfying one of the two sums in [the third finite estimate](finite.md#2-the-two-denominator-bounds), at the original level. The conclusion of that estimate contradicts the extracted angular measure.

In the second region a common center satisfying eligibility and with $`Z\ne0`$ has

```math
|Z|\lesssim h/q\ll\sqrt{hH^\eta P^{4\epsilon}/N}
  \le P^{-1-\xi/4}.
```

This still saves a power against the square estimate $`\lesssim H^{1+\eta}\mu`$, where $`\mu`$ is the role mass in the earlier assembly. The ineligible common centers have unchanged cubic cost $`\lesssim\mu H^{2\eta}P^{-\epsilon}`$. The one-direction spacing test there holds since $`Qq\le H^3P^\epsilon`$ both on common arcs and for eligible fractions.

These are the required mixed and cubic bounds. The treatment of two central factors, the principal interval and the summation of the savings in [the earlier conclusion](../below-four/README.md#4-conclusion-and-checks) now give (1). This proves the theorem.

## 4. Checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_families.py
python3 -IB check_raw.py
python3 -IB check_exponents.py
```

The [family checks](check_families.py) exercise the path lengths, exponent gaps and weighted choice among conflicting assignments. The [quotient checks](check_raw.py) test the reduction of the positive operator at small moduli. The [exponent checks](check_exponents.py) verify exact rational linear certificates for seven comparisons in the last chapter. These are checks on individual steps. The asymptotic result depends on the proofs above.

OpenAI Codex and collaborating AI agents developed the argument and checks under human direction. The project [license](../../../LICENSE) covers code and excludes the written mathematics.
