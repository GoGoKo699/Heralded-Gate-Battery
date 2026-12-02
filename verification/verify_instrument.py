"""Verify the conserving instrument for a heralded qubit bit flip."""

from __future__ import annotations

import argparse

import numpy as np


TOLERANCE = 2e-12
IDENTITY = np.eye(2)
BIT_FLIP = np.array([[0, 1], [1, 0]])
PAULIS = (
    IDENTITY,
    BIT_FLIP,
    np.array([[0, -1j], [1j, 0]]),
    np.diag([1, -1]),
)


def conserving_unitary(p: np.ndarray, h: np.ndarray) -> np.ndarray:
    """Build the joint unitary with flag, system, battery index order."""
    levels = len(p)
    dimension = 2 * levels
    success = np.zeros((dimension, dimension))
    failure = np.zeros_like(success)

    failure[0, 0] = 1
    failure[dimension - 1, dimension - 1] = 1
    for energy in range(1, levels):
        ground = energy
        excited = levels + energy - 1
        for input_index, output_index, input_level, output_level in (
            (ground, excited, energy, energy - 1),
            (excited, ground, energy - 1, energy),
        ):
            success_probability = h[output_level] / p[input_level] if p[input_level] else 0
            success_probability = min(1, success_probability)
            success[output_index, input_index] = np.sqrt(success_probability)
            failure[output_index, input_index] = np.sqrt(1 - success_probability)

    # The first column of flag blocks is the success/failure isometry.
    # In each energy sector the two Kraus blocks share one output permutation.
    return np.block([[success, -failure], [failure, success]])


def reduced_choi_outputs(unitary: np.ndarray, battery: np.ndarray) -> np.ndarray:
    """Propagate a normalized Bell state and the battery through the joint unitary."""
    levels = len(battery)
    # Flag |0>, the system/reference Bell state, and the supplied battery.
    # Initial ordering is flag, system, battery, reference.
    bell = np.eye(2).reshape(-1) / np.sqrt(2)
    input_blocks = np.einsum(
        "sr,tu,nm->snrtmu", bell.reshape(2, 2), bell.reshape(2, 2), battery
    ).reshape(4 * levels, 4 * levels)
    initial = np.zeros((8 * levels, 8 * levels), dtype=complex)
    initial[:4 * levels, :4 * levels] = input_blocks
    extended_unitary = np.kron(unitary, IDENTITY)
    output = (extended_unitary @ initial @ extended_unitary.conj().T).reshape(
        2, 2, levels, 2, 2, 2, levels, 2
    )
    # Diagonal flag blocks are the two outcomes. Trace their batteries.
    flag_blocks = [output[flag, :, :, :, flag] for flag in range(2)]
    return np.stack([np.einsum("snrtnu->srtu", block).reshape(4, 4) for block in flag_blocks])


