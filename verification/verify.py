"""Reproduce finite checks for exact gates under energy conservation."""

from fractions import Fraction
from itertools import combinations, product
from math import sqrt

import numpy as np


ATOL = 2e-11


def fourier_gate(dimension):
    labels = np.arange(dimension)
    return np.exp(2j * np.pi * np.outer(labels, labels) / dimension) / sqrt(dimension)


def add_charges(left, right):
    return tuple(a + b for a, b in zip(left, right))


def subtract_charges(left, right):
    return tuple(a - b for a, b in zip(left, right))


def sector_slots(energies, battery):
    totals = {add_charges(energy, charge) for energy in energies for charge in battery}
    return {total: [subtract_charges(total, energy) for energy in energies] for total in sorted(totals)}


def sector_profiles(slots, initial, successful):
    p = np.array([initial.get(charge, 0.0) for charge in slots])
    q = np.array([successful.get(charge, 0.0) for charge in slots])
    return p, q


def gram_defect(gate, p, q):
    return np.diag(p) - gate.conj().T @ np.diag(q) @ gate


def check_gram(gate, energies, initial, successful):
    minimum = 0.0
    trace = 0.0
    support = initial.keys() | successful.keys()
    for slots in sector_slots(energies, support).values():
        p, q = sector_profiles(slots, initial, successful)
        defect = gram_defect(gate, p, q)
        minimum = min(minimum, np.linalg.eigvalsh(defect)[0])
        trace += np.trace(defect).real
    success = sum(successful.values())
    assert abs(sum(initial.values()) - 1.0) < ATOL
    assert minimum >= -ATOL
    assert abs(trace - len(energies) * (1.0 - success)) < ATOL
    return minimum


def positive_square_root(matrix):
    values, vectors = np.linalg.eigh(matrix)
    assert values[0] > -ATOL
    return (vectors * np.sqrt(np.maximum(values, 0.0))) @ vectors.conj().T


def flagged_dilation(gate, energies, battery, initial, successful):
    """Return the total-energy-preserving Julia unitary for the success contraction."""
    battery_size = len(battery)
    dimension = len(energies) * battery_size
    indices = {charge: i for i, charge in enumerate(battery)}
    contraction = np.zeros((dimension, dimension), dtype=complex)
    for slots in sector_slots(energies, battery).values():
        p, q = sector_profiles(slots, initial, successful)
        inverse_sqrt = np.zeros_like(p)
        np.divide(1.0, np.sqrt(p), out=inverse_sqrt, where=p > 0)
        submatrix = np.sqrt(q)[:, None] * gate * inverse_sqrt[None, :]
        system = [i for i, charge in enumerate(slots) if charge in indices]
        full = [i * battery_size + indices[slots[i]] for i in system]
        contraction[np.ix_(full, full)] = submatrix[np.ix_(system, system)]

    identity = np.eye(dimension)
    failure = positive_square_root(identity - contraction.conj().T @ contraction)
    failure_out = positive_square_root(identity - contraction @ contraction.conj().T)
    dilation = np.block([[failure, -contraction.conj().T], [contraction, failure_out]])
    return dilation


def check_flagged_gate(gate, energies, battery, initial, successful):
    """Check conservation and the full unnormalized accepted Choi matrix."""
    data_size, battery_size = len(energies), len(battery)
    dimension = data_size * battery_size
    dilation = flagged_dilation(gate, energies, battery, initial, successful)
    # Spectral square roots at zero eigenvalues can incur order sqrt(machine epsilon).
    np.testing.assert_allclose(dilation.conj().T @ dilation, np.eye(2 * dimension), atol=5e-8)
    total_charges = np.array([add_charges(e, n) for _ in range(2) for e in energies for n in battery])
    for charges in total_charges.T:
        commutator = (charges[:, None] - charges[None, :]) * dilation
        np.testing.assert_allclose(commutator, 0.0, atol=5e-8)

    battery_in = np.sqrt([initial.get(charge, 0.0) for charge in battery])
    battery_out = np.sqrt([successful.get(charge, 0.0) for charge in battery])
    input_embedding = np.kron(np.eye(data_size), battery_in[:, None])
    success_map = dilation[dimension:, :dimension] @ input_embedding
    reference_amplitudes = (success_map / sqrt(data_size)).reshape(data_size, battery_size, data_size)
    expected = np.einsum("sr,b->sbr", gate / sqrt(data_size), battery_out)
    np.testing.assert_allclose(reference_amplitudes, expected, atol=ATOL)

    data_reference = reference_amplitudes.transpose(0, 2, 1).reshape(data_size**2, battery_size)
    choi_vector = gate.reshape(-1) / sqrt(data_size)
    success = sum(successful.values())
    np.testing.assert_allclose(
        data_reference @ data_reference.conj().T,
        success * np.outer(choi_vector, choi_vector.conj()),
        atol=ATOL,
    )
    failure_map = dilation[:dimension, :dimension] @ input_embedding
    np.testing.assert_allclose(failure_map.conj().T @ failure_map, (1 - success) * np.eye(data_size), atol=ATOL)


