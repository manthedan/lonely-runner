# Removal with a sieve and open linear constraints

[Main results and proof index](README.md)

## 1. Statement

Let $`D`$ be a fixed bounded nonempty open convex set in $`\mathbb R^d`$. Let $`L_i:\mathbb Z^d\to\mathbb Z^{r_i}`$, $`1\le i\le k`$, be fixed integral linear maps of ranks $`1\le r_i\le d`$ with $`k\ge1`$. At scale $`N`$ allow arbitrary masks $`B_{i,N}\subseteq\mathbb Z^{r_i}`$. A point $`x`$ passes the masks if $`L_i x\in B_{i,N}`$ for all $`i`$.

For each prime $`p`$ forbid a set $`E_p\subseteq(\mathbb Z/p\mathbb Z)^d`$. A point passes the sieve if it avoids all these sets modulo their primes. Assume

```math
\sum_p\frac{|E_p|}{p^d}<\infty,\qquad
  \lim_{P\to\infty}\limsup_{N\to\infty}
  \frac{\#\{x\in[-RN,RN]^d\cap\mathbb Z^d:
x\bmod p\in E_p\text{ for some }p>P\}}{N^d}=0 \tag{1}
```

for every fixed $`R>0`$ in the second condition.

**Proposition.** Fix $`K<\infty`$. Suppose there is a probability measure $`\mu_N`$ on integer points $`x`$ with $`x/N\in\overline D`$ passing the masks and sieve, such that

```math
\max_b\mu_N\{x:L_i x=b\}\le K N^{-r_i}
  \quad(1\le i\le k). \tag{2}
```

For some $`c>0`$ depending only on the fixed data, and all sufficiently large such $`N`$, at least $`cN^d`$ integer points passing the masks and sieve satisfy

```math
x/N\in D,\qquad \operatorname{dist}(x/N,D^c)\ge c.
```

For Theorem 2 take $`d=2`$, $`E_p=\{0\}`$ and the uniform measure on the given family. Then (2) holds with $`K=1/\delta`$. In (1) the origin costs one point and for other vectors only $`p\le RN`$ need be counted. The contribution per prime is $`O_R(N^2/p^2)`$, proving the assumption.

## 2. Integer parameters

Take an integral matrix $`A_i`$ whose $`d-r_i`$ columns are a basis of the rational kernel of $`L_i`$ over $`\mathbb Q`$, clearing denominators. It is injective on its parameter space, which may be zero dimensional. Introduce independent uniform integer vectors

```math
y_i\in[-N,N]^{d-r_i},\qquad
y_*\in[-N,N]^d,\qquad y_0\in[-RN,RN]^d.
```

Fix a sufficiently large integer $`R`$ as specified below. The output point is

```math
x=y_0+y_*+\sum_{i=1}^k A_i y_i. \tag{3}
```

Call this law of the parameters the product law. Each mask bit

```math
F_i=1_{\{L_i x\in B_{i,N}\}}
```

depends only on the face omitting $`y_i`$. Each output point has probability $`O(N^{-d})`$ by independence of $`y_0`$. All outputs lie in a fixed multiple of $`[-N,N]^d`$.

Also use a second law, the input law. Draw $`x`$ from $`\mu_N`$, draw all parameters except $`y_0`$ independently as above and independently of $`x`$, then solve (3) for $`y_0`$. Boundedness of $`D`$ and the fixed matrices allow one integer $`R`$ such that every resulting $`y_0`$ is in its box.

On each face omitting $`y_i`$ the input law is dominated by a constant $`K'`$ times the product law. Indeed fix all variables except $`y_i,y_0`$. For a prescribed $`y_0`$, (3) now fixes $`L_i x`$. For each possible $`x`$ at most one choice of $`y_i`$ gives that $`y_0`$. By (2) the conditional probability is at most

```math
K N^{-r_i}(2N+1)^{-(d-r_i)}=O(N^{-d}).
```

This proves the assertion even for a zero dimensional parameter. The individual law of every vertex is also dominated, since $`y_i`$ itself has its original law and the other two vertices occur in each tested face. The extra vector $`y_*`$ ensures this also when the input lies in a thin slice of the output box.

## 3. The limiting product space

Suppose the proposition fails. Take $`N`$ tending to infinity along examples with the number of passing points at distance at least $`\epsilon_N`$ inside $`D`$ after scaling equal to $`o(N^d)`$, where $`\epsilon_N\to0`$. This follows by taking both the proposed distance and the proposed count coefficient to zero.

Apply [the face lemma](faces.md) to the product law and tests $`F_i`$. At each vertex keep as marks the dyadic cells of every coordinate of $`y_j/N`$ in its fixed box, and the residues of $`y_j`$ at every prime. Use half-open partitions with the final endpoint included. At the limit these give independent continuous uniform coordinates in the boxes, independent of all the residue vectors which themselves are independent uniform at each vertex and prime. This follows by counting each fixed progression in a fixed interval and the Chinese remainder theorem. Zero dimensional vertices have no such data.

