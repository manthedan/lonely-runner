# THM_ATLAS_PAIRS

[THM_ATLAS_PAIRS](../claims.jsonl) · AI-assisted proof for independent review.

1. **Step 1 [uses THM_ADELIC_ATLAS, OBJ_ATLAS_PAIR_ARRAY].** Fix a positive chart in [Atlas](THM_ADELIC_ATLAS.md), with step $`G=G_N`$, sublist $`U_N`$, and mass $`\sigma>0`$. The horizontal point of $`v\in U_N`$ is $`y_v=(v/(NG),v/G)\in A_+`$, using the positive real direction and finite adèles. Take the horizontal two-label measure

```math
\Lambda_N=\frac1{N^2}\sum_{v,w\in U_N}
\delta_{(y_v,y_w,T(v,w))},\qquad
T(v,w)_{a,b}=\operatorname{mark}(av+bw),\quad a,b\in\mathbb Q. \tag{1}
```

Here the mark is the chosen color in a common compact metric space on $`U_N`$, and a distinct absent symbol everywhere else. Take the product topology. The repeated labels have negligible weight. This experiment involves no times or chosen numerators.

2. **Step 2 [uses 1]. Theorem.** Any joint limit $`\Lambda`$ and the law of the full ordinary marked chart determine one another. This includes the joint selection of arbitrary numbers of different directions. In particular convergence of (1) and convergence of that marked chart are equivalent for the fixed tight chart. The reconstruction below approximates the marked law in total variation from a mixture specified directly by $`\Lambda`$. It makes no identification of a conditional law given a separate remainder. For clarity, the marked chart keeps all rational lattice vectors with their colors (including absence). We write the finite vertical coordinate with reversed sign, so at finite $`N`$ a vector for $`v`$ and numerator $`j`$ reads

```math
(y_v,E,j),\qquad E=N(vt-j).
```

Here for the full lattice $`v/G`$ and $`j`$ range independently over $`\mathbb Q`$. Time is uniform modulo $`N!`$ as in Atlas. The unmarked lattice in the limit is given by the ordinary real and profinite frames acting on $`\mathbb Q^2`$, with this same sign convention. There is almost surely no nonzero vector at zero real horizontal coordinate.

3. **Step 3 [uses 1–2]. Root pairs.** Write $`y=(X,J)`$ and $`z=(Z,K)`$ for horizontal points. In the marked chart take ordered pairs of selected points

```math
P=(y,E,j),\qquad Q=(z,F,k)
```

with $`j,k\in\widehat{\mathbb Z}`$ and $`Z E-X F\ne0`$. A selected point means a positive horizontal vector with a present mark. Record the array $`T`$ of marks at all $`aP+bQ`$. Denote the mean counting measure on $`(y,z,T,E,F,j,k)`$ by $`\mathcal L`$. The next identity uses

```math
q=q(J,K)=\prod_p p^{\min(\nu_p(J),\nu_p(K))}.
```

The horizontal pair marginal of $`\Lambda`$ is the product of the chart horizontal measures, so $`q`$ is a finite positive rational almost surely by [Reconstruction Step 8](THM_ATLAS_RECONSTRUCTION.md).

4. **Step 4 [uses 3, THM_ATLAS_RECONSTRUCTION]. Pair identity.** We have

```math
\mathcal L(dy,dz,dT,dE,dF,dj,dk)=\Lambda(dy,dz,dT)\,R_{y,z}(dE,dF,dj,dk), \tag{2}
```

where $`R_{y,z}`$ sums over $`h\in\mathbb Z\setminus\{0\}`$ the product of

```math
\frac{q\,dE}{X}\quad\text{on } Z E-X F=q h,\qquad
\text{uniform probability on } (J/q)k-(K/q)j=h
  \quad\text{in }\widehat{\mathbb Z}^{\,2}. \tag{3}
```

Uniform means affine Haar. The coefficients are jointly primitive at every prime. Thus the vertical law is explicit even given the entire array (1).

5. **Step 5 [uses 2–4].** At finite $`N`$ apply Reconstruction Step 4 with $`q=\gcd(v,w)/G`$. The signed level parameter is $`h=(vk-wj)/\gcd(v,w)`$. The array at $`aP+bQ`$ is precisely $`T(v,w)_{a,b}`$ since the mark depends on the horizontal label only. For any fixed level $`M`$, $`M\mid N!`$ eventually, so averaging modulo $`N!`$ gives the same pair integrals as modulo $`M`$. This proves (2) on finite residue tests before limits. For a bounded horizontal aperture and $`|E|,|F|\le R`$, the integrals on the right pass to the limit. Indeed $`q`$ converges jointly with the pair coordinates by the integer gcd tail argument of Reconstruction Step 8, valid also without winner weights. Formula (3) is continuous on compactly supported continuous tests at positive real coordinates and fixed $`q`$, first using any fixed residue levels. The masses on the box are bounded by a constant times $`R^2`$ by Reconstruction Step 5. Finite array probes suffice.

