# A whole interval of multiples with linear total coefficient bounds

[Main results and proof index](README.md)

This improves the length of the coefficient vectors in [Sparse sets of speeds generating long intervals](../period-basis/README.md) for a smaller range of preliminary deletions. That result allows nearly half the speeds to be deleted. Here the allowable fraction is an absolute positive constant and the bounds add up to $`O(N)`$, with a single set of bounds for the entire interval. We prove no asymptotic representation count.

## 1. Passing a spanning hypothesis to a sample

Write $`\mathcal B_N(T)`$ for the signed sums of at most $`N`$ terms of $`T`$ with repetitions. Suppose $`T`$ has normalized maximum $`\max T/\gcd T\le N^A`$ with $`A`$ fixed. Let $`L\ge N`$ and assume the relations on $`T`$ of length at most $`L`$ span its full real kernel. Suppose $`S\subseteq T`$, $`\max T\in S`$, $`|S|\le C\log N`$ and

```math
\mathcal B_N(T)\subseteq
\mathcal B_{\lfloor CN\rfloor}(S)
```

for fixed $`C\ge1`$. Then $`\gcd S=\gcd T=d`$. There exist positive integral caps $`H_s`$ of sum $`O_{A,C}(L)`$ with

```math
d\mid n,\quad |n|\le L\max T
  \quad\Longrightarrow\quad
n=\sum_{s\in S} a_s s,\qquad
a_s\in\mathbb Z,\quad |a_s|\le H_s. \tag{1}
```

The gcd equality follows from the representations of individual speeds. As in [the integral generation lemma](integral.md) take a sum-preserving coordinate replacement map $`P:\mathbb Z^T\to\mathbb Z^S`$, equal to the identity on $`S`$, with $`\|P e_v\|_1\le CN`$. For each relation $`a`$ of length at most $`L`$ on $`T`$, partition its signed terms into at most $`\lceil L/N\rceil`$ blocks of size at most $`N`$. In each block take a representation $`z_j`$ on $`S`$ of each sum of its first $`j`$ terms, with $`\|z_j\|_1\le CN`$ and $`z_0=0`$. If the $`j`$th term is $`\pm v_j`$, then

```math
z_j-z_{j-1}\mp P e_{v_j}
```

is a relation on $`S`$ of length at most $`3CN`$. The sum of the last $`z_j`$ from every block is also a relation, of length at most $`2CL`$. Together these express $`P a`$ as a sum of relations with signs. Since $`P`$ fixes $`\mathbb Z^S`$, it follows that the relations of length at most $`3CL`$ span the full real kernel on $`S`$.

As in the codimension argument in [the integral generation lemma](integral.md), the relations of length at most $`N^{2/3}`$ on $`S`$ already have codimension $`O_A(1)`$ in $`\mathbb R^S`$. Take a basis from these and complete to a basis $`b_1,\ldots,b_{|S|-1}`$ of the real kernel using relations of length at most $`3CL`$. This gives

```math
\sum_i\|b_i\|_1=O_{A,C}(L).
```

Now choose any integer representation $`a`$ on $`S`$ of a target $`n`$ as in (1), possible by the gcd. Its difference from $`(n/\max T)e_{\max T}`$ is in the real kernel. Expand in the basis and subtract the integer parts of these coefficients times the basis vectors from $`a`$. The remaining representation satisfies the common bounds

```math
H_s=1+\lceil L\rceil\mathbf1_{s=\max T}
  +\sum_i |(b_i)_s|.
```

This proves (1).

## 2. The common grid

Take an [almost cover](lines.md) $`V`$ and put $`m_0=\lfloor .51N\rfloor+1`$, $`B`$ the $`m_0`$th smallest speed and $`G`$ the largest integer dividing at least $`m_0`$ speeds. Put $`R=\log\log N`$.

**Theorem.** There are a fixed positive integer $`D_0`$ and constants $`c,C>0`$ giving the following for every sufficiently large $`N`$. After any deletion of at most $`cN`$ speeds from $`V`$, the survivors contain at least $`\lfloor cN/R^2\rfloor`$ pairwise disjoint samples $`S_i`$. For each $`i`$,