def check_bit_flip():
    gate = np.array([[0, 1], [1, 0]])
    for width in range(13):
        best = Fraction(0)
        for size in range(1, width):
            for charges in combinations(range(1, width), size):
                incoming = {charge + shift for charge in charges for shift in (-1, 1)}
                best = max(best, Fraction(size, len(incoming)))
        length = width // 2
        assert best == Fraction(length, length + 1)

        initial = {(charge,): 1 / (length + 1) for charge in range(0, 2 * length + 1, 2)}
        successful = {(charge,): 1 / (length + 1) for charge in range(1, 2 * length, 2)}
        check_gram(gate, [(0,), (1,)], initial, successful)
        if width in (2, 5):
            battery = [(charge,) for charge in range(width + 1)]
            check_flagged_gate(gate, [(0,), (1,)], battery, initial, successful)
    print("Bit flip: exact subset count and feasible parity construction agree for L=0 through 12.")


def check_width_two_rotations():
    energies, battery = [(0,), (1,)], [(0,), (1,), (2,)]
    witness_left = np.array([1, -sqrt(2)])
    witness_right = np.array([sqrt(2), 1])
    for angle in (np.pi / 128, np.pi / 8, np.pi / 4, 3 * np.pi / 8):
        c, s = np.cos(angle), np.sin(angle)
        gate = np.array([[c, -s], [s, c]])
        scale = c + sqrt(2) * s
        initial = {(0,): s / (sqrt(2) * scale), (1,): c / scale, (2,): s / (sqrt(2) * scale)}
        successful = {(1,): 1 / scale**2}
        check_gram(gate, energies, initial, successful)
        check_flagged_gate(gate, energies, battery, initial, successful)

        # These Gram tests cancel the initial profile upon addition and certify the optimum.
        for total, witness in ((1, witness_left), (2, witness_right)):
            slots = [(total - energy[0],) for energy in energies]
            p, q = sector_profiles(slots, initial, successful)
            assert abs(witness @ gram_defect(gate, p, q) @ witness) < ATOL
        assert abs((gate[0] @ witness_left) ** 2 - scale**2) < ATOL
        assert abs((gate[1] @ witness_right) ** 2 - scale**2) < ATOL
        print(f"Qubit rotation: L=2, angle/pi={angle / np.pi:.6f}, optimal success={1 / scale**2:.9f}.")


def check_shortest_fourier_ladder():
    gate = fourier_gate(3)
    energies = [(0,), (1,), (2,)]
    battery = [(charge,) for charge in range(5)]
    shifts = {incoming[0] - outgoing[0] for incoming in energies for outgoing in energies}
    for width in range(5):
        residual_support = [
            charge for charge in range(width + 1) if all(0 <= charge + shift <= width for shift in shifts)
        ]
        assert residual_support == ([2] if width == 4 else [])

    center = 1 / (1 + 2 * sqrt(2))
    outer = (1 - center) / 4
    initial = {charge: center if charge == (2,) else outer for charge in battery}
    success = 3 * center**2
    successful = {(2,): success}
    check_gram(gate, energies, initial, successful)
    check_flagged_gate(gate, energies, battery, initial, successful)

    witness_weights = np.zeros(len(battery))
    witness_response = 0.0
    for total in (2, 3, 4):
        slots = [(total - energy[0],) for energy in energies]
        p, q = sector_profiles(slots, initial, successful)
        row = gate[total - 2]
        weights = np.array([1 / sqrt(2) if charge == (2,) else 1.0 for charge in slots])
        witness = sqrt(3) * row.conj() * weights
        assert abs(np.vdot(witness, gram_defect(gate, p, q) @ witness)) < ATOL
        assert abs((success / 3) * sum(1 / p) - 1) < ATOL
        if total in (2, 4):
            for (charge,), weight in zip(slots, abs(witness) ** 2):
                witness_weights[charge] += weight
            witness_response += abs(row @ witness) ** 2

    # The outer witnesses give a coefficient of one on every initial level, for any profile.
    np.testing.assert_allclose(witness_weights, np.ones(len(battery)), atol=ATOL)
    assert abs(1 / witness_response - success) < ATOL
    print(f"Qutrit Fourier gate: L=4, optimal success={success:.9f}, central population={center:.9f}.")


