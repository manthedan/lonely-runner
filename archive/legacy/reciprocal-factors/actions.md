# Many scalar actions

[Fractions](fractions.md) · [Spreading the scalars](spread.md)

Continue with $`M=\sqrt q`$, the sets $`C,F,W`$ of (5) and the projection bound (6). We use the standard Ruzsa triangle and covering inequalities and the Plünnecke–Ruzsa inequalities for finite subsets of an abelian group. In particular we use [Petridis, Theorem 1.2](https://arxiv.org/pdf/1101.3507#page=2) to control bounded sums and differences. For the covering inequality when $`|A+B|\le K|A|`$, choose a maximal disjoint collection of translates $`A+b`$ with $`b\in B`$. Its at most $`K`$ translating elements give a cover of $`B`$ by translates of $`A-A`$.

## 1. Finding a set of small doubling

Each $`t\in F`$ has at most $`|C||W|`$ representations as $`c(v-v')`$. Keep only $`t`$ with $`\gtrsim |C|M`$ representations, choosing the threshold low enough to keep half the triples of (5) over all $`c`$. For some $`c_*\in C`$ the bipartite graph on two copies of $`W`$ given by the surviving pairs for this scalar has $`\gtrsim M^2`$ edges.

We give the graph step to retain edges as well as control differences. Set $`n=|W|`$ and let the original edge density at this stage be $`2\beta`$. Delete edges at left vertices of degree below $`\beta n`$. At least $`\beta n^2`$ edges remain. The neighborhood $`D`$ of a uniform right vertex has size at least $`\beta n/2`$ with probability at least $`\beta/2`$. Call a left pair bad if it has fewer than $`\tau n`$ common neighbors, with $`\tau=(\beta/100)^{10}`$. The expected number of ordered bad pairs in $`D`$ is at most $`\tau n^2`$. We can take $`D`$ with the indicated size and at most $`4\tau n^2/\beta`$ bad pairs.

Drop the vertices with more than $`\beta^2 n/100`$ bad partners there. The remaining set $`W_1`$ has size at least $`\beta n/4`$. Take $`W_2`$ to be the right vertices with at least $`\beta^2 n/50`$ neighbors in $`W_1`$. There are still $`\gtrsim M^2`$ edges between the sets. For **any** endpoints in $`W_1,W_2`$ at least $`\beta^2 n/100`$ neighbors of the second are good partners of the first. Hence there are $`\gtrsim M^2`$ walks of length three between the endpoints. Their signed edge differences multiplied by $`c_*`$ express the scaled endpoint difference as a sum from $`F-F+F`$. For fixed endpoints the three labels recover the walk, so

```math
B_0=c_*(W_1-W_2),\qquad |B_0|\lesssim |F|^3/M^2\lesssim M.
```

In particular $`|B_0|\asymp_*M`$, and $`|\pi_d B_0|\gtrsim\sqrt d`$ for every $`d\mid q`$, by a translate of $`c_* W_1`$. Both $`W_i`$ have small doubling, by Ruzsa's triangle inequality for $`W_i-W_i`$ through the other set and Plünnecke–Ruzsa. The same is true of $`B_0`$. Indeed, by Ruzsa covering, $`W_2`$ lies in $`\lesssim 1`$ translates of $`W_1-W_1`$, and bounded sums and differences of $`W_1`$ have size $`\lesssim M`$.

At least $`\gtrsim M`$ elements of $`B_0`$ are retained values of $`t`$, since each can account for at most $`n`$ edges. By their popularity we have $`\gtrsim |C| M^2`$ triples with $`c(v-v')\in B_0`$. For $`\gtrsim |C|`$ scalars choose a translate of $`cW`$ meeting $`B_0`$ in $`\gtrsim M`$ points by fixing $`v'`$. Write $`W_c`$ for the corresponding indices $`v`$. By Cauchy–Schwarz the sum of $`|W_c\cap W_{c'}|`$ over these scalars is $`\gtrsim |C|^2 M`$. Hence some fixed $`c_1`$ has $`\gtrsim M`$ common indices with $`\gtrsim |C|`$ of them.

Thus $`B_0`$ and a translate of $`sB_0`$ have an intersection of size $`\gtrsim M`$ for each of $`\gtrsim |C|`$ distinct $`s=c/c_1`$. Using this intersection in Ruzsa's triangle inequality and the small doubling of $`B_0`$ gives

```math
|B_0+sB_0|\lesssim M\quad(s\in S),\qquad
S\subset R_q^\times,\qquad |S|\gtrsim q^\delta. \tag{7}
```

**Closure.** In any residue ring write $`B`$ for a set with $`|B+B|\lesssim |B|`$. The estimate $`|B+sB|\lesssim |B|`$ persists under bounded sums, differences and products of scalars satisfying it. Indeed each $`sB`$ is covered by $`\lesssim 1`$ translates of $`B-B`$. Addition and subtraction then give translates of bounded sums of $`B-B`$. For multiplication, cover $`s(tB)`$ first by translates of $`sB-sB`$ and then use the same observation. Plünnecke–Ruzsa controls the sizes. The resulting scalars need not be units.

## 2. Passing to a divisor

The scalars in (7) might concentrate on a progression of large common difference. Fix $`0<\gamma<\delta/3`$. Choose $`D\mid q`$ and a class modulo $`D`$ maximizing $`D^\gamma`$ times its population in $`S`$. There are at least $`q^{\delta-\gamma-o(1)}`$ elements in this class. Subtract one fixed element and divide by $`D`$, obtaining $`\Gamma\subset R_{q/D}`$. For every $`e\mid q/D`$, each class modulo $`e`$ contains at most the fraction $`e^{-\gamma}`$ of $`\Gamma`$.

Take a subpower fraction with the same gcd $`h`$ with $`q/D`$, by the divisor bound. Then $`h=q^{o(1)}`$ by using the zero class modulo $`h`$. Put $`d_0=Dh`$, $`m=q/d_0`$ and divide this subset by $`h`$ to get $`\Lambda\subset R_m^\times`$. Thus $`m\ge q^{\delta-\gamma-o(1)}`$ and

```math
\max_b \Pr_{\lambda\in\Lambda}(\lambda\equiv b\bmod e)
  \lesssim e^{-\gamma}\qquad(e\mid m). \tag{8}
```

Indeed each preimage corresponds to a single class modulo $`he`$ on $`\Gamma`$. By (7) and closure, $`|B_0+d_0\lambda B_0|\lesssim M`$ in $`R_q`$ for all these scalars.

Put $`P=\pi_m B_0`$. This set has size at least $`\gtrsim\sqrt m`$. The last sum has at least $`|P|`$ elements in each occupied class of $`B_0\bmod d_0`$, and there are $`\gtrsim\sqrt{d_0}`$ such classes. As $`M=\sqrt{d_0m}`$, both lower bounds are sharp up to subpower factors. Choose a class with $`\gtrsim\sqrt m`$ elements of $`B_0`$, translate to the zero class and divide by $`d_0`$ to obtain $`T\subset R_m`$. Then

```math
|T+\lambda P|\lesssim\sqrt m.
```

In fact, the corresponding subset of $`B_0+d_0\lambda B_0`$ in the chosen class can be copied into $`\gtrsim\sqrt{d_0}`$ different classes by adding one more element of $`B_0`$. The resulting set has size $`\lesssim M`$ by the same covering argument. Use Ruzsa's triangle inequality through $`-T`$, and fix $`\lambda_0\in\Lambda`$. Then $`|P-uP|\lesssim\sqrt m`$ for $`u\in\lambda_0^{-1}\Lambda`$, including $`u=1`$. By Plünnecke–Ruzsa and another triangle inequality this gives

```math
|P+uP|\lesssim |P|\asymp_*\sqrt m
  \qquad(u\in\lambda_0^{-1}\Lambda). \tag{9}
```

The projection bound $`|\pi_e P|\gtrsim\sqrt e`$ holds for every $`e\mid m`$ directly from that on $`B_0`$.
