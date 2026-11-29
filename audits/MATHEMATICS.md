# Independent mathematical audit of the fixed diamond

**Verdict.** High confidence in both classifications for positive integral order. The fixed diamond has a Latin mate precisely when gcd(n,6) = 1, and a non-Latin Italian mate precisely when gcd(n,6) = 1 and n ≥ 7. The result resolves the unnumbered fixed-diamond question in §8. Problem 8.1 in the same section allows arbitrary pairs and remains outside this result. The source itself already excludes inadmissible orders and gives individual transversals in every admissible order. [Ernst et al., §§5, 7, 8](https://arxiv.org/html/2606.25884v1#S8)

## Reconstruction

- Fold the cycle of length 2n by identifying x and −1−x. Both the physical indices from 0 to n−1 and the even residues form complete sets of representatives. In a fixed cell, the nonzero diamond entries occupy consecutive levels, alternating from +1 to +1. In adjacent-level sums only the ends survive. At level k the two columns of a row are the folds of i+k and i−k. Their folds are distinct since 0<k<n and 2i cannot be −1 modulo 2n.
- In even-representative coordinates these two lines prescribe the two differences ±k/2 for even k. For odd k=2b+1 they prescribe the two sums b and −b−1. The affine permutation v=2u+t crosses both classes exactly once because 1 and 3 are invertible. It crosses the level-one diagonal exactly once. Subtracting the known product at each level from the adjacent sum two propagates product one. Varying t covers each board cell exactly once, so the n disjoint layers can be ordered arbitrarily.
- For necessity the difference and sum line totals pair to two; the self-paired classes each have total one by the diagonal constraint and the total mass n. The pair-invariant weights a² and a(a+1) permit comparison with uniform diagonal sums modulo n. Combining their moments with the actual row and column sums gives n dividing 2Σa²+Σa = n(n−1)(4n+1)/6. Reduction modulo 2 and modulo 3 gives exactly the claimed exclusions, also for signed integer layers.
- For the signed construction use the antisymmetric difference of the directed physical cycle 2→5→6→2 and its reverse. Add to layer 5 and subtract from layer n−5. Symmetry of every original diamond layer kills both changes in every inner product. The original positive positions in the three affected rows for layer 5 are 14,1,min(22,2n−23); for layer n−5 they are 5,min(21,2n−22),2. In the three columns the original positions are respectively (3,7,1) and (6,2,8). These follow by solving v=2u+t in folded labels. In each modified line the new negative cancels the old positive or is strictly between the two positives. At n≥17 the two variable entries are ≥11 and ≥12. A new negative survives at (2,6). The original labels on the directed cycle are n−5,9,n−5 and on its reverse are 7,n−9,1. Put the reverse labels before 5, then n−5, then the remaining labels. For eligible n≥17 there is no collision with 9 (the only candidate n=18 is excluded) or either changed label. This gives vertical alternation. The supplied finite certificates cover 7, 11, 13; order 1 is immediate.

## Fresh order-five enumeration

The local verifier constructs every legal row from its odd-sized nonzero support and enumerates square matrices whose columns are legal words. It filters the five diamond inner products, enumerates all multisets of five surviving planes including repetitions, tests the necessary all-ones sum, and then checks every distinct ordering for vertical alternation. Representations are labelled throughout.

| Count | Value |
|---|---:|
| Order-five alternating sign matrices | 429 |
| Diamond transversals | 14 |
| Transversals containing a negative | 4 |
| Five-plane multisets tested | 8,568 |
| Multisets with all-ones cell sum | 2 |
| Ordered Latin mates | 240 |
| Ordered mates containing a negative | 0 |

In particular the four signed transversals are excluded already by the necessary cell-sum condition. Both surviving multisets are disjoint partitions and give 5! orders each. See [order_five_recount.py](../verification/order_five_recount.py) and [raw counts](../receipts/order_five_recount.txt).

A separate replay of the inspected packet script verified all three line directions, all 72,884 plane inner products for the stated examples through order 67, the five counts (429,14,4,240,0), and rejection of the damaged example. This finite replay corroborates the general argument and supplies the three finite signed examples. The universal conclusion depends on the symbolic fold, congruence and trade above.
