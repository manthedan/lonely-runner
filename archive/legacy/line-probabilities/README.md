# Conditional probabilities of structural hits

**AI-assisted preprint for independent review, 18 December 2026.** [Repository index](../../../README.md)

Separate the speeds into a sparse list and a structural list. The latter can contain arbitrary selections from progressions. In the limiting law the structural count is a sum of indicators, one for each possible rational line. Conditional on a sequence of probabilities, any three indicators are independent. We show that even after weighting each occupied line by a function of its conditional probability, the expected number of ordered pairs on distinct lines is the product of the individual means. The second factorial moment of the sparse count also factors against one such weighted sum.

## 1. Setting

Let $`V=W\sqcup S`$ consist of at most $`N`$ distinct positive integer speeds bounded by a fixed power of $`N`$. Suppose

```math
\begin{aligned}
  E_+(W)&=\#\{(w,x,y,z)\in W^4:w+x=y+z\}=o(N^3),\\
  \#\{(v,w)\in V^2:\max(v,w)/\gcd(v,w)
  <N^{\mu-\eta_N}\}&=o(N^2)
\end{aligned}
```

for some $`\eta_N\to0`$ and $`\mu>b=2.702762943\ldots`$ from [the weighted triple bound](../four-omissions/README.md#1-weighted-triples). We use [its moment applications](../four-branches/README.md#2-applications) throughout.

Use the [progression classes](../rank-cutoff/README.md#2-reduction-and-progression-classes) for $`S`$. Thus $`S`$ is a growing union of disjoint fixed parts on generalized arithmetic progressions of bounded rank and volume $`O(N)`$, with constants allowed to depend on the part. The limiting proportions of finite initial segments increase to the limiting proportion of $`S`$. We have taken subsequences for the presentations, comparisons of bases and finite mergers in that construction. A finite union is also allowed.

At uniform time $`\theta`$ count hits with $`|N(v\theta+n)|\le1`$ for $`n\in\mathbb Z`$. Within each class separately elect the smallest speed at each rational center $`-n/v`$ modulo one and count only the winning hits. Call the total structural count $`T`$. Elect separately in $`W`$ and call its winning count $`X`$. Take a joint limiting law of $`(X,T)`$ with limiting means $`m,t`$, respectively. We use the same letters for limiting counts. Almost coverage is unnecessary. Under almost coverage $`X+T\ge1`$ almost surely in this law.

## 2. The law

**Theorem.** There is a realization of this law with a sequence $`Z=(p_1,p_2,\ldots)`$ in $`[0,1]`$, nonincreasing, and indicators $`B_i`$ satisfying

```math
T=\sum_i B_i,\qquad
\Pr(B_i=1\mid Z)=p_i,\qquad \mathbb E\sum_i p_i=t.
```

Any three distinct indicators are mutually independent given $`Z`$. Writing $`(x)_j`$ for the falling factorial, we have

```math
\mathbb E[X\mid Z,B_i,B_j]=m\quad(i\ne j),\qquad
\mathbb E[(X)_2\mid Z]=m^2. \tag{1}
```

For bounded Borel $`f,g`$ on $`[0,1]`$ put

```math
\rho(f)=\mathbb E\sum_i p_i f(p_i).
```

The following weighted identities hold.

```math
\begin{aligned}
  \mathbb E\sum_{i\ne j} B_i B_j f(p_i)g(p_j)
  &=\mathbb E\sum_{i\ne j}p_i p_j f(p_i)g(p_j)
    =\rho(f)\rho(g),\\
  \mathbb E\left[(X)_2\sum_i B_i f(p_i)\right]&=m^2\rho(f).
\end{aligned} \tag{2}
```

The second line of (2) averages over marked lines. It does not assert a conditional second moment given $`Z,B_i`$.

## 3. Consequences

Write

```math
L=\sum_i p_i,\qquad D=\sum_i p_i^2,\qquad E=\sum_i p_i^3.
```

These are finite almost surely. Conditional on $`Z`$ the first three factorial moments of $`T`$ are

```math
L,\qquad L^2-D,\qquad L^3-3LD+2E.
```

They follow by summing the conditional products on distinct indices. In particular

```math
\mathbb E[T\mid Z]=L,\qquad
\mathbb E[X(T)_j\mid Z]=m\mathbb E[(T)_j\mid Z]\quad(j=1,2).
```

Using $`f=g=1`$ and then $`f=1`$, $`g(p)=p`$ in (2) gives

```math
\operatorname{Var}(L)=\mathbb E D,\qquad
\mathbb E[(L-t)D-E]=0. \tag{3}
```

In particular $`\mathbb E L^2=t^2+\mathbb E D\le t^2+t`$. The identities need no integrability of $`(T)_3`$ or of $`L^3`$.

## 4. Proof map

* [A finite collection of classes](finite.md) proves (1)–(2) after any fixed finite merger. At any candidate column the probability of a hit somewhere on its line can be read from horizontal tests, error intervals and divisibility of the vertical integer. The latter tests can be included in a sparse pair formula by changing the time variable.
* [Exhaustion](limit.md) sorts the lines by probability and shows that no mass escapes down the sequence. This avoids choosing compatible observation systems in the different mergers.

## 5. Exact checks

Run the [finite examples](check_lines.py) with Python 3.10 or later and assertions enabled.

```sh
python3 -IB check_lines.py
```

The script checks 2,635 probabilities on lines with correlated choices of multiples, 10,452 intervals under time dilation and 100 conditional products in a probability model. That model satisfies the weighted identities while the sparse second factorial moment can vary on conditioning on the probabilities and one occupied line. This illustrates the distinction between the two assertions. It is an abstract example without a speed realization. The proof is independent of all these checks.
