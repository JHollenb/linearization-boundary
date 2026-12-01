import Lean

namespace LinearizationBoundary

open Lean.Grind

section Ring
variable {R : Type} [CommRing R]

private def sumOn {ι : Type} : List ι → (ι → R) → R
  | [], _ => 0
  | i :: rest, f => f i + sumOn rest f

private theorem sum_zero {ι : Type} (l : List ι) : sumOn l (fun _ => (0 : R)) = 0 := by
  induction l with
  | nil => rfl
  | cons i is ih =>
    simp only [sumOn, ih]
    grind

private theorem sum_add {ι : Type} (l : List ι) (f g : ι → R) :
    sumOn l (fun i => f i + g i) = sumOn l f + sumOn l g := by
  induction l with
  | nil =>
    simp only [sumOn]
    grind
  | cons i is ih =>
    simp only [sumOn, ih]
    grind

private theorem sum_scale {ι : Type} (l : List ι) (f : ι → R) (z : R) :
    sumOn l (fun i => z * f i) = z * sumOn l f := by
  induction l with
  | nil =>
    simp only [sumOn]
    grind
  | cons i is ih =>
    simp only [sumOn, ih]
    grind

private theorem sum_swap {ι : Type} (l m : List ι) (f : ι → ι → R) :
    sumOn l (fun i => sumOn m (f i)) = sumOn m (fun j => sumOn l (fun i => f i j)) := by
  induction l with
  | nil => simp only [sumOn, sum_zero]
  | cons i is ih =>
    simp only [sumOn, sum_add]
    rw [ih]

def gramForm {ι : Type} (l : List ι) (Q : ι → ι → R) (u v : ι → R) : R :=
  sumOn l (fun i => sumOn l (fun j => u i * Q i j * v j))

private theorem form_left_add {ι : Type} (l : List ι) (Q : ι → ι → R) (u v w : ι → R) :
    gramForm l Q (fun i => u i + v i) w = gramForm l Q u w + gramForm l Q v w := by
  unfold gramForm
  have e (i j : ι) : (u i + v i) * Q i j * w j = u i * Q i j * w j + v i * Q i j * w j := by grind
  simp only [e, sum_add]

private theorem form_right_add {ι : Type} (l : List ι) (Q : ι → ι → R) (u v w : ι → R) :
    gramForm l Q u (fun i => v i + w i) = gramForm l Q u v + gramForm l Q u w := by
  unfold gramForm
  have e (i j : ι) : u i * Q i j * (v j + w j) = u i * Q i j * v j + u i * Q i j * w j := by grind
  simp only [e, sum_add]

private theorem form_left_scale {ι : Type} (l : List ι) (Q : ι → ι → R) (u v : ι → R) (z : R) :
    gramForm l Q (fun i => z * u i) v = z * gramForm l Q u v := by
  unfold gramForm
  have e (i j : ι) : (z * u i) * Q i j * v j = z * (u i * Q i j * v j) := by grind
  simp only [e, sum_scale]

private theorem form_right_scale {ι : Type} (l : List ι) (Q : ι → ι → R) (u v : ι → R) (z : R) :
    gramForm l Q u (fun i => z * v i) = z * gramForm l Q u v := by
  unfold gramForm
  have e (i j : ι) : u i * Q i j * (z * v j) = z * (u i * Q i j * v j) := by grind
  simp only [e, sum_scale]

private theorem form_symmetric {ι : Type} (l : List ι) (Q : ι → ι → R)
    (hq : ∀ i j, Q i j = Q j i) (u v : ι → R) :
    gramForm l Q u v = gramForm l Q v u := by
  unfold gramForm
  rw [sum_swap]
  have e (i j : ι) : u j * Q j i * v i = v i * Q i j * u j := by rw [hq j i]; grind
  simp only [e]

