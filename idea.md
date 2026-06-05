# Idea Development: Modular Subsequence GCD

## Initial Concept
Blends number theory (GCD, modular arithmetic) with combinatorial selection.

## Rejected Variants
1. Fixed-length subsequence (too similar to known problems).
2. Sum modulo constraint only (lacked depth).
3. Minimize GCD (less natural than maximization).

## Final Formulation
- Select any non-empty subsequence.
- Ensure sum ≡ 0 (mod m).
- Maximize the GCD of selected elements.
- Iterate over candidate GCDs (divisors of array elements).
- Use DP with state (current_sum_mod_m) for efficiency.