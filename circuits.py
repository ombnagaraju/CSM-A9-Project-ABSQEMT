"""Reusable measured Qiskit circuits for 02_ideal_benchmarks.ipynb.
Standard implementations reconstructed from the notebook's public interfaces.
"""
import math
from qiskit import QuantumCircuit


def bell_phi_plus():
    qc = QuantumCircuit(2, 2, name='Bell_Phi_Plus')
    qc.h(0)
    qc.cx(0, 1)
    qc.measure([0, 1], [0, 1])
    return qc


def create_ghz(n):
    if n < 2:
        raise ValueError('GHZ requires at least two qubits')
    qc = QuantumCircuit(n, n, name=f'GHZ_{n}')
    qc.h(0)
    for i in range(n - 1):
        qc.cx(i, i + 1)
    qc.measure(range(n), range(n))
    return qc


def teleportation():
    # Teleport |+> from qubit 0 to qubit 2 using coherent corrections.
    qc = QuantumCircuit(3, 3, name='Teleportation')
    qc.h(0)
    qc.h(1)
    qc.cx(1, 2)
    qc.cx(0, 1)
    qc.h(0)
    qc.cx(1, 2)
    qc.cz(0, 2)
    # Verify the receiver in the X basis: c2 should be zero.
    qc.h(2)
    qc.measure(range(3), range(3))
    return qc


def superdense_coding(message):
    if message not in ('00', '01', '10', '11'):
        raise ValueError('Expected a two-bit message')
    qc = QuantumCircuit(2, 2, name=f'Superdense_{message}')
    qc.h(0)
    qc.cx(0, 1)
    if message[1] == '1':
        qc.x(0)
    if message[0] == '1':
        qc.z(0)
    qc.cx(0, 1)
    qc.h(0)
    # Qiskit displays c1 before c0; map phase bit to c1.
    qc.measure(0, 1)
    qc.measure(1, 0)
    return qc


def _qft_gates(qc, n):
    for j in reversed(range(n)):
        qc.h(j)
        for k in reversed(range(j)):
            qc.cp(math.pi / (2 ** (j - k)), k, j)
    for j in range(n // 2):
        qc.swap(j, n - 1 - j)


def qft(n):
    if n < 1:
        raise ValueError('Expected at least one qubit')
    qc = QuantumCircuit(n, n, name=f'QFT_{n}')
    qc.x(0)  # Fourier transform of computational basis state |1>.
    _qft_gates(qc, n)
    qc.measure(range(n), range(n))
    return qc


def grover_2qubit():
    qc = QuantumCircuit(2, 2, name='Grover_2Q')
    qc.h([0, 1])
    qc.cz(0, 1)  # Mark |11>.
    qc.h([0, 1])
    qc.x([0, 1])
    qc.cz(0, 1)
    qc.x([0, 1])
    qc.h([0, 1])
    qc.measure([0, 1], [0, 1])
    return qc


def qaoa_two_node(gamma=math.pi / 4, beta=math.pi / 8):
    # One-layer QAOA for MaxCut, C=(I-Z0 Z1)/2.
    qc = QuantumCircuit(2, 2, name='QAOA_2Q')
    qc.h([0, 1])
    qc.cx(0, 1)
    qc.rz(-gamma, 1)
    qc.cx(0, 1)
    qc.rx(2 * beta, [0, 1])
    qc.measure([0, 1], [0, 1])
    return qc


def qpe():
    # Three counting qubits; eigenphase 1/4, expected output 010.
    n = 3
    qc = QuantumCircuit(n + 1, n, name='QPE')
    qc.x(n)
    qc.h(range(n))
    for j in range(n):
        qc.cp(2 * math.pi * 0.25 * (2 ** j), j, n)
    inverse = QuantumCircuit(n)
    _qft_gates(inverse, n)
    qc.compose(inverse.inverse(), qubits=list(range(n)), inplace=True)
    qc.measure(range(n), range(n))
    return qc


def qrng(n):
    if n < 1:
        raise ValueError('Expected at least one qubit')
    qc = QuantumCircuit(n, n, name=f'QRNG_{n}')
    qc.h(range(n))
    qc.measure(range(n), range(n))
    return qc
