#set document(title: "The cost of covering divisibility tests", author: "Lonely Runner research notes", description: "Prime support, replicated events and an application to lifted races")
#let navy=rgb("#172c43")
#let teal=rgb("#00665e")
#let dim=rgb("#46596b")
#let wash=rgb("#edf6f4")
#let mono(body,sz:8pt,clr:teal)=text(font:"DejaVu Sans Mono",size:sz,fill:clr,weight:"bold",body)
#let pagefield()=context mono((if counter(page).get().first() < 10 {"0"} else {""}) + str(counter(page).get().first()),sz:9pt)
#set page(paper:"a4",margin:(left:24mm,right:23mm,top:23mm,bottom:22mm),header: [
 #mono[ LONELY RUNNER  /  INTEGER SPEEDS ] #h(1fr) #mono(clr:dim)[DIVISOR COVERS]
 #v(-3pt)
 #line(length:100%,stroke:.5pt+rgb("#98b8b7"))
],footer:[
 #line(length:100%,stroke:.5pt+rgb("#98b8b7"))
 #v(-4pt)
 #mono(clr:dim,sz:7.6pt)[RESEARCH DRAFT    /    INDEPENDENT REVIEW PENDING] #h(1fr) #pagefield()
])
#set text(font:"Libertinus Serif",size:11.7pt,lang:"en",fill:navy)
#set par(leading:.61em,spacing:1.0em,justify:true)
#show math.equation.where(block:true): set block(above:.8em,below:.8em)
#show math.equation: set text(font:"New Computer Modern Math",size:11.6pt)
#show link: set text(fill:teal)
#show heading.where(level:1): it => block(above:12pt,below:17pt)[#set text(fill:navy,size:23pt,weight:"bold");#it.body]
#show heading.where(level:2): it => block(above:15pt,below:10pt)[#set text(fill:teal,size:13pt,weight:"bold");#it.body]
#let panel(body)=block(width:100%,fill:wash,inset:(x:12pt,y:9pt),stroke:(left:2pt+teal),above:15pt,below:15pt,body)
#let lineitem(label,body)=[#text(weight:"bold",fill:teal)[#label] #h(3pt) #body]
#let mark(body)=[#mono(sz:8.5pt)[#body] #v(1pt)]
#let refnote(body)=[#v(1fr) #block(width:100%)[#set text(size:9.2pt,fill:dim); #set par(leading:.42em); #body]]
#let lead(body)=block(width:100%,above:4pt,below:20pt)[#set text(size:13.4pt);#set par(leading:.55em,justify:false);#body]
#let fam = math.cal("B")
#let sf = math.upright("sf")
#let prob = math.bb("P")
#let mean = math.bb("E")
#let varn = math.upright("Var")
#mark[FOLLOW-UP   /   01]
#text(size:24pt,weight:"bold")[The cost of covering divisibility tests]
#v(11pt)
#lead[Arbitrarily high prime powers are harmless for the boundedness question. If avoidance must stay at or above one half, the worst cover cost grows exponentially in the number of distinct primes allowed per denominator.]

Let $Q$ be a positive odd integer, $fam$ a finite set of divisors $b>1$ of $Q$, and $X$ uniform modulo $Q$. Write
$ P = prob(b divides.not X " for all " b in fam), quad
 K = min_C sum_(h in C) 1/h . $
A cover $C$ consists of integers $h>1$ such that every $b$ has some $h in C$ dividing it. We can discard unused $h$. The empty family costs zero. A single $h$ can cover many denominators.

#panel[
*Answer to the two-prime question.* If every squarefree member of $fam$ has at most two prime factors, then $P >= eta > 0$ implies $K <= 1/2 + 9/eta$. There is no condition at all on the other members.
]

== 1. Pay once for each square
Write $fam_(sf)$ for the subfamily of squarefree members and $K_(sf),P_(sf)$ for its cost and avoidance. All other members are covered by the prime squares dividing $Q$. Hence
$ K_(sf) <= K <= K_(sf) + sum_(p^2 divides Q) 1/p^2 < K_(sf) + 1/2, quad P<=P_(sf). $
Here and below $p$ ranges over primes. The sum is bounded by $sum_(n>=3) 1/(n(n-1))=1/2$. Thus arbitrary exponents cannot create a divergent cost. The same observation gives $P>=P_(sf)/2$. Use positive association (page 2) to intersect squarefree avoidance with the event that no prime square dividing $Q$ divides $X$. By the union bound the second event has probability greater than one half.

== 2. The squarefree bound
Suppose the squarefree members have at most $r>=1$ primes. Put $R=2^r-1$. Give each possible covering divisor $h>1$ capacity $1/h$. Process the squarefree members in any order. Give $b$ weight $w_b$ equal to the smallest remaining capacity among its nontrivial divisors and subtract it from all of them. The exhausted divisors cover the family, so $K_(sf)<=R mu$ for $mu=sum_b w_b$.