/-- Use the list of all indices of Fin r to obtain the r-by-r matrix statement. -/
theorem two_copy_gram_identity {ι : Type} (l : List ι) (Q : ι → ι → R)
    (hq : ∀ i j, Q i j = Q j i) (u v : ι → R) (z : R) (hz : z*z = -1) :
    gramForm l Q (fun i => u i + z*v i) (fun i => u i - z*v i) =
      gramForm l Q u u + gramForm l Q v v := by
  have hb : (fun i => u i - z*v i) = (fun i => u i + (-z)*v i) := by
    funext i
    grind
  rw [hb]
  simp only [form_left_add, form_right_add, form_left_scale, form_right_scale]
  rw [form_symmetric l Q hq v u]
  grind

def twoCopy {ι : Type} (z : R) (uv : (ι → R) × (ι → R)) : (ι → R) × (ι → R) :=
  (fun i => uv.1 i + z*uv.2 i, fun i => uv.1 i - z*uv.2 i)

def twoCopyInverse {ι : Type} (z half : R) (ab : (ι → R) × (ι → R)) :
    (ι → R) × (ι → R) :=
  (fun i => half*(ab.1 i+ab.2 i), fun i => -z*half*(ab.1 i-ab.2 i))

/-- The scalar block determinant and the coordinatewise two-sided inverse. -/
theorem two_copy_map_invertible_iff_unit {ι : Type} (z half : R) (hz : z*z = -1)
    (h₂ : 2*half = 1) :
    (1 * (-z) - 1*z = -2*z) ∧
    (∀ uv : (ι → R) × (ι → R), twoCopyInverse z half (twoCopy z uv) = uv) ∧
    (∀ ab : (ι → R) × (ι → R), twoCopy z (twoCopyInverse z half ab) = ab) := by
  refine ⟨by grind, ?_, ?_⟩
  · intro uv
    apply Prod.ext <;> funext i <;> simp only [twoCopy,twoCopyInverse]
    all_goals grind
  · intro ab
    apply Prod.ext <;> funext i <;> simp only [twoCopy,twoCopyInverse]
    all_goals grind

/-- Surjectivity on a scalar block also forces 2 to be a unit. -/
theorem two_copy_scalar_surjective_iff_unit (z : R) (hz : z*z = -1) :
    (∀ a b : R, ∃ u v : R, u+z*v=a ∧ u-z*v=b) ↔ (∃ half : R, 2*half=1) := by
  constructor
  · intro onto
    obtain ⟨u,v,ha,hb⟩ := onto 1 0
    exact ⟨z*v,by grind⟩
  · rintro ⟨half,h₂⟩ a b
    exact ⟨half*(a+b), -z*half*(a-b), by grind, by grind⟩

theorem dyadic_kernel_characterization (z u v : R) (hz : z*z = -1) :
    (u+z*v = 0 ∧ u-z*v = 0) ↔ (2*v = 0 ∧ u = -z*v) := by
  constructor
  · rintro ⟨ha,hb⟩
    have hu : u = -z*v := by
      calc
        u = (u+z*v)-z*v := by grind
        _ = -z*v := by rw [ha]; grind
    have h : z*(2*v) = 0 := by grind
    have cancel : z*(z*(2*v)) = z*0 := congrArg (fun x => z*x) h
    exact ⟨by grind, hu⟩
  · rintro ⟨hv,rfl⟩
    have h : z*(2*v) = z*0 := congrArg (fun x => z*x) hv
    exact ⟨by grind, by grind⟩

def displaced (τ : R → R) (x h : R) : R :=
  (x+h)*τ (x+h)-x*τ x-h*τ h

theorem maximal_real_quadrature_identity
    (τ : R → R) (add : ∀ x y, τ (x+y) = τ x+τ y)
    (mul : ∀ x y, τ (x*y) = τ x*τ y) (inv : ∀ x, τ (τ x) = x)
    (x h t w a b : R) (ht : τ t = -t) (ht2 : t*t = 2+w)
    (ha : τ a = a) (hb : τ b = b) (dec : x*τ h = a+t*b) :
    displaced τ x h = 2*a ∧ displaced τ x (t*h) = -2*(2+w)*b := by
  have other : τ x*h = a-t*b := by
    have h' := congrArg τ dec
    rw [mul,inv,add,mul,ha,ht,hb] at h'
    grind
  constructor
  · unfold displaced
    rw [add]
    grind
  · unfold displaced
    rw [add,mul,ht]
    grind
