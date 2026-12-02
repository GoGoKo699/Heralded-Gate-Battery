# From Watrous to exact heralded gates

An energy-conserving device can raise or lower a system's energy by drawing
the difference from a battery. If the input is a superposition of energies,
the device also has to preserve the coherence between those alternatives.
This project studies when a finite battery can do both in a branch announced
by a classical success flag.

The single educational anchor is **John Watrous, *The Theory of Quantum
Information*, Cambridge University Press, 2018**. The section numbers below
refer to the author's [2018 prepublication manuscript](https://cs.uwaterloo.ca/~watrous/TQI/).
Its [front matter and table of contents](https://cs.uwaterloo.ca/~watrous/TQI/TQI.frontmatter.pdf)
identify the draft and link the section numbers to the printed pages.

| Project concept | Targeted reading | Project connection |
|---|---|---|
| Spectral and operator inequalities | [Sections 1.1.2–1.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.1.pdf) | An energy eigenspace is a spectral subspace. Compare operators by testing the quadratic form of their difference. |
| System, battery and external reference | [Sections 2.1.2–2.1.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Density operators include mixed battery inputs. An untouched register can purify that battery or represent entanglement with the unknown system input. These two registers have different roles. |
| Accepted map and its dilation | [Sections 2.2.1–2.2.2 and 2.3.1–2.3.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | Trace the environment out of a Stinespring representation, or keep an outcome label as the success flag. The accepted map is completely positive and trace-nonincreasing. |
| Exact success on all inputs | [Sections 2.2.2–2.2.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) | A unitary channel has a rank-one Choi operator. The branch with Choi operator proportional to it has a single output gate and an input-independent residual state in a success dilation. |
| Deterministic channel error | [Sections 3.3.2–3.3.3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf) | The completely bounded trace norm tests deterministic channels even on inputs entangled with an external reference. It gives a distinct task from demanding a branch proportional to a unitary channel. |
| Classical and quantum coherence costs | [Sections 5.1.1, 5.2.1–5.2.2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.5.pdf) | The energy distribution of a pure battery has Shannon entropy. Energy dephasing and quantum relative entropy extend the accounting to mixed and degenerate batteries. |

## Translate the channel model

Watrous writes a map as a sum of Kraus terms, with a channel preserving trace.
The project conditions on the success label and keeps its probability in the
map. For a target gate $`U`$ and success probability $`s`$, its accepted map is

```math
\Phi_{\mathrm{succ}}(X)=sUXU^\dagger.
```

The unnormalized Choi operator is
$`s\mathrm{vec}(U)\mathrm{vec}(U)^\dagger`$. A Kraus
representation writes it as a sum of positive rank-one terms. Every nonzero
Kraus operator must therefore be proportional to $`U`$. In a dilation,
the scalar factors give one unnormalized state of the residual registers.
This state cannot record whether the gate was applied to one input energy
or another. The same map identity ensures acceptance and correct action when
an external reference remains untouched.

The new constraint comes from demanding the same dilation preserve each
eigenspace of total energy. At total energy $`t`$, the component of the
system input with energy $`h_i`$ pairs with battery energy
$`t-h_i`$. Apply the same reasoning after the gate. Comparing the two
Gram matrices asks whether the desired output component can be obtained by
a contraction. The [sector-filter proof](../science/sector-filter.md) derives
that condition and shows how feasible contractions combine into one
energy-preserving instrument.

## Compare accepted and flag-discarded channels

For the [qubit bit-flip tradeoff](../science/qubit-x-tradeoff.md), keep the
success probability in the exact accepted map and add the failure map to
obtain the flag-discarded channel. Use the Choi representation from
Sections 2.2.2–2.2.3 and trace-norm state discrimination from Section 3.1.1
to test the discarded channel on a Bell pair. The overlap with the target
Bell vector bounds the half-diamond error from below.

The sector construction saturates that bound. Prepare one battery coherent
within each parity and use the same two-state flag for both parities.
Correct flips and boundary misses then have different battery parities, and
the error channel is a mixture of Pauli conjugations. The Bell outputs
distinguish those conjugations, while the diamond norm triangle inequality
gives the matching upper bound. [Watrous, Chapter 2](https://cs.uwaterloo.ca/~watrous/TQI/TQI.2.pdf) · [Watrous, Chapter 3](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf)

## Translate the coherence measure

Let $`\Delta_B`$ remove off-diagonal blocks between distinct battery
energies and retain all entries within a degenerate energy eigenspace. The
initial battery cost is

```math
C(\rho_B)=D(\rho_B\|\Delta_B(\rho_B))
=S(\Delta_B(\rho_B))-S(\rho_B).
```

For a pure battery and energy probabilities $`p_E`$, the dephased state
has nonzero eigenvalues $`p_E`$, so this cost is
$`-\sum_E p_E\log_2 p_E`$. For a mixed battery, measuring the energy
only yields a classical distribution. Its entropy alone cannot give a
coherence lower bound. The [rank and coherence proof](../science/rank-law.md)
uses the operator-valued sector inequality for a purification to address
this distinction.

Start with the [worked bit flip](TUTORIAL.md), follow the
[30 milestones](MILESTONES.md) for the full sequence, or go to the
[model](../science/model.md) for definitions and theorem statements.
