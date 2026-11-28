# Reproducibility

Run from the candidate root with Python 3.9 or later, with assertions enabled.

    sh verification/replay.sh

The source-packet reproducer exhaustively enumerates feasible arrays through order 4, identifies the irreducibles from the finite lattice, and confirms agreement with the formula, recognition test, and parameter order. For orders 5 through 7 it compares clipped six-path values with Dijkstra distances on the reweighted full grid and checks that distinct labels yield distinct arrays. A separate Bellman–Ford check compares clipped values through order 5 and prints examples where the unrestricted path distance differs before clipping.

The [replay receipts](receipts/) record local output. The complete argument for arbitrary positive order is in the [proof](proof/PROOF.md). See [manuscript build instructions](paper/BUILD.md) and [checksum manifest](SHA256SUMS.txt).
