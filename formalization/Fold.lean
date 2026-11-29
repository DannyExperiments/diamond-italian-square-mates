import Std

namespace DiamondMates

/-- A plane with adjacent inner products summing to two and first product one
    is a transversal. Indices beyond the finite family carry no hypotheses. -/
theorem adjacentProducts (p : Nat → Int) (n : Nat) (base : p 0 = 1)
    (pairs : ∀ k, k + 1 < n → p k + p (k + 1) = 2) :
    ∀ k, k < n → p k = 1 := by
  intro k
  induction k with
  | zero => exact fun _ => base
  | succ k ih =>
    intro h
    have previous := ih (by omega)
    have adjacent := pairs k h
    omega

/-- Pairing a matrix with the directed triangle minus its transpose. -/
def tradePair {ι : Type} (e : ι → ι → Int) (a b c : ι) : Int :=
  e a b + e b c + e c a - e b a - e c b - e a c

theorem skewTradeOrthogonal {ι : Type} (e : ι → ι → Int)
    (symm : ∀ i j, e i j = e j i) (a b c : ι) : tradePair e a b c = 0 := by
  unfold tradePair
  rw [symm b a, symm c b, symm a c]
  omega

#print axioms adjacentProducts
#print axioms skewTradeOrthogonal
end DiamondMates
