# Exact parallel gates from one energy store

Fix the Hamiltonian and unitary of the [dimension law](rank-law.md), use the sum Hamiltonian on n copies, and demand the product gate as a single exact success operation on arbitrary entangled inputs. The battery is consumed and the flag is neutral. For 0 < ε ≤ 1/4 the least dimension is Θ((n/ε)ʳ), uniformly in n. The exponent r is the rational rank for **one** gate. When r is zero no battery is needed. The result here concerns dimension.

## Construction

Use the integer coordinates of the active energy shifts in the one-gate proof. Let b bound the maximum absolute coordinate. A nonzero product transition moves by at most nb in each coordinate. Supply a uniform coherent superposition on a cube with L sites per direction. The desired residual vector has the same amplitudes on the cube trimmed by nb on every face and zero elsewhere. At each total energy every preimage of a retained output is in the initial cube. The [sector inequality](sector-filter.md) follows by compressing a unitary to those rows, with squared amplitude L^(−r). The success weight is (1−2nb/L)ʳ. Taking L ≥ 2rnb/ε with integer rounding suffices. Coordinate energies can be translated together.

## From a sector inequality to a walk

Call the incoming energy law p and the unnormalized successful law q. The sector filter applies to a mixed battery by purification. In each sector the positive difference has nonnegative diagonals both in the input basis and after conjugating by the target. For a fixed input i let μ_i draw the shift h_j−h_i with probability |U_ji|². For a fixed output j let ν_j draw h_i−h_j with the same weights, now summing over i. Checking the input and output diagonals at energies T−h_i and T−h_j gives

    p ≥ q ∗ μ,        q ≤ p ∗ ν.

Here μ and ν are independently chosen product-word displacement laws, obtained by convolving the corresponding one-site laws. The inequalities hold pointwise on the real line and survive arbitrary averaging of either choice. Each difference has mass at most ε. Consequently the total variation between p and p ∗ μ ∗ ν is at most ε. Iteration k = floor(1/(2ε)) times costs at most 1/2 by contraction. In particular the resulting distribution must still place at least half its mass on the original support.

## The drift fills r dimensions

Let v_ji denote the integer vector of h_j−h_i on each active edge. The means a_i = Σ_j |U_ji|² v_ji have uniform average zero, since the transition matrix is doubly stochastic and coordinate addition is consistent along paths. They span the coordinate space. Indeed a functional annihilating them induces a scalar potential on each connected component by summing the edge values along a path from one vertex. A cycle sums to zero by rational independence of the chosen generators. This potential equals its outgoing stochastic average. Every positive edge belongs to a directed cycle, since balanced incoming and outgoing weight precludes edges between distinct strongly connected components of the condensation graph. The maximum principle makes the potential constant on each component. The functional then vanishes on all active shifts, which span by definition.

Choose strictly positive input probabilities varying over a small affine r-dimensional box about uniform, so the induced mean varies with bounded density on a full-dimensional box in mean space (or its affine image). This is possible by a right inverse on the zero-sum tangent space. Fix uniform output probabilities for the reverse law, whose mean is zero. Conditional on the chosen probabilities, take all n inputs independently, all reverse outputs independently and use the same biases for all k iterations. Only after iterating do we mix over the box.

## Bounding an atom after mixing

Conditional on this bias the walk is the sum of L = nk independent copies of a bounded lattice variable Y of mean a. Its support consists of all differences of active shifts. It contains zero and spans r dimensions since zero belongs to the affine hull of the single shifts. All support weights are uniformly bounded below. Coordinate generators need not be primitive.

For a fixed mean the largest atom is O(L^(−r/2)). To see this, integrate the absolute Lth power of the characteristic function over the frequency torus. Select r independent support points u_j together with zero. Expanding the squared modulus yields a deficit at least a constant times Σ_j (1−cos(t·u_j)). The integer matrix with these rows sends uniform torus measure to uniform torus measure by surjectivity. Each one-dimensional Gaussian integral bound contributes O(L^(−1/2)).

Split into two nearly equal halves. To hit x, one half must deviate by at least half the distance from x to La. Sum over the atypical half using the bounded-variable tail inequality in each coordinate, and use the point bound for the other half. Including L=1 by increasing constants gives

    Pr(sum = x | a) ≤ C L^(−r/2) exp(−c ‖x−La‖²/L).

Averaging over the bounded density of a contributes another factor L^(−r/2). After convolution with p each atom therefore has mass at most C L^(−r), even if p spreads over several distinct cosets of the energy lattice. At least half the mass lies on the original support, forcing at least c Lʳ original energies. Degeneracy cannot save dimension.

The proof uses the two diagonal tests of the same Gram inequality, not a lower bound on an individual tensor-product transition. An entrywise argument would lose constants exponentially in n. The common bias in the mixture is essential to the spread estimate.

[Overview](../README.md) · [Single-gate analysis](rank-law.md)
