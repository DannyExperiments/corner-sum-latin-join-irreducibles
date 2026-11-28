import Std
namespace CornerSum

/-- Any route via a boundary face, on which the extrema agree, hits the ceiling. -/
theorem boundaryRoute (lowP h lowB highB highX before after : Int)
    (cap : lowP ≤ h) (face : lowB = highB)
    (incoming : lowB - lowP ≤ before) (outgoing : highX - highB ≤ after) :
    min highX (h + before + after) = highX := by
  apply Int.min_eq_left
  omega

/-- Coordinates with a strict improvement cannot have an optimal boundary route. -/
theorem strictImprovement (lowP h common highX d before after : Int)
    (cap : lowP ≤ h) (incoming : common - lowP ≤ before)
    (outgoing : highX - common ≤ after) (improves : h + d < highX) :
    d < before + after := by omega

#print axioms boundaryRoute
#print axioms strictImprovement
end CornerSum
