# Orthogonal mates of the diamond Italian square

**Theorem.** For a positive integer $n$, the fixed diamond Italian square $D_n$ has an orthogonal Latin mate if and only if $\gcd(n,6)=1$. It has an orthogonal **non-Latin** Italian mate if and only if, in addition, $n\ge7$. In particular the transversals asked for in §8 of Ernst, Lia, O’Brien, Sheekey and Zumbrägel can be chosen simultaneously in every eligible order. 

An alternating sign matrix (ASM) has entries $0,\pm1$; in each row and column its nonzero entries alternate, starting and ending in $+1$. An Italian square consists of $n$ ASM planes, with this same alternation in every vertical line. Two Italian squares are orthogonal when the entrywise inner product of any plane of the first with any plane of the second is one. The diamond has symmetric planes $E_1,\dots,E_n$ whose one-based entries are
$$
 E_k(i,j)=
 \begin{cases}(-1)^{i+j+k+1}& |i+j-n-1|\le n-k,\quad |i-j|\le k-1,\\ 0&\text{otherwise.}\end{cases}
$$
A permutation matrix having inner product one with each $E_k$ is a permutation transversal. Partitioning the board into $n$ such matrices gives a Latin mate.

### Folding the diamond

Use physical indices $i,j=0,\ldots,n-1$ from now on. On the cycle $\mathbb Z/(2n)$, identify $i$ with $-1-i$. Every pair has exactly one representative in the physical interval and exactly one even representative $2u$. Thus its label is $u\in\mathbb Z/n$. Explicitly the label $h$ sends $2r$ to $r$ and $2r+1$ to $-r-1$.

Let $F_k=E_k+E_{k+1}$ for $1\le k<n$. At a fixed cell $E_m$ is supported on the consecutive interval $|i-j|+1\le m\le n-|i+j-(n-1)|$. Its endpoint values are positive and its signs alternate. Adjacent terms cancel in the interior. Thus $F_k$ is a zero-one matrix, equal to one precisely when $i-j=\pm k$ or $i+j+1$ equals $k$ or $2n-k$. Equivalently, the two columns in physical row $i$ are the folds of $i+k$ and $i-k$. They are distinct: equality without reflection would require $2k=0\pmod{2n}$, while equality by reflection would require $2i=-1\pmod{2n}$.

For labels $u=h(i)$ and $v=h(j)$, the two columns satisfy
$$
 \begin{array}{ll}
 v=u\pm b,                         & k=2b,\\
 v=-u+b\ \text{or}\ v=-u-b-1,   & k=2b+1.
 \end{array}
$$
Indeed an even step stays on the even representatives. After an odd step use the reflection to return to an even representative. All label equations use modulus $n$.

### A complete partition into transversals

Suppose $\gcd(n,6)=1$. For each residue $c$ place a one at all cells satisfying $v=2u+c$ and zeros elsewhere. These are permutation matrices because $2$ is a unit. Every cell belongs to the unique plane $c=v-2u$. The plane meets $E_1$, the identity, once because $u=2u+c$ has one solution. For even $k$, each of the two folded diagonals of $F_k$ has one intersection because $v-u=u+c$ is bijective. For odd $k$, each has one intersection because $v+u=3u+c$ is bijective. Hence the products with each $F_k$ equal two. Starting with $E_1$ and subtracting the preceding product gives $\langle E_k,P_c\rangle=1$ for all $k,c$. At $n=1$ the singleton has this property directly. More generally any affine slope $a$ for which $a,a-1,a+1$ are all units works by the same proof.

The slope-two toroidal queens solution is classical, as is a partition of the torus into such solutions (a Knut Vik design). The folded description above connects it to these particular diamond planes, so **every translate** works and the translates together supply a mate. Lemma 5.9 of Ernst et al. already gives one transversal in every admissible order. In these folded coordinates its staircase is v = −2u−1. The new incidence check supplies a complete parallel class.

### Necessity, including for signed mates

The nonexistence of even a single transversal outside these orders is an earlier result of the authors. Here is a short independent proof. Suppose an integer transversal, with row and column sums one, has entries $B(u,v)$ in folded coordinates. Put $d_a=\sum_{v-u=a}B(u,v)$ and $s_a=\sum_{v+u=a}B(u,v)$. We have $d_0=1$ by $E_1$. The even $F_k$ give $d_a+d_{-a}=2$ for all nonsingleton pairs, and the odd $F_k$ give $s_a+s_{-1-a}=2$ for all nonsingleton pairs. When $n$ is even the remaining $d_{n/2}=1$ by $\sum d_a=n$; when $n$ is odd the remaining $s_{(n-1)/2}=1$ by $\sum s_a=n$.

Modulo $n$, $a^2$ is invariant on the first set of pairs and $a(a+1)$ on the second. Consequently the weighted sums of these two functions against $d$ and $s$ have the same residues as their unweighted sums. But
$$(v-u)^2+(v+u)(v+u+1)=2u^2+2v^2+u+v.$$
On summing against $B$ and using its line sums we obtain $n\mid 2\sum a^2+\sum a=n(n-1)(4n+1)/6$, with sums over $0\le a<n$. Thus $6\mid(n-1)(4n+1)$, which excludes every even $n$ and every multiple of three. This argument uses only integer entries and the indicated products and sums.