def verify_profile(p: np.ndarray, h: np.ndarray) -> float:
    """Check physical attainability and return the verified half-diamond error."""
    p = np.asarray(p, dtype=float)
    h = np.asarray(h, dtype=float)
    levels = len(p)
    if p.ndim != 1 or levels < 2:
        raise ValueError("A ladder must have at least two levels.")
    np.testing.assert_equal(p.shape, h.shape)
    np.testing.assert_allclose(p.sum(), 1, atol=TOLERANCE, rtol=0)
    np.testing.assert_allclose(p, p[::-1], atol=TOLERANCE, rtol=0)
    np.testing.assert_allclose(h, h[::-1], atol=TOLERANCE, rtol=0)
    np.testing.assert_equal(h[[0, -1]], np.zeros(2))
    if np.any(p < -TOLERANCE):
        raise ValueError("Negative battery occupations.")
    p = np.maximum(0, p)
    caps = np.zeros_like(p)
    caps[1:-1] = np.minimum(p[:-2], p[2:])
    if np.any(h < -TOLERANCE) or np.any(h > caps + TOLERANCE):
        raise ValueError("Infeasible sector profiles.")
    h = np.clip(h, 0, caps)

    unitary = conserving_unitary(p, h)
    energies = np.tile(np.concatenate([np.arange(levels), np.arange(levels) + 1]), 2)
    np.testing.assert_allclose(unitary.conj().T @ unitary, np.eye(len(unitary)),
                               atol=TOLERANCE, rtol=0)
    np.testing.assert_equal(unitary[energies[:, None] != energies[None, :]], 0)

    amplitudes = np.sqrt(p)
    same_parity = (np.arange(levels)[:, None] - np.arange(levels)[None, :]) % 2 == 0
    battery = np.outer(amplitudes, amplitudes) * same_parity
    success, failure = reduced_choi_outputs(unitary, battery)
    flip_bell = BIT_FLIP.reshape(-1) / np.sqrt(2)
    np.testing.assert_allclose(success, h.sum() * np.outer(flip_bell, flip_bell),
                               atol=TOLERANCE, rtol=0)

    f = 1 - h.sum()
    left_residual = p[:-2] - h[1:-1]
    right_residual = p[2:] - h[1:-1]
    overlap = np.sqrt(left_residual * right_residual).sum()
    boundary = p[0]
    error = (f + boundary - overlap) / 2
    expected_pauli = np.array([1 - error, boundary / 2, boundary / 2,
                               (f - boundary - overlap) / 2])
    corrected = np.kron(BIT_FLIP, IDENTITY) @ (success + failure) @ np.kron(BIT_FLIP, IDENTITY)
    pauli_bells = np.column_stack([matrix.reshape(-1) / np.sqrt(2) for matrix in PAULIS])
    corrected_in_bell_basis = pauli_bells.conj().T @ corrected @ pauli_bells
    np.testing.assert_allclose(corrected_in_bell_basis, np.diag(expected_pauli),
                               atol=TOLERANCE, rtol=0)
    identity_choi = np.outer(pauli_bells[:, 0], pauli_bells[:, 0].conj())
    bell_test_error = np.abs(np.linalg.eigvalsh(corrected - identity_choi)).sum() / 2
    # The Bell test is tight for a Pauli channel, whose triangle-inequality
    # upper bound is the total nonidentity Pauli probability.
    np.testing.assert_allclose(bell_test_error, error, atol=TOLERANCE, rtol=0)
    return float(error)


def test_profiles(levels: int, trials: int, generator: np.random.Generator):
    """Yield random symmetric profiles and profiles with zero residuals."""
    for _ in range(trials):
        p = generator.random(levels)
        p = (p + p[::-1]) / (2 * p.sum())
        fraction = generator.random(levels - 2)
        fraction = (fraction + fraction[::-1]) / 2
        h = np.zeros(levels)
        h[1:-1] = np.minimum(p[:-2], p[2:]) * fraction
        yield p, h

    for parity in (0, 1):
        p = (np.arange(levels) % 2 == parity).astype(float)
        p = (p + p[::-1]) / (2 * p.sum())
        h = np.zeros(levels)
        h[1:-1] = np.minimum(p[:-2], p[2:])
        yield p, h


def verify_finite_frontier():
    """Evaluate certified profiles through the independent joint dilation."""
    from verify_finite_frontier import optimal_profiles, verify_battery

    largest_discrepancy = 0.0
    for levels in (5, 7, 9):
        min_failure = 1 / ((levels + 1) // 2)
        for failure in np.linspace(min_failure, 1, 73):
            (p, q), _ = optimal_profiles(levels, float(failure))
            certified = verify_battery(p, q, float(failure))
            attained = verify_profile(np.asarray(p), np.asarray(q))
            np.testing.assert_allclose(attained, certified, atol=TOLERANCE, rtol=0)
            largest_discrepancy = max(largest_discrepancy, abs(attained - certified))
    print(f"219 optimal-profile dilations: maximum discrepancy {largest_discrepancy:.3g}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=12, help="random profiles per ladder")
    args = parser.parse_args()
    generator = np.random.default_rng(2509)
    for levels in range(2, 10):
        profiles = list(test_profiles(levels, args.trials, generator))
        for p, h in profiles:
            verify_profile(p, h)
        print(f"L={levels}: verified {len(profiles)} conserving instruments")
    verify_finite_frontier()