end Ring

theorem ramified_squaring_threshold (d m : Nat) : 2*m > d+m ↔ m ≥ d+1 := by
  omega

/-- Each coefficient in a dyadic quotient has exactly two elements killed by 2. -/
theorem dyadic_coefficient_choices (e v : Nat) (h : v < 2^(e+1)) :
    (2*v) % 2^(e+1) = 0 ↔ v = 0 ∨ v = 2^e := by
  have hp : 0 < 2^e := Nat.pow_pos (by decide)
  rw [Nat.pow_succ, Nat.mul_comm (2^e) 2, Nat.mul_mod_mul_left] at *
  by_cases hv : v < 2^e
  · rw [Nat.mod_eq_of_lt hv]
    omega
  · have le : 2^e ≤ v := by omega
    rw [Nat.mod_eq_sub_mod le, Nat.mod_eq_of_lt (by omega : v-2^e < 2^e)]
    omega

/-- Enumerate the two possible choices independently in each coefficient. -/
def dyadicChoices (e : Nat) : Nat → List (List Nat)
  | 0 => [[]]
  | n+1 => (dyadicChoices e n).map (0 :: ·) ++ (dyadicChoices e n).map (2^e :: ·)

theorem dyadic_choices_exact (e n : Nat) (xs : List Nat) :
    xs ∈ dyadicChoices e n ↔ xs.length = n ∧ ∀ v ∈ xs, v=0 ∨ v=2^e := by
  induction n generalizing xs with
  | zero => cases xs <;> simp [dyadicChoices]
  | succ n ih =>
    cases xs with
    | nil => simp [dyadicChoices]
    | cons v xs =>
      simp [dyadicChoices,ih]
      grind

