# Partial Lean verification

Lean 4 checks the boundary-route inequality in the proof. If a route passes through a boundary face, feasibility bounds its incoming and outgoing costs and the two extremal arrays agree there. The formalized arithmetic shows that such a route cannot improve the clipped entry. The grid feasibility bounds and the concavity argument reducing routes to six axis orders are proved in the manuscript.

Run `lean -DwarningAsError=true Boundary.lean` here with the toolchain in `lean-toolchain`. Compare the output with `../receipts/lean-axioms.txt`.