6. **Step 6 [uses 2–5].** On the left of (2), a compact aperture for the roots gives $`0<X,Z\le C`$ and $`J,K\in D^{-1}\widehat{\mathbb Z}`$ for fixed $`C,D`$ with $`D`$ a positive integer. Clearing $`D`$ puts both columns in the bounded box of an integral unimodular real lattice, since both vertical labels are integral. The determinant of an independent cleared pair has magnitude at least one. Their existence bounds the lattice shortest length away from zero: a shortest vector makes a nonzero integral determinant with at least one of them. Thus these sums vanish outside a compact set of frame classes by Mahler compactness. On that set only boundedly many integral positions enter after clearing, in local lifts of the frame. Fixed rational combinations are then fixed lattice coordinates in those lifts. Continuity of finite marked tests follows, using continuous compact cutoffs in the real coordinates and clopen finite conditions. Collinear pairs never enter by the determinant gap. Consequently these bounded sums converge in expectation under marked chart convergence. This proves (2).

7. **Step 7 [uses 4–6]. Recovering (1).** Write $`B_R=\{|E|,|F|\le R\}`$, with no residue cut. For every pair in (3),

```math
R_{y,z}(B_R)\le4R^2,\qquad
R_{y,z}(B_R)/(4R^2)\longrightarrow 1 \tag{4}
```

as $`R\to\infty`$. Indeed $`R_{y,z}(B_R)`$ sums, at nonzero integer $`h`$, the density of $`(ZE-XF)/q`$ under Lebesgue measure on the square. This is an even trapezoid nonincreasing on the positive axis, by convolving two uniform interval densities with their total weights. Thus the sum is bounded by the integral. Dividing by $`4R^2`$ gives an ordinary Riemann sum with mesh $`1/R`$ for the corresponding probability density on $`[-1,1]^2`$. Consequently the projection of $`\mathcal L|_{B_R}/(4R^2)`$ recovers $`\Lambda`$ in total variation by dominated convergence.

8. **Step 8 [uses 4–7]. Removing pair sampling bias.** Fix a compact aperture $`H=[c,C]\times D^{-1}\widehat{\mathbb Z}`$ of positive horizontal mass $`\mu`$, with $`c>0`$. Write $`Q_R`$ for the number of ordered pairs in Step 3 with horizontal points in $`H`$ and errors in $`B_R`$. Then

```math
\mathbb E Q_R\le 4 R^2\mu^2,\qquad
Q_R/(4R^2)\longrightarrow\mu^2\quad\text{in }L^1. \tag{5}
```

The first assertion follows from the product pair marginal and (4).

9. **Step 9 [uses 2,8].** In the one-point count for the same window retain only points with integer content at most $`L`$ after clearing $`D`$, and denote this count by $`Z_R`$. Content is the gcd of the two coordinates of the cleared position in an integral lattice basis. This is intrinsic, and at finite $`N`$ it is $`\gcd(Dv/G,Dj)`$, where $`k=Dv/G`$ is integral and $`j`$ is the numerator. To use the smaller truncation $`\gcd(k,j)\le L/D`$, note that $`\gcd(k,Dj)\le D\gcd(k,j)`$. In the expected one-point count, $`j`$ is uniform modulo $`k`$ since $`k\mid Dv`$ and time is uniform over $`N!`$ periods. Indeed translate the error interval through all its centers. Thus the expected number lost by the content cutoff is at most

```math
\frac{2R}{N}\sum_{k\le DCN}
\sum_{\substack{d\mid k\\d>L/D}}\frac1d
\ \ll_{C,D}\ R/L.
```

The expected full one-point count tends to $`2R\mu`$. Both full and retained counts pass in mean by the uniform integrability of [Atlas Step 5](THM_ADELIC_ATLAS.md) on a fixed aperture. Indeed on each compact frame chart the cleared positions to test are finite, and boundaries of the cuts are ordinary null. Hence $`\mathbb E Z_R\ge2R\mu-O_{C,D}(R/L)`$.