private theorem prepend_nodup (v : Nat) (xs : List (List Nat)) (h : xs.Nodup) :
    (xs.map (v :: ·)).Nodup := by
  induction xs with
  | nil => simp
  | cons a xs ih =>
    rw [List.nodup_cons] at h
    rw [List.map_cons,List.nodup_cons]
    refine ⟨?_,ih h.2⟩
    intro mem
    obtain ⟨b,hb,eq⟩ := List.mem_map.mp mem
    have eq' : b=a := (List.cons.inj eq).2
    exact h.1 (eq' ▸ hb)

theorem dyadic_choices_nodup (e n : Nat) : (dyadicChoices e n).Nodup := by
  induction n with
  | zero => simp [dyadicChoices]
  | succ n ih =>
    rw [dyadicChoices,List.nodup_append]
    refine ⟨prepend_nodup _ _ ih, prepend_nodup _ _ ih, ?_⟩
    intro a ha b hb equal
    obtain ⟨xs,_,ea⟩ := List.mem_map.mp ha
    obtain ⟨ys,_,eb⟩ := List.mem_map.mp hb
    have heads : (0 : Nat) = 2^e := (List.cons.inj (ea.trans (equal.trans eb.symm))).1
    have positive : 0 < 2^e := Nat.pow_pos (by decide)
    omega

theorem dyadic_kernel_cardinality (e n : Nat) : (dyadicChoices e n).length = 2^n := by
  induction n with
  | zero => rfl
  | succ n ih =>
    simp only [dyadicChoices,List.length_append,List.length_map,ih,Nat.pow_succ]
    omega

/-- The clipped valuation, given by the greatest tested exponent dividing x. -/
def clippedVal (p : Int) : Nat → Int → Nat
  | 0, _ => 0
  | n+1, x => if p^(n+1) ∣ x then n+1 else clippedVal p n x

/-- For prime p this subtracts the clipped p-adic valuation, including x=y. -/
def logFidelity (p : Int) (depth : Nat) (x y : Int) : Nat :=
  depth - clippedVal p depth (y-x)

private theorem val_le (p : Int) (n : Nat) (x : Int) : clippedVal p n x ≤ n := by
  induction n with
  | zero => simp [clippedVal]
  | succ n ih =>
    unfold clippedVal
    split <;> omega

private theorem div_previous (p x : Int) (n : Nat) (h : p^(n+1) ∣ x) : p^n ∣ x := by
  exact Int.dvd_trans (by rw [Int.pow_succ]; exact Int.dvd_mul_right _ _) h

private theorem div_lower (p x : Int) (j n : Nat) (low : j ≤ n) (h : p^n ∣ x) : p^j ∣ x := by
  induction n with
  | zero =>
    have equality : j=0 := by omega
    rwa [equality]
  | succ n ih =>
    by_cases equality : j=n+1
    · rwa [equality]
    · exact ih (by omega) (div_previous p x n h)

/-- The clipped valuation recognizes every divisibility cut up to the depth. -/
theorem clippedVal_spec (p x : Int) (j n : Nat) (low : j ≤ n) :
    j ≤ clippedVal p n x ↔ p^j ∣ x := by
  induction n with
  | zero =>
    obtain rfl : j=0 := by omega
    simp [clippedVal]
  | succ n ih =>
    by_cases h : p^(n+1) ∣ x
    · simpa [clippedVal,h] using (show j ≤ n+1 ↔ p^j ∣ x from
        ⟨fun _ => div_lower p x j (n+1) low h, fun _ => low⟩)
    · simp only [clippedVal,if_neg h]
      by_cases equality : j=n+1
      · subst j
        have bound := val_le p n x
        exact ⟨fun absurd => False.elim (by omega), fun divisible => False.elim (h divisible)⟩
      · exact ih (by omega)

private theorem depth_zero (p : Int) (n : Nat) (x y : Int) (h : p^n ∣ y-x) :
    logFidelity p n x y = 0 := by
  cases n with
  | zero => simp [logFidelity,clippedVal]
  | succ n => simp [logFidelity,clippedVal,h]

private theorem depth_next (p : Int) (n : Nat) (x y : Int) (h : ¬p^(n+1) ∣ y-x) :
    logFidelity p (n+1) x y = logFidelity p n x y+1 := by
  have limit := val_le p n (y-x)
  simp only [logFidelity,clippedVal,if_neg h]
  omega

private theorem valuation_neg (p : Int) (n : Nat) (x : Int) :
    clippedVal p n (-x) = clippedVal p n x := by
  induction n with
  | zero => rfl
  | succ n ih => simp [clippedVal, Int.dvd_neg, ih]

/-- Symmetry, zero diagonal, and the strong triangle inequality at depth e-k. -/
theorem ultrametric_log_fidelity (p : Int) (e k : Nat) (x y z : Int) :
    logFidelity p (e-k) x y = logFidelity p (e-k) y x ∧
    logFidelity p (e-k) x x = 0 ∧
    logFidelity p (e-k) x z ≤ max (logFidelity p (e-k) x y) (logFidelity p (e-k) y z) := by
  refine ⟨?_, ?_, ?_⟩
  · have neg : y-x = -(x-y) := by omega
    simp [logFidelity, neg, valuation_neg]
  · apply depth_zero
    simp
  · generalize e-k = n
    induction n with
    | zero => simp [logFidelity,clippedVal]
    | succ n ih =>
      by_cases h : p^(n+1) ∣ z-x
      · simp [depth_zero p (n+1) x z h]
      · rw [depth_next p n x z h]
        by_cases hxy : p^(n+1) ∣ y-x
        · have hyz : ¬p^(n+1) ∣ z-y := by
            intro hyz
            apply h
            have add := Int.dvd_add hxy hyz
            have eq : y-x+(z-y)=z-x := by omega
            rwa [eq] at add
          rw [depth_zero p (n+1) x y hxy,depth_next p n y z hyz]
          rw [depth_zero p n x y (div_previous p _ n hxy)] at ih
          omega
        · rw [depth_next p n x y hxy]
          by_cases hyz : p^(n+1) ∣ z-y
          · rw [depth_zero p (n+1) y z hyz]
            rw [depth_zero p n y z (div_previous p _ n hyz)] at ih
            omega
          · rw [depth_next p n y z hyz]
            omega

end LinearizationBoundary
