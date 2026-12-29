# A coherent term need not commute with the jumps

Let the Markov generator be the sum of the [optimally centered dissipator](dissipators.md) of rate ν and a fixed known commutator −i[H,·]. Choose the scalar in H so that its operator norm is at most Λ/2. Take Λ ≥ ν, T = 1/ν and the [same testers and microscopic norm bound](model.md), including adaptive contact times and protected references. For N ≥ 1 the universal signed gap and the minimax simulation distance are both of order

    min{1, N (ν/Λ)²}.

The constants do not depend on the system dimension. A Hamiltonian generated when recentering the jump operators counts towards the hypothesis.

## One witness against all bounded models

Prepare the variance-maximizing purification from the centered theorem. Its survival probability has derivative −ν for the target at zero. Indeed the commutator has zero expectation in the initial rank-one projector. The dissipator has diamond norm at most 2ν by the norm of the completely positive jump map and the anticommutator. The full generator has norm at most 3Λ. Its second-order semigroup remainder on a time h is at most 9Λ²h²/2 by the integral remainder and channel contraction.

Set h = cν/Λ² with c a sufficiently small numerical constant. Target failure per survival projection is at least νh/2. At every surviving branch the projection restores the pure system-reference state and separates it from the bath. For a microscopic model, remove any environment-only motion and bound the amplitude leaving that subspace by Λh using Duhamel. Conditional failure is at most Λ²h², including after arbitrary bath history.

Perform m = min{N, floor((Λ/ν)²)} projections separated by h, save the first failure and ignore subsequent evolution. These projections occur before T. The target fails with probability at least 1−exp(−mνh/2) ≥ mνh/4, and microscopic failure is at most mΛ²h². Their difference gives the required universal bound.

## One simulator against all testers

The upper bound is trivial by enlarging the absolute constant if Λ/ν is bounded. Otherwise partition the horizon into J = floor(Λ²/(8ν²)) equal cells, of duration h = T/J between 8ν/Λ² and 16ν/Λ². Take Λ/ν ≥ 8 for definiteness. Use the interaction picture of H throughout and transform the controller at its actual branch times by the same known rotations. This preserves the tester class.

The rotated dissipator at time t has jumps M_a(t) and norm at most 2ν. For each cell take its **integral average**. Its completely positive jump part has Kraus operators L_b with Σ L_b†L_b ≤ ν I, since it is an average of maps with this bound. A finite list suffices by finite system dimension. Its anticommutator is the corresponding average as well. No centering of this new list is needed.

Use a fresh pure ancilla |0⟩ in that cell. Put V = Σ L_b ⊗ |b⟩⟨0| for orthogonal b distinct from 0, and use the constant interaction (V + V†)/√h in this picture. Its norm is at most √(ν/h) ≤ Λ/2. In the physical picture conjugate the interaction back and add H. This is one finite prescribed microscopic evolution with total strength at most Λ.

On an uninterrupted cell the first-order target expansion is identity plus h times the averaged dissipator, with remainder at most 2ν²h² by the integral equation and contraction. For the unitary model the first and all odd terms vanish after tracing out the ancilla by parity. The second-order double commutator equals h times the averaged dissipator. The remaining terms have diamond norm bounded by Σ_{j≥4} (2√(νh))^j/j! = O(ν²h²). Averaging here is essential since H can rotate the jumps on the much faster scale 1/Λ.

## The intervention cost

Insert the tester, retaining outcomes. In any cell with contacts compare each model to identity evolution in the interaction picture with the same tester. For the target the controlled discrepancy is O(νh) by time integration. For the simulator the same parity operation negates the interaction and commutes with the controls. The first surviving term is second order, giving O(νh) even with many contacts in the cell. In detail, in a finite feedback tree split at the union of potential event times, represent controls as channels on the record and system, and bound each order by the time simplex volume times the product of commutator norms. This estimate survives the operational limits of the model.

Use the [memory-only normal form](intervention_bounds.md#memory-only-controller-normal-form) to reveal whether the next cell has a contact before comparing its two evolutions. In a left-to-right hybrid with a common target past, the probabilities of this event sum to at most N since each path makes at most N contacts. Assign boundary contacts consistently to one side. The total discrepancy is therefore bounded by

    C (J ν²h² + N νh) ≤ C′(N+1) ν²/Λ².

Cap this by one and use N ≥ 1. The construction deliberately matches the first integrated term on each untouched cell. It establishes no exact zero-contact simulation in the presence of drift.

[Overview](../README.md) · [Original exact cells](dissipators.md)