10. **Step 10 [uses 8–9].** At most $`L`$ retained positions are on any one line, by positivity of the horizontal coordinate. Therefore $`Z_R^2\le Q_R+L Z_R`$. Taking $`L=\lceil\sqrt R\rceil`$ gives $`Z_R/(2R)\to\mu`$ in $`L^2`$ from the first and second moment bounds. This lower comparison implies that the expected negative part of $`Q_R/(4R^2)-\mu^2`$ tends to zero. The upper bound on the mean gives (5).

11. **Step 11 [uses 3–10]. Reconstruction.** From $`\Lambda`$ construct (2), restrict to $`H^2`$ and $`B_R`$, then divide by $`4R^2\mu^2`$. The horizontal marginal of $`\Lambda`$ determines $`\mu`$. For each draw return the rational span of $`P,Q`$ with the marks prescribed by $`T`$. These vectors are independent, and any two such chart vectors are a rational basis of the whole chart. The operation is measurable by countable enumeration and gives an ordinary marked chart almost everywhere for this measure by (2). Thus the resulting finite measure is the ordinary marked law multiplied by $`Q_R/(4R^2\mu^2)`$ as a density on charts. By (5) it converges in total variation to the original probability law. Normalizing to mass one for large $`R`$ works as well. Together with Step 7 this proves the theorem, because horizontal arrays are tight by the chart assumption and compactness of the mark product, and marked lattice laws are tight by ordinary frame tightness and local finite-position compactness.

12. **Step 12 [uses 1–11, THM_ATLAS_RECONSTRUCTION]. Arbitrary heights.** The same data can be recovered in the unlabelled experiment of [Reconstruction](THM_ATLAS_RECONSTRUCTION.md). For this extension keep all residue levels and annotate each ordered visible pair with (1)'s array, now testing the **whole list** for each rational combination. In the limit, each positive component determines the corresponding $`\Lambda`$, up to the same horizontal rational normalization. Hence it determines the ordinary marked chart, with that normalization.

   To prove this, take the empirical two-vertex subprobability on each component by averaging over ordered distinct slots and dividing by the number of all ordered distinct slots. Use a further joint extraction retaining latent chart points. At finite $`N`$ the pair data at distinct sampled vertices are deterministic functions of the two labels and the independent center choices. Thus arrays on disjoint sets of sample slots are independent, also in the limit with the latent data. Empirical convergence for bounded pair tests follows by variance $`O(1/n)`$ on the first $`n`$ slots, then taking squares and interpolating. Use simultaneous convergence on a countable determining family and every rational rescaling, as in Reconstruction Step 9.

13. **Step 13 [uses 12].** On a pair of visible stars re-root at each member $`r`$ of the first star and $`s`$ of the second, weighting by $`1/(rs)`$. Multiply the respective horizontal points by $`r,s`$ and read the mark at $`(a,b)`$ from $`(ar,bs)`$ of the annotated array. At finite $`N`$, retaining the re-rooted labels in the chosen chart, this restores their independent sampling weights by Reconstruction Step 13 with the singleton query at each root. There is no denominator cost for the annotations since they are measured directly. The loss on truncating $`r,s`$ to bounded reduced height tends to zero by Reconstruction Steps 11–12 on each root. For fixed cuts, requiring instead the winners in that chart is valid by Reconstruction Step 14.

   For each of finitely many combination tests the use of the whole list costs vanishing error. Indeed put the re-rooted labels in a fixed compact aperture at arbitrarily small loss. A positive combination with fixed rational coefficients then has bounded normalized height and bounded denominator in this chart. The number of whole-list labels in that range outside the chart is $`o(N)`$ by Atlas Step 2, since those labels fit a fixed grid and arbitrarily small positive coordinates contribute an arbitrarily small fraction. Each exceptional label arises from at most $`N`$ ordered pairs for a nonzero combination. The zero combination is absent. Thus finite probes of (1) follow, giving Step 12. Rescaling both horizontal coordinates by a positive rational rescales $`q`$ in (3) by that same factor, leaving the vertical measure unchanged.

14. **Step 14 [uses 5–11]. Finite checks.** The [oracle](../oracle.py) checks rational pair reconstruction by signed determinants, the cleared-content bound over full periods of length $`D`$ and the lcm lifting rule on the canonical lists. It also sums the trapezoids of Step 7 exactly, checking that the loss from $`4R^2`$ lies between zero and $`4Rq/\max(X,Z)`$, twice the height at zero by the two half-axis integral bounds.