### A signed mate in all eligible orders from seventeen onwards

Start with the Latin layers $P_t$ of slope two. Use the physical coordinates, not the folded labels. Let $U=\{(2,5),(5,6),(6,2)\}$ and $S=1_U-1_{U^T}$. Add $S$ to plane $c=5$ and subtract it from plane $d=n-5$. Each row and column of $S$ sums to zero. More importantly, $S$ is skew-symmetric and every $E_k$ is symmetric. Hence all inner products with the diamond planes are unchanged.

Here are the alternation checks. In the affected rows indexed by $2,5,6$, the original columns of the ones in $P_c$ and $P_d$, respectively, are
$$
(14,1,\min(22,2n-23)),\qquad (5,\min(21,2n-22),2).
$$
In the affected columns $2,5,6$, their original row indices are $(3,7,1)$ and $(6,2,8)$, respectively. These follow by applying $h^{-1}$ to $2h(i)+t$ or by checking the displayed inverse row in its column. With $n\ge17$ the first displayed minimum is at least 11 and the second at least 12. In each affected line the new negative entry either cancels the original one or lies strictly between the two positives, as is seen by comparing with the three coordinates of $U$ and its transpose. Other lines retain their single positive. The changed plane $c$ has a negative at physical cell $(2,6)$.

It remains to order the planes so the vertical lines alternate. In the three cells of $U$ the original layer labels are $d,9,d$; in the corresponding transposed cells they are $7,n-9,1$. Put the labels $7,n-9,1$ first (removing duplicates), then $c,d$, then all remaining labels. The first group avoids $c,d,9$; the only possible collision with 9 in this range would require $n=18$, which is ineligible. At a cell of $U$ whose original label was $d$ there is a cancellation and a single positive. The remaining cell has signs $+,-,+$ in planes $c,d,9$. Each transposed cell has signs $+,-,+$ in the original plane, $c$, and $d$. This gives an Italian square with a non-permutation layer and retains orthogonality to the fixed diamond.

### Finite orders and certificates

At seven and eleven the original authors already give signed mates in §7. The [verifier](../verification/check_construction.py) transcribes their first order-seven example and supplies finite trade certificates at eleven and thirteen. At eleven take affine slope 5, add the skew change to plane 9, subtract it from plane 1, and use $U=\{(1,7),(2,8),(8,1),(7,2)\}$. At thirteen take slope 3, use planes 2 and 10, and take the directed triangle on $(4,6,7)$ in that cyclic order. In both cases set $S=1_U-1_{U^T}$. Put first the original labels of transposed cells other than $c$ (in increasing order), then $c,d$, then the remaining labels in increasing order. The finite verifier constructs every entry and tests every plane inner product and all three directions of alternation. Orders seven, eleven and thirteen are the only eligible orders strictly between five and seventeen.

At one the unique object is Latin. At five an exhaustive check from the definitions rules out a signed mate, even though signed individual transversals exist. Generate all length-five rows whose prefix sums lie in $\{0,1\}$ and total one. Append them successively while keeping each column prefix in $\{0,1\}$; require every final column sum to be one. This generates all 429 ASMs once. Exactly 14 have all five diamond products equal to one; four of these contain a negative entry. To enumerate mates, start with the zero $5\times5$ matrix and append any of these 14 planes whenever the entrywise cumulative sum remains binary. After five planes require the all-ones sum. This covers every ordered Italian mate exactly once, including potential repetitions. There are 240 ordered mates and all use only permutation planes. The check is small enough to rerun directly. This completes the claimed classification for the fixed diamond. The paper’s separate Problem 8.1 concerns unrestricted pairs of Italian squares at every order.

### Sources and priority

- A. Ernst, S. Lia, C. O’Brien, J. Sheekey, J. Zumbrägel. *Generalising Latin square orthogonality and Frobenius–König with alternating sign matrices*, §§2, 5, 7 and 8, 2026. Lemma 5.9 treats one transversal; Corollary 5.11 states the obstruction in excluded orders. The theorem summary, proof and corollary give the intended congruence despite a reversed sign in the body statement of Theorem 5.10 in v1. [Primary paper](https://arxiv.org/abs/2606.25884).
- R. A. Brualdi and G. Dahl. *Alternating Sign Matrices and Hypermatrices, and a Generalization of Latin Squares*. Source of the diamond alternating sign hypermatrix. [Preprint](https://arxiv.org/abs/1704.07752).
- The cyclic diagonal permutation construction comes from classical toroidal queens. Hedayat classified the orders admitting toroidal partitions, called Knut Vik designs, in 1977. The reflected-diagonal identification applies those designs to the fixed diamond; the signed trade treats genuinely non-Latin mates. [Hedayat](https://doi.org/10.1016/0097-3165(77)90007-3). [Toroidal queens and the classical criterion](https://pure.tue.nl/ws/portalfiles/portal/356549054/1-s2.0-S0167637725000446-main.pdf).
