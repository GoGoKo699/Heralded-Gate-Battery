# Learning map for Heralded Gate Battery

The **11 background/preliminaries milestones** build the energy-conserving model, the exact accepted map and the battery cost measures. The **19 narrative/innovation milestones** connect the sector filter to the finite examples, the rational-rank laws and the sharp ladder constant. The extra space in the second phase reflects the different arguments needed for dimension, mixed-state coherence and a fixed battery spectrum.

The [Watrous bridge](WATROUS_BRIDGE.md) gives the verified source and the relevant sections of the single educational anchor. The [worked bit flip](TUTORIAL.md) follows one complete instance of the instrument. The [scientific model](../science/model.md) gives the exact assumptions and theorem statements.

## Background and preliminaries

### M01 Energy eigenstates

**Central question.** What labels a definite energy of the system or battery?

**Understanding target.** Identify an eigenvalue of a Hamiltonian and its eigenspace, including the case of more than one state at the same energy.

**Prerequisites.** None.

**Conceptual connection.** A sector depends on an energy value even when a basis within that eigenspace is chosen to display a matrix.

**Source.** [Model and theorem statements](../science/model.md).

### M02 Composite energy and degeneracy

**Central question.** How can two different basis vectors share one total energy?

**Understanding target.** Form the additive Hamiltonian of system and battery and list the pairs of energies with the same sum.

**Prerequisites.** M01.

**Conceptual connection.** Pairs sharing a sum can interfere within a sector. A total-energy-preserving operation can act independently on different sectors.

**Source.** [Model and theorem statements](../science/model.md).

### M03 Energy conservation

**Central question.** What does a conserving operation do to each eigenspace?

**Understanding target.** Relate commuting with the total Hamiltonian to a block-diagonal operation in its spectral decomposition.

**Prerequisites.** M01–M02.

**Conceptual connection.** This turns a global physical restriction into one condition per total energy.

**Source.** [Model and theorem statements](../science/model.md).

### M04 Pure batteries and energy distributions

**Central question.** What does an energy measurement retain about a coherent battery?

**Understanding target.** Compute probabilities from projections onto energy eigenspaces and distinguish those probabilities from the amplitudes of the pure state.

**Prerequisites.** M01–M02.

**Conceptual connection.** The acceptance proof uses projected norms while the physical construction requires coherence across the occupied energies.

**Source.** [Worked bit flip](TUTORIAL.md).

### M05 Mixed batteries and their purifications

**Central question.** How can a mixed battery be represented without granting extra control?

**Understanding target.** Distinguish purification of a mixed battery from operating on its purifying register.

**Prerequisites.** M04.

**Conceptual connection.** Carrying the inaccessible purifier through the proof keeps track of distinctions among batteries with the same measured energy distribution.

**Source.** [Watrous bridge and section pointers](WATROUS_BRIDGE.md).

### M06 Quantum operations and flags

**Central question.** What operation describes one successful branch of an instrument?

**Understanding target.** Interpret a completely positive, trace-nonincreasing map and use its output trace to obtain the probability of the flag.

**Prerequisites.** M03–M05.

**Conceptual connection.** The flag is neutral under energy evolution, so keeping its value respects the symmetry used to define the sectors.

**Source.** [Watrous bridge and section pointers](WATROUS_BRIDGE.md).

### M07 Exact action with a reference

**Central question.** What does it mean to implement a gate even on part of an entangled state?

**Understanding target.** Read equality between the successful map and the target unitary channel scaled by a constant as a statement on every system and reference input.

**Prerequisites.** M05–M06.

**Conceptual connection.** Testing isolated energy eigenstates cannot establish preservation of their coherence with the reference.

**Source.** [Model and theorem statements](../science/model.md).

### M08 Choi rank and common residual state

**Central question.** Why must the battery residue have the same state on all accepted inputs?

**Understanding target.** Use the rank-one Choi operator of the target unitary to show that the successful Kraus operators are scalar multiples of the same gate.