Put $Y=sum_b b w_b bold(1)_(b divides X)$. Its mean is $mu$. Since joint divisibility has probability $1/"lcm"(b,c)$, expanding $gcd(b,c)-1$ by Euler's totient gives
$ varn(Y)=sum_(h>1) phi(h) (sum_(b: h divides b) w_b)^2 <= sum_b w_b sum_(h divides b,h>1) phi(h)/h <= R mu . $
Absence forces $Y=0$, so $P_(sf)<=R/mu$ when the family is nonempty. Thus $K <= 1/2+R^2/P$. At $r=2$ this proves the claim. The empty case is immediate.
#refnote[This is the prior sprint’s weighted second moment with one extra observation, the prime-square cover. Pages 2–3 give a quantitative refinement and a matching order of growth in the exponent.]
#pagebreak()
#mark[02   /   THE INDEPENDENT COMPARISON]
= How much avoidance can a cover buy?
Now require at most $r>=1$ distinct primes in *each* member. Set $R=2^r-1$ and $C_r=2 (3/2)^r R^2$. Then
#panel[$ exp(-2K) <= P <= exp(-K/C_r). $]
The capped prime valuations of $X$ are independent by the Chinese remainder theorem. The events $h divides.not X$ decrease in these coordinates. Avoiding an optimal cover suffices, with probability at least $product_(h in C)(1-1/h)>=exp(-2K)$. This uses positive association of decreasing functions. For one coordinate, multiply differences on two independent samples and average. Then induct by conditioning on one coordinate.

== 3. Replace nested tests in one direction only
For each level $1<=a<=v_p(Q)$ draw an independent binary mark with probability
$ q_(p,a)=(1-1/p)p^(-a). $
At each prime, the maximum marked level (zero if none) has probability at most $sum_(j>=a)q_(p,j)=p^(-a)$ of reaching $a$, extending the sum to infinity. This last bound is the exact tail of $min(v_p(X),v_p(Q))$ for the stated levels. Couple the maxima below the true valuations using common quantiles independently at each prime. One may then sample the marks conditional on each maximum, preserving their original joint law.

For $b$ use only the *exact* requested labels $E_b={(p,v_p(b)):p divides b}$. When every label is marked, $b divides X$ in the coupling. Thus avoidance in this independent model bounds $P$ from above. See page 4 for the loss from using the original marginals.

== 4. Share the available probability
For each nonempty subset $S$ of an $E_b$, put $pi(S)=product_((p,a) in S)q_(p,a)$. Apply the same greedy allocation as on page 1 to subsets of labels with capacities $pi(S)$. With fresh weights $w_b$ and $mu=sum_b w_b$, each exhausted $S$ pays for the divisor $h_S=product_((p,a) in S)p^a$. Since $1/h_S <= (3/2)^r pi(S)$, we have $K<=(3/2)^r R mu$.

Define $A_b$ to require all labels of $E_b$ and a private independent coin of success probability $w_b/(R pi(E_b))<=1$. Thus $prob(A_b)=w_b/R$ and $P<=prob("no " A_b)$. For distinct rows meeting in $S=E_b ∩ E_c != emptyset$, the shared marks are paid for just once, so
$ prob(A_b ∩ A_c)= (w_b w_c)/(R^2 pi(S)). $
For fixed $b$, group the other rows by their exact intersection $S$. Each group has weight at most $pi(S)$ by the allocation rule. With at most $R$ groups, the sum of joint probabilities for that $b$ is at most $w_b/R$. Summing over unordered intersecting pairs therefore costs at most $mu/(2R)$. Since $sum_b prob(A_b)=mu/R$, page 3 gives $P<=exp(-mu/(2R))<=exp(-K/C_r)$.
#pagebreak()
#mark[03   /   THE COST OF REPLICATION]
= Why the dependence is exponential
== 5. The probability inequality used on page 2
Here is the elementary Janson argument for events requiring specified sets of independent marks. Fix an ordering. Let $B$ be absence of all earlier events with mark sets disjoint from that of $A_i$, and $D$ absence of the other earlier events. Independence gives $prob(A_i | B)=prob(A_i)$. An increasing event and a decreasing one have nonpositive covariance. Thus for each earlier intersecting $j$,
$ prob(A_i ∩ A_j | B) <= prob(A_i ∩ A_j). $
Assuming the preceding absence event has positive probability, the union bound gives
$ prob(A_i | B ∩ D) >= prob(A_i ∩ D | B)
 >= prob(A_i) - sum_(j<i, j ∼ i) prob(A_i ∩ A_j), $
where $j ∼ i$ means the two events share a mark. Multiply the conditional absence probabilities, using $1-x<=exp(-x)$. This gives the exponential of minus the sum of individual probabilities plus the sum of unordered intersecting pair probabilities. If any conditioning event has probability zero, the bound holds immediately.

== 6. Many disjoint copies preserve substantial avoidance
Let $F(r)$ be the supremum of $K$ for odd moduli, at most $r$ primes per member, and $P>=1/2$. For $r>=3$,
#panel[$ floor(1/2 (4/3)^r) <= F(r) <= 2 (3/2)^r (2^r-1)^2 log 2 . $]
Here $log$ is natural. The upper bound is page 2. For one copy take $r$ disjoint batches of odd primes. Build each from four disjoint parts of reciprocal sum in $[1/4,2/7]$. Use fresh primes larger than 28 and stop each part on reaching $1/4$. This works by divergence of the prime reciprocal sum. Use as denominators all products of one prime per batch. Take the modulus to be the product of all primes used.