In the lemma's representation put $`Z`$ equal to (3) evaluated on the continuous marks. Put $`Z_p`$ equal to (3) evaluated on the residue marks modulo $`p`$. The latter is uniform by the coefficient of $`y_0`$. In this product space

```math
\Pr(F_1=\cdots=F_k=1,\ Z\in D,\ Z_p\notin E_p\text{ for all }p)
  =0. \tag{4}
```

To see this, restrict the continuous marks first to a finite union of dyadic boxes whose closures map into $`D`$. Those outputs have a fixed positive distance from the complement. For a finite prime cutoff the probability converges from the product law on the finite spaces. On those spaces the count assumption and the point probability bound from §2 give $`o(1)`$ for passage of all primes, with the error from testing only primes up to $`P`$ bounded by a constant times the normalized tail count in (1). Let $`P`$ tend to infinity and then exhaust the event $`Z\in D`$ by the boxes. This proves (4).

## 4. Real positions within a cell

For $`m\ge1`$ partition each scaled coordinate into $`2^m`$ equal subintervals of its own range, each independent face variable $`U_S`$ from the face lemma into $`2^m`$ equal intervals, and specify all residues up to the $`m`$th prime. The resulting full cells have positive probability and the coordinates within them retain their independent conditional laws.

Choose $`\tau>0`$ so small that for all large $`N`$ at any fixed level $`m`$, the input law has probability at least $`3/4`$ to place every scaled real coordinate at distance at least $`\tau 2^{-m}`$ from its own subinterval endpoints. Indeed by the vertex domination the excluded probability is $`O(\tau)+o_{N\to\infty}(1)`$ at each fixed $`m`$, uniformly in $`m`$ for the coefficient of $`\tau`$. Call these locations central.

There is $`\kappa>0`$ independent of $`m`$ with the following property. If the real subintervals of a full cell contain a central input location, then

```math
\Pr(Z\in D\mid\text{cell})\ge\kappa. \tag{5}
```

In fact let $`z\in\overline D`$ be its scaled output and fix a ball $`B(z_0,b)\subset D`$. Changing just the continuous $`y_0/N`$ location by $`\lambda(z_0-z)`$ with $`\lambda=c_0 2^{-m}`$ for fixed small $`c_0>0`$ moves each coordinate less than $`\tau 2^{-m}/2`$. Around the new output $`(1-\lambda)z+\lambda z_0`$ the ball of radius $`\lambda b`$ is contained in $`D`$ by convexity, also for $`z`$ on the boundary by approximation from inside. A box of radius $`c_1 2^{-m}`$ in every parameter coordinate around the shifted tuple therefore stays in the given cell and maps inside $`D`$ for some fixed $`c_1>0`$. It occupies a fixed positive fraction of the continuous cell. This proves (5).

## 5. Simultaneous passage

On the face omitting $`y_i`$, retain just the cell data visible on that face, including the $`U_S`$ for all its nonempty subfaces and itself. Call a face cell good for $`i`$ if the conditional probability of $`F_i=1`$ there exceeds $`1-\kappa/(4k)`$. In the limiting product space

```math
\Pr(F_i=1,\ \text{face cell not good for }i)
  \longrightarrow0\quad(m\to\infty).
```

Indeed these increasing finite partitions generate all the independent variables used by the test, so the conditional probabilities converge in $`L^1`$ to the bit itself. Also the conditional probability of this bit given a **full** cell equals its conditional probability given the visible cell by independence.

Fix $`m`$ large enough that the sum of the displayed errors over all masks is less than $`1/(8K')`$ and that $`\sum_{p>p_m}|E_p|/p^d<1/2`$, where $`p_m`$ is the $`m`$th prime. Apply recovery in the face lemma, with total additional error below $`1/(8K')`$ for these events and the fixed partitions. Under the finite product law with the auxiliary randomness, the sum of probabilities of a passed mask in a bad face cell is then less than $`1/(4K')`$ for large $`N`$. The assignments of cells in each event depend only on that face and the independent auxiliary randomness. Thus by §2 the sum is less than $`1/4`$ under the input law with the same auxiliary randomness. All masks pass there.

Consequently some input tuple with assigned cells is central and has all face cells good. Its full cell specifies residues passing the sieve through $`p_m`$. Take that full cell in the limiting product space. The chance of $`Z\in D`$ is at least $`\kappa`$ by (5), and independently the chance to pass all remaining primes is at least $`1/2`$ by the tail bound. The chance that any mask fails is at most $`\kappa/4`$ by the goodness of the visible cells. This leaves a positive probability of simultaneous passage in a cell of positive measure, contradicting (4).