**Prerequisites.** M06–M07.

**Conceptual connection.** The common residual vector allows one pair of battery profiles to describe all exact accepted transitions simultaneously.

**Source.** [Watrous bridge and section pointers](WATROUS_BRIDGE.md).

### M09 Gram matrices and contractions

**Central question.** When can prescribed output vectors be reached by a contraction?

**Understanding target.** Compare the squared norm of every input combination with the norm of the corresponding output combination and express the difference by a positive semidefinite matrix.

**Prerequisites.** M01–M03.

**Conceptual connection.** Testing combinations is essential once one gate matrix has several nonzero entries in a row or column.

**Source.** [Sector filter](../science/sector-filter.md).

### M10 Energy coherence entropy

**Central question.** What does initial coherence cost measure for pure and mixed batteries?

**Understanding target.** Read the increase of von Neumann entropy under energy dephasing, and distinguish it from the entropy of measured energy for a mixed state.

**Prerequisites.** M04–M05.

**Conceptual connection.** Coherence inside a degenerate energy subspace cannot substitute for coherence between distinct energies in the gate model.

**Source.** [Watrous bridge and section pointers](WATROUS_BRIDGE.md).

### M11 The resource question

**Central question.** Which resources and guarantees are varied in the problem?

**Understanding target.** Describe the fixed system Hamiltonian and gate, the initial battery dimensions and energy coherence, and the uniform probability of exact success under the invariant flag.

**Prerequisites.** M01–M10.

**Conceptual connection.** The model distinguishes exact accepted action, the probability of failure and deterministic gate approximation before any bounds are compared.

**Source.** [Model and theorem statements](../science/model.md).

## Narrative and innovation

### M12 Active energy shifts

**Central question.** Which battery shifts does the gate actually need?

**Understanding target.** Use a nonzero matrix element of the gate in an energy basis to identify the corresponding required energy change in the battery.

**Prerequisites.** M01–M03, M11.

**Conceptual connection.** The support of the gate selects shifts. A spectral gap that the gate never uses places no direct requirement on the profile.

**Source.** [Sector filter](../science/sector-filter.md).

### M13 The two energy profiles

**Central question.** What is the difference between the initial profile and the successful profile?

**Understanding target.** Relate the first profile's unit mass to normalization and the second profile's smaller mass to the state-independent success probability.

**Prerequisites.** M04, M06, M08, M12.

**Conceptual connection.** Leaving the accepted profile unnormalized allows probability, coherence and sector contraction to be represented by one inequality.

**Source.** [Sector filter](../science/sector-filter.md).

### M14 The positive sector defect

**Central question.** How does one total-energy sector constrain every input superposition?

**Understanding target.** Build the diagonal initial profile Gram matrix and conjugate the outgoing one by the gate, and read positivity of their difference as the exact norm condition.

**Prerequisites.** M02–M03, M08–M09, M13.

**Conceptual connection.** A comparison of diagonal entries alone misses the output interference that is present for a generic gate.

**Source.** [Sector filter](../science/sector-filter.md).

### M15 From feasible profiles to an instrument

**Central question.** Why are the sector inequalities sufficient?

**Understanding target.** Construct the sector contraction on the supported input columns, explain why zero columns cause no obstruction, and add a complementary failure outcome.

**Prerequisites.** M06, M09, M14.

**Conceptual connection.** The contraction and its complement form one norm-preserving operation with a degenerate flag, so local feasibility is physically attainable in the model.

**Source.** [Sector filter](../science/sector-filter.md).

### M16 A qubit bit flip

**Central question.** Can a small battery flip an unknown, possibly entangled qubit exactly?

**Understanding target.** Track the four accepted transitions on the ladder of width four, compute success probability two-thirds and check that the residual battery is input independent. Then identify the two battery routes that can still contribute correct flips on failure.

**Prerequisites.** M06–M08, M12–M15.