*Rare hits.* Each part has probability at least $5/7$ of containing no prime dividing $X$. The four parts are independent, so an entire batch is missed with probability at least $(5/7)^4>1/4$. A hit requires a success in every batch. Its probability is at most $(3/4)^r$.

*Cost per copy.* Choose a random denominator, sampling one prime per batch independently with weights proportional to $1/p$. Each batch has total weight at least one. Any $h>1$ divides the sampled denominator with probability at most $1/h$. A cover must always cover the sample, hence costs at least one.

*Replication.* Take $floor((4/3)^r/2)$ copies using fresh primes and multiply their moduli. No $h>1$ covers rows in two copies, so costs add. The union bound keeps the total hit probability at most $1/2$. This proves $F(r)=exp(Theta(r))$. The optimal exponential base is undetermined here.

The construction adapts the earlier single family of transversals (H6). The new step is to keep each batch at constant reciprocal mass and repeat the family on disjoint prime sets. This amplifies cover cost while most copies still register no hit.
#pagebreak()
#mark[04   /   APPLICATION AND SCOPE]
= What this changes for Lonely Runner
*Why the independent marks must cost less.* For example, the true chance of avoiding both 15 and 63 is $58/63$. Replacing the 3 and 9 tests by independent ones at full marginal probabilities gives $124/135 < 58/63$, in the wrong direction. Thinning avoids that error.

== 7. A direct finite example
Count the observer in $N$. A strict time has $norm(v t)>1/N$ for each speed $v$, with the norm denoting distance to an integer. Take $N=608$, $Q=4725$ and
$ fam={75,45,27,21,35}, quad W=({1,dots,602} without {2}) union {607}. $
Use the 602 speeds $Q W$ and the five speeds $2Q/b$ for $b in fam$. They are distinct, have greatest common divisor one and give the required 607 moving runners.

At either $x=1/2 plus.minus 1/(3N)$, all of $W$ clear strictly. Each even label is at least four. Each odd label is at most $N-1$ and stays at distance greater than $1/6$ from an integer. The $Q$ possible times above $x$ are $t=(k+x)/Q$ for $0<=k<Q$. An added speed fails exactly when $b divides (2k+1)$, since the numerator is $2k+1 plus.minus 2/(3N)$ and $b<=75$. As $Q$ is odd, $2k+1$ is uniform modulo $Q$.
#panel[At each of the two base points, *4,164 out of 4,725 lifts survive*. Here $P=1388/1575$ and the minimum cost is $K=703/4725$. The exact verifier tries every lift and optimizes over all relevant divisors.]

== 8. Transfer to the earlier relative-length result
Write $p_N$ for the length of strict times. In the earlier note, section H, take odd $Q$, $1<=m=o(sqrt(frac(N,log N)))$, $W=({1,dots,N-m-1} without {2}) union {N-1}$. Add $m$ distinct speeds $Q a_i/b_i$ to $Q W$ to obtain $V$, with $a_i>0$, $1<b_i divides Q$ and $gcd(a_i,b_i)=1$. For $1/4<z<1/2$ retain the denominators with $b_i<N/8$, $a_i<N/2$, $a_i$ even and $a_i z<=b_i$. Call the corresponding quantities $P_z,K_z$.

The earlier H3 calculation gives $p_N(V)/p_N(W)=4 integral_(1/4)^(1/2) P_z dif z + o(1)$. Under a uniform bound on the number of primes in the *squarefree* retained rows, the ratio has positive lower limit exactly when $K_z$ stays bounded at some fixed interior $z$. Indeed $P_z$ increases with $z$. A positive integral forces positive probability at some fixed point short of the right endpoint, and conversely. Apply pages 1–2 (the lower bound needs no restriction).

The condition holds in particular when all denominators have at most two distinct primes, with arbitrary exponents. This last application uses H3. Pages 1–3 and the finite example stand alone. General translated residues need not share one divisibility test. The unrestricted Lonely Runner Conjecture remains open.

*Finite checks.* The companion Python program enumerates every nonempty divisor family for moduli 72, 225 and 315. It also checks examples up to exponent 256, a pair of disjoint families, and the full race above. These tests check the finite steps only.
#refnote[*Reading.* The cover question follows #link("https://arxiv.org/pdf/2203.17207v2#page=1")[Park and Pham, (1)–(3)]. For §5 see #link("https://yufeizhao.com/pm/8.pdf#page=2")[Zhao, Theorem 8.1.2]. The #link("https://github.com/SauersML/group-approximation/blob/main/research/one-inequality-behind-both-copying-borders.md")[group copying argument] suggested the question about sharing cost. No group theorem or homogeneous threshold theorem is assumed. This draft makes no claim of priority.]
