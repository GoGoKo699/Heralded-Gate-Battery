# Reproduce the finite checks

From the repository root, run the verifier with Python 3 and NumPy.

```bash
python3 -m pip install numpy
python3 verification/verify.py
python3 verification/verify_finite_frontier.py
python3 verification/verify_instrument.py --trials 30
```

| Case | Check |
| --- | --- |
| Qubit bit flip, ladder widths 0 through 12 | Enumerates all feasible residual support sets using exact rational arithmetic. Compares the maximum support ratio with the parity-chain formula and checks the Gram matrices for its attaining profiles. |
| Qubit rotations, ladder width 2 | Constructs the optimal profiles for four rotation angles and checks the two sector witnesses that certify the upper bound on success. |
| Qutrit Fourier gate, ladder width 4 | Checks that the center is the only allowed residual energy at the smallest feasible width. Verifies the optimum $`3/(1+2\sqrt{2})^2`$ by combining two outer-sector witnesses and checks the symmetric attaining profile in all three active sectors. |
| Qutrit Fourier gate on an integer ladder | Checks every Gram matrix of each ramped construction and compares the attained failure with the finite converse. The reference coefficient is $`2\sqrt{2}`$. |
| Qutrit Fourier gate on a rank-two spectrum | Uses integer-pair charge labels for the distinct energies $`a+\sqrt{2}b`$. Checks every relevant sector of boxes with sides 3, 5, and 12 and verifies the interior count $`(M-2)^2`$ for side $`M`$. |

The script uses selected bit-flip, rotation, ladder and rank-two instances to assemble each success contraction and its full unitary dilation on a two-dimensional degenerate flag. It checks energy conservation and unitarity on the full joint space. It also applies the dilation to half of a maximally entangled pair, verifies the accepted state against the intended gate tensored with the residual battery state, and checks that the accepted Choi matrix has the required success weight. The failure branch is checked for its input-independent total probability.

The subset enumeration uses exact fractions. The Gram matrices, Choi matrices and unitary dilations use floating-point arithmetic. The large-width examples illustrate convergence of the proved bounds.

## Joint bit-flip frontier

The frontier verifier constructs the parity profiles for batteries of 5, 7 and
9 levels, checks their feasibility, and compares the objective against the
supporting coefficients for both parity paths. The instrument verifier
independently forms the conserving unitary with a two-state flag. It checks
the accepted Choi operator and the Pauli probabilities of the flag-discarded
channel after composing with the ideal bit flip. It also compares the attained
half-diamond error against the frontier at 219 failure values. The exact proof
supplies the claims on all failure values, including the smooth segments and
the parity window. [Qubit bit-flip tradeoff](../science/qubit-x-tradeoff.md)

## One battery for parallel gates

From the repository root run `python3 verification/check_extension.py`. The [script](check_extension.py) checks finite instances of the [argument](../science/extension.md). Its assertions do not certify the general theorem.