def ladder_converse(gate, energies, width):
    hamiltonian = np.diag(energies)
    values, vectors = np.linalg.eigh(hamiltonian - gate.conj().T @ hamiltonian @ gate)
    transformed = gate @ vectors
    difference = energies @ (abs(transformed[:, -1]) ** 2 - abs(transformed[:, 0]) ** 2)
    diameter = values[-1] - values[0]
    return diameter, diameter / (width + max(energies) - difference)


def ramp_profiles(gate, energies, width):
    max_energy = max(energies)
    spacing = int(sqrt(width))
    charges = np.arange(width + 1)
    q = np.pad(np.clip(np.minimum(charges - max_energy, width - max_energy - charges) / spacing, 0, 1), max_energy)
    correction = np.zeros_like(q)
    for total in range(width + max_energy + 1):
        slots = total - energies + max_energy
        defect = gram_defect(gate, q[slots], q[slots])
        required = max(0.0, -np.linalg.eigvalsh(defect)[0])
        correction[slots] = np.maximum(correction[slots], required)

    p = q + correction
    assert np.max(p[:max_energy]) < ATOL
    assert np.max(p[-max_energy:]) < ATOL
    normalization = sum(p)
    battery = [(charge,) for charge in range(width + 1)]
    initial = dict(zip(battery, p[max_energy:-max_energy] / normalization))
    successful = dict(zip(battery, q[max_energy:-max_energy] / normalization))
    return battery, initial, successful


def check_fourier_ladder():
    gate, energies = fourier_gate(3), np.arange(3)
    print("Qutrit Fourier ramp (L, scaled lower bound, scaled constructed failure):")
    for width in (16, 64, 256, 1024, 4096):
        battery, initial, successful = ramp_profiles(gate, energies, width)
        energy_tuples = [(int(energy),) for energy in energies]
        check_gram(gate, energy_tuples, initial, successful)
        if width == 16:
            check_flagged_gate(gate, energy_tuples, battery, initial, successful)

        diameter, lower = ladder_converse(gate, energies, width)
        assert abs(diameter - 2 * sqrt(2)) < ATOL
        failure = 1 - sum(successful.values())
        assert failure >= lower - ATOL
        print(f"  {width:4d}  {width * lower:.9f}  {width * failure:.9f}")
    assert abs(width * failure - diameter) < 0.16


def check_rank_two():
    gate = fourier_gate(3)
    # The integer pair (a,b) means the distinct physical energy a + sqrt(2)*b.
    energies = [(0, 0), (1, 0), (0, 1)]
    shifts = {subtract_charges(a, b) for a in energies for b in energies}
    for length in (3, 5, 12):
        box = set(product(range(length), repeat=2))
        interior = {charge for charge in box if all(add_charges(charge, shift) in box for shift in shifts)}
        assert len(interior) == (length - 2)**2
        initial = {charge: 1 / length**2 for charge in sorted(box)}
        successful = {charge: 1 / length**2 for charge in sorted(interior)}
        check_gram(gate, energies, initial, successful)
        if length == 3:
            check_flagged_gate(gate, energies, sorted(box), initial, successful)
        print(f"Rank-two box: side={length}, battery dimension={len(box)}, success={sum(successful.values()):.9f}.")


if __name__ == "__main__":
    check_bit_flip()
    check_width_two_rotations()
    check_shortest_fourier_ladder()
    check_fourier_ladder()
    check_rank_two()
    print("All sector, flag, reference, and finite-converse checks passed.")
