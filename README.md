# Orthogonal mates of the diamond Italian square

[![Repository verification](https://github.com/DannyExperiments/diamond-italian-square-mates/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/diamond-italian-square-mates/actions/workflows/verify.yml)
[![Exact construction replay](https://github.com/DannyExperiments/diamond-italian-square-mates/actions/workflows/replay.yml/badge.svg)](https://github.com/DannyExperiments/diamond-italian-square-mates/actions/workflows/replay.yml)
[![Partial Lean verification](https://github.com/DannyExperiments/diamond-italian-square-mates/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/diamond-italian-square-mates/actions/workflows/lean.yml)
[![PDF build](https://github.com/DannyExperiments/diamond-italian-square-mates/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/diamond-italian-square-mates/actions/workflows/pdf.yml)
[![DOI](https://img.shields.io/badge/DOI-10.5281%2Fzenodo.24639736-blue)](https://doi.org/10.5281/zenodo.24639736)

Can the transversals of a fixed diamond Italian square be assembled into an entire orthogonal mate? **A Latin mate exists exactly when the order is coprime to six. A mate with a negative entry exists at exactly those orders from seven onward.** At order five, four individual signed transversals exist. None can occur in a mate. There are exactly 240 ordered mates, all Latin.

[Read the paper (PDF)](paper/main.pdf) · [Full proof](proof/PROOF.md) · [LaTeX source](paper/main.tex) · [Original fixed-diamond question, §8](https://arxiv.org/html/2606.25884v1#S8)

## Five disjoint layers make one mate

![Five colored permutation layers lift from a five-by-five board. Lowering them covers all 25 cells exactly once.](figures/guide.gif)

At order five, label the rows and columns in physical order by 0, 4, 1, 3 and 2. In folded coordinates (u,v), each plane t consists of the five cells with v = 2u + t modulo five. At physical cell (2,3), for instance, the folded labels are (1,3), so plane 1 occupies that cell. Every cell has exactly one label, giving a full Latin square. The proof shows why each plane also has inner product one with every signed plane of the diamond. [Illustrated guide and offline controls](figures/README.md)

## Why the constructions work

Folding a cycle converts neighboring diamond layers into two modular diagonals. Each affine plane crosses both diagonals exactly once. Successive signed inner products therefore add to two, and the first is one, forcing all of them to be one. A change supported on a directed triangle and its reversal preserves those products and introduces a negative entry at every eligible order from 17 onward. Direct certificates handle 7, 11 and 13.

Two independent exact searches handle the exceptional order five. One works with interlacing triangles and binary cell masks. The other tries all 8,568 multisets of five transversal planes, allowing repeated planes. Only two have the necessary all-ones sum, and each admits all 120 layer orders.

[Replay](REPRODUCIBILITY.md) · [Evidence by claim](CLAIMS_EVIDENCE_MATRIX.md) · [Prior work](audits/PRIORITY.md) · [Formalized lemmas](formalization/README.md) · [AI disclosure](AI_DISCLOSURE.md)

Internally reviewed, not peer reviewed. The theorem concerns a specified diamond. Problem 8.1 of the source concerns unrestricted pairs of Italian squares.