```math
|S_i|\le CR^2,\quad
\gcd S_i\mid D_0G,\quad
\gcd S_i\asymp G,\quad
\max S_i\asymp B.
```

There are positive integral bounds $`H_{i,s}`$ with sum at most $`CN`$ on each sample, such that

```math
\gcd S_i\mid n,\quad |n|\le NB
  \quad\Longrightarrow\quad
n=\sum_{s\in S_i}a_s s,\qquad a_s\in\mathbb Z,\quad |a_s|\le H_{i,s}.
```

In particular the entire grid of multiples of $`D_0G`$ in $`[-NB,NB]`$ works simultaneously for all samples and all deletions. A translation by $`\sum_{s\in S_i} H_{i,s}s=O(NB)`$ gives nonnegative representations with doubled caps. Each translated grid contains $`\gg N^2`$ terms since $`B/G\ge2m_0-N\gg N`$. Indeed at least $`2m_0-N`$ of the first $`m_0`$ speeds are multiples of $`G`$.

**Proof.** Use the [improved preliminary deletion theorem](../order-filter/returns.md#2-initial-samples-and-arcs) in the general setting with, say, $`\epsilon=.005`$. Here $`b=1/2+\kappa`$ with $`\kappa>0`$ as in [the improved sampling result](../order-filter/README.md#1-results). By that theorem and [the original sampling proof](../common-sample/applications.md) for any fixed $`\eta>0`$ we have

```math
q=G/\gcd(G,D),\qquad
W=\{v\in V:q\mid v,\ v\le DB\},\qquad
|W|\ge m_0,\quad p_N(W)<\eta
```

for a fixed integer $`D`$. Its normalized maximum is bounded by $`N^A`$ for a single absolute $`A`$ independent of $`\eta`$, for all sufficiently large $`N`$. Indeed $`DB/q\le D^2 B/G`$ and $`B/G\le N^{C_*}`$ by [the fixed height reduction](../fixed-height/README.md). The sublist it supplies has at least $`m_0`$ speeds, so its maximum is at least $`B`$ and its gcd at most $`G`$. Thus take $`A=C_*+1`$. For every $`T\subseteq W`$ with $`|W\setminus T|\le (b-\epsilon)N`$, the improved sampling theorem gives $`S\subseteq T`$ with $`|S|=O(R^2)`$ and $`\mathcal B_N(T)\subseteq\mathcal B_{\lfloor C'N\rfloor}(S)`$, with $`\max T`$ included by adjoining it if necessary.

Choose $`\eta>0`$ sufficiently small and a fixed $`K`$ sufficiently large in terms of $`A`$ so that [Theorem 2 on short relations](lines.md) applies to every sublist $`U\subseteq W`$ with $`|W\setminus U|\le\eta N`$. Indeed $`p_N(U)\le3\eta`$. Ensure also that the resulting set $`T\subseteq U`$ has $`p_N(T)<\epsilon_0`$, where $`\epsilon_0`$ is the threshold in the [common-start corollary](../torus-lines/README.md#the-direction-that-almost-covers). Thus $`|T|\ge m_0`$ and its relations of length at most $`KN`$ generate all of them. In particular $`|W\setminus T|\le N-m_0< (b-\epsilon)N`$. Apply the preceding sampling statement to $`T`$, and then §1 with $`L=KN`$. The resulting $`S`$ has all the required properties. Indeed $`\max T\in[B,DB]`$ and $`q\mid\gcd T\le G`$, so $`\gcd T/q\le D`$ and one may take $`D_0=D!`$.

Begin with the initial deletions, then delete each sample as it is chosen. At each step use the entire remaining part of $`W`$ for $`U`$. If $`c`$ is sufficiently small the number of labels removed, including preliminary deletions, stays at most $`\eta N`$ through $`\lfloor cN/R^2\rfloor`$ steps. This proves the theorem.
