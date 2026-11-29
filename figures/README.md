# The five-plane mate

The GIF in the main README projects the affine mate onto the physical order-five board, then lifts cells by their mate-plane index. Read the vertical dimension as a layer label. The colored squares show the mate, while the independent signed diamond provides the tests for orthogonality.

[Open the static animation](guide.gif). To rotate the board or change the layer spacing interactively, download [explore.html](explore.html) and open it in a browser. It runs offline.

**Worked cell.** With zero-based physical indices, row 2 and column 3 have folded labels 1 and 3 modulo 5. Their plane index is 3−2·1=1. The cells of this plane meet each physical row and column exactly once. When the planes are lowered, all 25 board cells are occupied once.

The GIF can be regenerated with `python3 figures/generate.py` in a Python environment with Pillow 10.1 or later. Verification of the mathematics uses only the Python standard library.
