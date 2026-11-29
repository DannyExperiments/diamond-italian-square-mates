| Claim | Status | Evidence |
|---|---|---|
| A fixed diamond of positive order n has a Latin mate exactly when gcd(n,6)=1 | Proved (internally reviewed) | [Fold, affine family and congruence obstruction](proof/PROOF.md) |
| A fixed diamond has a signed non-Latin mate exactly when gcd(n,6)=1 and n≥7 | Proved (internally reviewed), including finite cases | [Signed trade](proof/PROOF.md), [finite verification](verification/check_construction.py), [certificates](object/construction.json) |
| Exactly 240 ordered mates at order five, all Latin | Exhaustive computation, independently reproduced | [Plane-multiset census](verification/order_five_recount.py), [separate construction and census](verification/check_construction.py) |
| Finite adjacent products propagate one; a symmetric layer pairs to zero with a triangular skew trade | Partial Lean verification (Lean 4.30.0) | [Formal statements](formalization/Fold.lean) |
| Unrestricted existence for every order n≥5 | Open in source; outside this fixed-diamond result | [Separate Problem 8.1](https://arxiv.org/html/2606.25884v1#S8) |
