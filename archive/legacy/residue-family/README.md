# Residue classes alongside a family of multiples

**AI-assisted preprint for independent review, 17 December 2026.** [Repository index](../../../README.md)

Suppose an almost cover has more than half of $`N`$ speeds in the three residue classes $`0,r,-r`$ modulo a large prime, with a fixed positive margin. If $`r`$ is nonzero modulo that prime, the multiples of the prime alone must still almost cover. The prime can be as small as $`N^{1+\xi}`$ for any fixed $`\xi>0`$. No bound on the speeds, residue multiplicities or size of any progression is needed.

The theorem below allows several residues, their bounded integer combinations and division by bounded integers in congruences. We also treat composite moduli and simultaneous divisibility.

## 1. Statement

Take sets $`V=V_N`$ of at most $`N`$ distinct positive integers. Assume that for uniform time $`t`$ modulo one,

```math
p_N(V)=\Pr(\|vt\|>1/N\text{ for all }v\in V)\longrightarrow0,
```

where $`\|\cdot\|`$ denotes distance to the nearest integer. Keep the original $`N`$ on all sublists. Write

```math
L=\log N,\qquad \lambda=\log L,\qquad
R_N=\exp(A\sqrt{L\lambda}),\qquad P=L e^{-\sqrt{\lambda}}/\lambda^3,
```

where $`A`$ is a sufficiently large absolute constant. Use the prescribed [small-prime relaxation](../fixed-height/README.md)

```math
M_N=\prod_{p<P}p^{\lfloor 2\lambda^3/\log p\rfloor},
  \qquad \log M_N\le 2L e^{-\sqrt\lambda}
```

with the product over primes.

Fix $`\epsilon>0`$ and a positive integer $`J`$. For a family $`\mathcal G`$ of positive integers $`g`$, choose for each $`g`$ a finite nonempty vector $`\mathbf r=\mathbf r_g`$ of integers. Its length may vary with $`g`$ and $`N`$. For this modulus put

```math
d_v=g/\gcd(g,v),\qquad
h(v)=\min\{\max(|a|,|\mathbf b|_\infty):
av\equiv\mathbf b\cdot\mathbf r\bmod g,\ a\ne0,\ \mathbf b\ne0\}
```

using integral coefficients and the maximum absolute coordinate norm.

**Theorem.** Suppose for every $`g\in\mathcal G`$ that

```math
\#\{v\in V\setminus g\mathbb Z:h(v)>J\}
  \le(1/2-\epsilon)N. \tag{1}
```

For an integer $`G`$ write the nonvanishing condition as

```math
\mathbf b\cdot\mathbf r\not\equiv0\bmod G
  \quad\text{for every }0<|\mathbf b|_\infty\le NR_N.
\tag{2}
```

In each of the following cases the family is finite for large $`N`$. Write $`Q=\operatorname{lcm}_{g\in\mathcal G}g`$.

* **Exact divisibility.** Assume (2) at $`G=g`$ and $`d_v>R_N`$ for every $`v\in V\setminus g\mathbb Z`$, for every $`g\in\mathcal G`$. Then

```math
p_N(V\cap Q\mathbb Z)\longrightarrow0.
```

* **Arbitrary remaining orders.** Assume (2) at $`G=g/\gcd(g,M_N)`$ for every $`g\in\mathcal G`$. Then

```math
p_N\big(V\cap (Q/\gcd(Q,M_N))\mathbb Z\big)
  \longrightarrow0.
```

A common set of $`o(N)`$ labels may be ignored in all the hypotheses on labels.

In particular if all prime factors of $`g`$ are at least $`P`$, one may use the second case with $`G=g`$ to obtain exact divisibility with no further condition on the orders. With one residue $`r`$, (2) at $`G=g`$ just means $`g/\gcd(g,r)>NR_N`$. For $`J=1`$ the allowed nonzero classes in (1) are $`r`$ and $`-r`$ in that example.

A consequence in the other direction is a bound on concentration. Suppose $`g`$ has no prime factor below $`P`$ and at most $`0.51N`$ speeds are multiples of $`g`$. For **every** vector satisfying (2) at $`G=g`$, at least $`(1/2-o(1))N`$ speeds lie outside both the multiples and the classes $`h(v)\le J`$. This uses the fact that a sublist still almost covering eventually has more than $`0.51N`$ speeds by [the common-start bound](../torus-lines/README.md#the-direction-that-almost-covers).

## 2. Proof map

1. [Multiplicities of integer products](products.md) bounds a moment just above two, then handles sparse restrictions on the integer multipliers.
2. [Testing an outside union](projection.md) proves an upper first moment estimate on the times detected by a function of $`gt`$ and $`\mathbf r t`$. Relations between one outside label and the chosen residues determine the visible harmonics. Short relations require merging intervals at common rational centers and a sieve on the remaining denominators.
3. [Retaining the multiples](transfer.md) moves the labels of bounded relation height to integral linear forms on a torus. Only boundedly many independent coefficient vectors can occur after polynomial normalization. The [direction theorem](../torus-lines/README.md) then leaves just the multiples.
4. [Simultaneous divisibility](simultaneous.md) proves both conclusions. The case of arbitrary remaining orders uses the prescribed small-prime loss to control a sum over distinct orders.

The argument does not prove the Lonely Runner conjecture. It gives a sufficient condition for transferring almost coverage to a sublist.

## 3. Exact finite checks

Run with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_residues.py
```

[The script](check_residues.py) checks restricted product moments, solution sets of different ranks, 239,200 pairs of Fourier frequencies, 287,117 lifts of rational centers and 88,620 comparisons of projected fibers with the original union. It also tests the binomial estimates, coordinate projection, line counts and successive least common multiples. These examples illustrate the calculations. The limiting estimates rely on the proofs.