**Conceptual connection.** The two opposite shifts meet in the same output battery state so the mechanism preserves superpositions.

**Source.** [Worked bit flip](TUTORIAL.md) and [accepted and failure sectors](../science/qubit-x-tradeoff.md#1-exact-reduction-and-a-physical-instrument).

### M17 Translation constraints for permutations

**Central question.** Why can a permutation be analyzed through translated sets?

**Understanding target.** Recognize when the sector matrices remain diagonal and use level sets of the success profile to reduce the optimum to a support-size ratio.

**Prerequisites.** M12–M16.

**Conceptual connection.** The bit-flip parity chains illustrate why every allowed output energy must be matched by several initial ones.

**Source.** [Integer ladder and finite examples](../science/ladder.md).

### M18 Rational rank of the shift family

**Central question.** How can real-valued energies require a lattice with more than one direction?

**Understanding target.** Distinguish rationally independent gaps from integer multiples of one gap, and identify the shift rank for the Fourier gate with energies zero, one and square-root two.

**Prerequisites.** M01, M12, M17.

**Conceptual connection.** The gap rank controls the number of coordinates in a lattice box even though physical energies themselves are real numbers.

**Source.** [Dimension and coherence laws](../science/rank-law.md).

### M19 Failure controls translation error

**Central question.** Which quantity makes shifted success profiles almost coincide?

**Understanding target.** Sum traces of the positive sector defects to obtain the total failure budget and use the nonzero gate entries to bound distances between corresponding profiles.

**Prerequisites.** M09, M12–M14, M18.

**Conceptual connection.** The scalar failure probability controls many translations at once because the device has to apply the full gate on success.

**Source.** [Dimension and coherence laws](../science/rank-law.md).

### M20 Independent shift differences

**Central question.** Why does comparing pairs of shifts preserve the required number of directions?

**Understanding target.** Use the zero weighted mean of active shifts from unitarity to see why their differences have the same rational rank.

**Prerequisites.** M12, M18–M19.

**Conceptual connection.** This connects the rank of shifts dictated by the gate to the translations actually compared in the sector proof.

**Source.** [Dimension and coherence laws](../science/rank-law.md).

### M21 Counting translated support

**Central question.** Why does a small translation error force a large battery?

**Understanding target.** Accumulate translation errors along independent directions and explain why many distinct translates must overlap the success support with noticeable probability.

**Prerequisites.** M13, M19–M20.

**Conceptual connection.** Summing the overlapping masses converts approximate translation invariance into a dimension lower bound.

**Source.** [Dimension and coherence laws](../science/rank-law.md).

### M22 A clipped lattice box

**Central question.** How does a finite battery meet the dimension lower bound in order?

**Understanding target.** Use a uniform profile on a lattice box and retain the output energies whose required input shifts all stay inside it.

**Prerequisites.** M14–M15, M18, M21.

**Conceptual connection.** The lost shell has a fraction of order the inverse side length, while the number of coherent input energies grows as a power of that side length.

**Source.** [Dimension and coherence laws](../science/rank-law.md).

### M23 Purifier blocks

**Central question.** What extra information is needed for a mixed-state coherence converse?

**Understanding target.** Keep the purifying register when comparing sector norms and read the energy-conditioned operator blocks as a classical and quantum state.

**Prerequisites.** M05, M10, M13–M14, M19.

**Conceptual connection.** Tracing the purifier out recovers the scalar profiles but loses exactly the side information needed to distinguish classical uncertainty from energy coherence.

**Source.** [Dimension and coherence laws](../science/rank-law.md).

### M24 Conditional entropy under translations

**Central question.** How can the translation estimate bound mixed-state coherence?

**Understanding target.** Identify the energy coherence with charge entropy conditioned on a purifier and follow the addition of uniform translation digits.

**Prerequisites.** M10, M20, M23.

**Conceptual connection.** Summing the error at geometrically increasing translation scales controls the entropy change while reaching the required number of shifts.

**Source.** [Dimension and coherence laws](../science/rank-law.md).

### M25 Matched coherence cost

**Central question.** Why does the same rank appear in the coherence law?

**Understanding target.** Connect the conditional entropy bound to the log of the lattice-box volume and use the pure uniform battery for the upper bound.

**Prerequisites.** M21–M24.

**Conceptual connection.** Dimension and coherence are separately optimized resources. Their matching rank coefficients here come from distinct versions of the translation argument.

**Source.** [Dimension and coherence laws](../science/rank-law.md).

### M26 Fixed width and coherent energy change

**Central question.** What replaces a dimension exponent when battery energies are fixed to a consecutive ladder?

**Understanding target.** Interpret the spectral diameter of the operator comparing input energy and energy after the gate as the separation of its extreme mean energy changes.

**Prerequisites.** M02, M11, M14, M16, M21.

**Conceptual connection.** Testing its extremizing vectors can determine a sharper constant than comparing individual gate entries.

**Source.** [Integer ladder and finite examples](../science/ladder.md).

### M27 A sharp ladder obstruction

**Central question.** How does a finite ladder limit the accepted probability?

**Understanding target.** Read the two extreme-input sector inequalities as comparisons between cumulative distributions and connect their summed difference to the extreme mean energy changes.

**Prerequisites.** M14, M19, M26.

**Conceptual connection.** The bounded span of total energies relates the amount of probability that can be lost to the largest separation of energy changes.

**Source.** [Integer ladder and finite examples](../science/ladder.md).

### M28 Ramps saturating the ladder constant

**Central question.** How can a long accepted profile approach the converse?

**Understanding target.** Explain how two shallow affine ramps and a plateau turn the sector defect into a slope times the energy-change operator, with local corrections at the corners.

**Prerequisites.** M15, M22, M26–M27.

**Conceptual connection.** Rising and falling ramps pay the two spectral extrema. Their total cost approaches the spectral diameter as the battery width grows.

**Source.** [Integer ladder and finite examples](../science/ladder.md).

### M29 Comparison and finite checks

**Central question.** What does the result change relative to deterministic gates, and what can a verifier establish?

**Understanding target.** Compute the Bell-test lower bound for the flag-discarded bit flip and explain why the Pauli construction attains it. Read the bit-flip, rank-two box and Fourier ladder checks as tests of specific constructions and certificates.

**Prerequisites.** M16–M17, M22, M25, M27–M28.

**Conceptual connection.** Choi rank controls the accepted gate. The diamond norm controls the flag-discarded gate. The bit-flip tradeoff constrains both guarantees on the same instrument, and supporting inequalities certify the sampled finite profiles.

**Source.** [Watrous bridge](WATROUS_BRIDGE.md#compare-accepted-and-flag-discarded-channels), [joint bit-flip frontier](../science/qubit-x-tradeoff.md), [related work](../references/RELATED_WORK.md) and [finite checks](../verification/README.md).

### M30 The complete gate resource account

**Central question.** How do the sector criterion, dimension law, coherence law and ladder constant fit together?

**Understanding target.** State which exact operational guarantee all four results share, identify the role of rational rank and of spectral diameter, and delimit the physical costs outside the model.

**Prerequisites.** M11–M29.

**Conceptual connection.** The model first determines what can be heralded exactly, the translation proof counts the required resources, and the fixed-width proof resolves the sharp constant under a more restrictive battery spectrum.

**Source.** [Model and theorem statements](../science/model.md).

## Apply the final milestone

**Why keep a common bias?** For a flip with shifts ±1, mix a length-L forward walk over one uniformly chosen coin bias. A given count j has probability binom(L,j) times the integral of xʲ(1−x)^(L−j), exactly 1/(L+1). Drawing a new bias at each step instead leaves a fair binomial peak of order 1/√L. The constant-bias mixture spreads over the full ballistic scale.

[Full derivation](../science/extension.md) · [Overview](../README.md)
