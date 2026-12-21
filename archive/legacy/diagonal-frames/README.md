# Diagonal frames and finite Lonely Runner tests

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

For speeds on one grid, the same horizontal index can occur in many different tests at a random time. A change of frame makes a finite family of these readings agree in the limit. This converts almost coverage into the ordinary finite Lonely Runner problem on a random subset of the positive integers. We use the computer-assisted small cases as an external input. We also give restrictions on general selections, including ones outside the scope of the frame change.

## 1. Results

Let $`A_N`$ be a set of at most $`N`$ positive integers, with

```math
\lim_{C\to\infty}\limsup_N \frac{|A_N\setminus[1,CN]|}N=0,
  \qquad
\Pr_t(\|jt\|>1/N\text{ for all }j\in A_N)\to0.
```

Here $`t`$ is uniform modulo one. We call this an almost cover on a tight grid. One may multiply all the speeds by any common positive integer, varying with $`N`$.

**Theorem 1.** Impose the [horizontal test assumption](diagonal.md#1-statement). It estimates joint selection patterns on each fixed finite list of multiples against polynomial nilmanifold tests. The permitted approximating functions use real position, the specified congruences and independent polynomial nilmanifold marks. Then $`\liminf |A_N|/N`$ satisfies the strict lower bounds in the table.

| Congruence input permitted in the approximations | Lower bound |
|---|---:|
| None | $`0.912`$ |
| Arbitrary powers of one fixed prime | $`0.801`$ |
| The product of any two fixed distinct primes | $`0.774`$ |

In particular the corresponding bounds hold for lists approximable up to arbitrarily small normalized symmetric difference on each bounded window by finite unions of real intervals within residue classes of the indicated type. There is also [a bound for sets of primes with summable reciprocals](sparse.md#1-a-set-of-primes-with-positive-unit-density). These results do not give the same numerical bounds with unrestricted congruences.

**Theorem 2.** Drop the horizontal test assumption. In any joint limit of the horizontal selection patterns, denote by $`F(x,J)`$ the selection density at real position $`x`$ and original index $`J`$ in the profinite integers. For a positive integer $`D`$ put

```math
F_{q,D}(x)=\mathbb E[F(x,J)\mid\gcd(J,D)=\gcd(q,D)]
```

with Haar probability on $`J`$. Then

```math
\begin{aligned}
  \sum_{q\ge1}\int_{(q-1/2)y}^{(q+1/2)y} F_{q,D}(x)\,dx
  &\ge\frac12 &&(0<y\le1),\\
  \sum_{q\ge1} F_{q,D}(qy)&\ge\frac1{2y} &&(\text{a.e. }0<y<1).
\end{aligned}
```

These hold simultaneously for all $`D`$. In particular the first bound at $`D=y=1`$ forces at least $`(1/2-o(1))N`$ speeds above $`N/2`$. The [transversal test](transversal.md) gives more restrictions conditional on the absence of early multiples and a cutoff for the first selected multiple in terms of the tail of the profile.

## 2. Proof guide

1. [The diagonal argument](diagonal.md) uses [conditional independence on distinct lines](../colored-factors/README.md#2-joint-observations). We change the coefficient law so the readings at $`(m,n)`$ and $`(m,0)`$ approach one another, preserving the entire law on each relevant individual line. An ordinary frame change then compares all the hit tests to one list. For almost every $`0<s<1`$, that random list almost surely covers the time circle up to null sets with threshold $`s`$.
2. The finite input is [Sungkawichai and Trakulthongchai, Theorem 1.3](https://arxiv.org/pdf/2604.23906#page=2), through twelve nonzero speeds. We rely on their computer-assisted result. The checks here do not repeat their verification. It gives the [expected count inequality](diagonal.md#2-diagonal-inequality) with right side $`\min(13,\lfloor1/s\rfloor)`$.
3. [Rational weights](weights.md) turn that inequality into the first two numerical bounds. [Additional congruence inputs](sparse.md) gives the third and handles the infinite prime set.
4. The [transversal calculation](transversal.md) uses only [the law on one or two lines](../grid-lines/pairs.md#1-horizontal-profiles) from the grid observation results. Its [finite divisor specialization](transversal.md#4-restrictions-with-no-central-candidate) proves Theorem 2.

## 3. Checks

Run the following with Python 3.10 or later.

```sh
python3 -IB check_profiles.py
python3 -IB check_transversal.py
```

The [profile checker](check_profiles.py) verifies the rational inequalities including all 45 pairs of small primes. The [transversal checker](check_transversal.py) compares 39,360 finite residue laws with uniform gcd classes and checks 120,000 window estimates, including 43,500 in the positive-only range. The latter tests illustrate two proof steps. The limiting arguments are in the text.
