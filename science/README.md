# Scientific account

An exact success flag must certify a gate on arbitrary input, including an input held jointly with an inaccessible reference. The outgoing battery on a successful run then has a fixed state independent of that input. Additive conservation translates this constraint into one inequality per total energy.

| Page | What it establishes |
|---|---|
| [Model and results](model.md) | Conservation law, reference-uniform success criterion, resource definitions, and theorem statements |
| [Energy-sector filter](sector-filter.md) | Exact finite optimization, converse, and construction of a unitary with a neutral flag |
| [Dimension and coherence](rank-law.md) | Matching asymptotic dependence on active rational rank, including arbitrary mixed batteries |
| [Integer ladder](ladder.md) | Sharp coefficient from total-energy cuts, an attaining profile, and three finite benchmarks |
| [Qubit bit-flip tradeoff](qubit-x-tradeoff.md) | Joint optimization of exact-success failure and flag-discarded diamond error, sharp finite frontiers, a conserving dilation and the asymptotic parity window |

Read the [attribution and comparisons](../references/RELATED_WORK.md) for the relation to deterministic approximate control. The [learning bridge](../learning/WATROUS_BRIDGE.md) covers the required channel methods, and the [verifier](../verification/README.md) reproduces finite examples.

## One battery for parallel gates

For a fixed gate of energy-shift rank r, [joint implementation](extension.md) of n copies with exact heralded success and small failure ε costs Θ((n/ε)ʳ) battery levels. The constants are uniform in the number of copies, including for mixed batteries.
