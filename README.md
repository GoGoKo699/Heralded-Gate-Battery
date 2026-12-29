# Heralded Gate Battery

**How large must a quantum battery be to implement a gate exactly whenever it reports success?**

An energy-conserving processor can attach a success flag to an otherwise energy-changing gate. On success the implemented channel is exactly $U(\cdot)U^\dagger$, including on inputs entangled with a reference. The battery is a supplied resource that may be consumed. The flag is energy-degenerate.

## One battery for parallel gates

For a fixed gate of energy-shift rank r, [joint implementation](science/extension.md) of n copies with exact heralded success and small failure ε costs Θ((n/ε)ʳ) battery levels. The constants are uniform in the number of copies, including for mixed batteries.

[Worked exercise](learning/MILESTONES.md) · [Finite check](verification/check_extension.py)

## Results

Let $r_U$ be the rational rank of the energy shifts used by the fixed gate $U$, and let $\varepsilon$ be the allowed failure probability. For arbitrary finite mixed batteries, the least dimension and the least relative entropy of energy coherence obey

```math
D_{\min}(\varepsilon)=\Theta_{H,U}(\varepsilon^{-r_U}),\qquad{}
C_{\min}(\varepsilon)=r_U\log_2(1/\varepsilon)+O_{H,U}(1).
```

The dimension exponent and logarithmic coherence coefficient are twice those of the deterministic approximate task at the same numerical tolerance. The distinction matters when the flag must certify that an unknown quantum input has undergone the target gate exactly. [Scientific guide](science/README.md) · [Related work](references/RELATED_WORK.md)

| Setting | Optimal result | Proof |
|---|---|---|
| Arbitrary finite spectrum | Positive-semidefinite optimization over incoming and outgoing battery energy profiles | [Energy-sector filter](science/sector-filter.md) |
| Arbitrary finite battery | Matching dimension and coherence rank laws | [Rank law](science/rank-law.md) |
| Ladder of levels from zero through $L$ | Leading scaled failure is the spectral diameter of the gate's energy-change operator | [Integer ladder](science/ladder.md) |
| Bit flip, qubit rotation and qutrit Fourier gate | Exact finite-width benchmarks and explicit attaining profiles | [Finite examples](science/ladder.md#exact-finite-benchmarks) |
| Qubit bit flip with one flagged instrument | Sharp tradeoff between heralding failure and half-diamond error at 5, 7 and 9 battery levels, and the asymptotic parity window | [Qubit bit-flip tradeoff](science/qubit-x-tradeoff.md) |

The bit-flip tradeoff combines this project's exact sector filter with the coherent-shift error analysis from Quantum-Control-Coherence. Achieving flag-discarded error of order inverse ladder size squared forces the failure probability of the same instrument to stay bounded away from zero. [Quantum-Control-Coherence](https://github.com/GoGoKo699/Quantum-Control-Coherence) · [Deterministic-error consequence](https://github.com/GoGoKo699/Quantum-Control-Coherence/blob/main/science/flagged-x-error.md)

## Construct the filter

1. Supply the system Hamiltonian and the target unitary in the energy basis. Optimize the two battery profiles with the finite program, or choose the explicit lattice-box or ladder profiles.
2. Prepare the initial battery from its profile. In each total-energy sector, use the target unitary's matrix entries and the two profiles to form the successful contraction. Complete that contraction with a failure branch using a degenerate flag.
3. Read the flag. On success, the gate has acted exactly on the system, and the residual battery is independent of the unknown input. The outgoing profile gives the success probability.

The proof charges initial battery dimension, energy coherence and, in the ladder model, the range of allowed battery levels. Sector implementations can require additional hardware controls, preparation time and gate synthesis. A flagged failure can disturb the data. [Construction and resource model](science/sector-filter.md)

## Learn and reproduce

- Start with [Watrous's *The Theory of Quantum Information* and the bridge](learning/WATROUS_BRIDGE.md), then work through [the bit-flip tutorial](learning/TUTORIAL.md) and the [30 milestones](learning/MILESTONES.md).
- Run the [verification scripts](verification/README.md) to reproduce finite optima, sector positivity, and the accepted and flag-discarded channels on reference-entangled inputs.
- Use the [reading guide](llms.txt) to locate the exact statements, proofs and assumptions.

## Purpose

This repository serves as a record of the work and a guide for the author's self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
