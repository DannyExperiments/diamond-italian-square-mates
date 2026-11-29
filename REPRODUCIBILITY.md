# Reproduce the finite results

With stock Python 3.9 or later, run `sh verification/replay.sh` at the repository root. The first program checks every line along all three axes and every ordered pair of planes against the fixed diamond, for the Latin and signed certificates when they apply through order 67. It also performs an exhaustive monotone-triangle census at order five and rejects a deliberately altered example. The second program enumerates plane multisets with repetition and checks their possible orders. Both programs compare their results with recorded values.

To inspect a single output, run `python3 -IB verification/order_five_recount.py` or `python3 -IB verification/check_construction.py object/construction.json --limit 67`. The expected outputs are in [receipts](receipts/). See the [Lean instructions](formalization/README.md) for the two separately formalized lemmas and [PDF build](paper/BUILD.md) for the manuscript.
