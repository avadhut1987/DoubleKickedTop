import numpy as np
from .utils import *
from qiskit import QuantumCircuit, transpile
from qiskit_aer import AerSimulator

backend = AerSimulator()
shots = 1024

target = 0  # qubit index

# ---------------- BUILD BASE CIRCUIT ----------------
def build_base(N, p, k, kp, theta, phi, n_steps):
    qc = QuantumCircuit(N, 1)

    psi0 = initial_state(N, theta, phi).data
    qc.initialize(psi0, range(N))

    base = optimized_dkt(N)
    bound = base.assign_parameters({'k': k, 'kp': kp, 'p': p})

    for _ in range(n_steps):
        qc.compose(bound, inplace=True)

    return qc

# ---------------- EXPECTATION ----------------
def expectation(counts):
    return (counts.get('0', 0) - counts.get('1', 0)) / shots

# ---------------- COST FUNCTION ----------------
def linear_entropy(kp_array, N, p, k, theta, phi, n_steps, min_entropy=True):
    kp = kp_array[0] % (2*np.pi)

    base = build_base(N, p, k, kp, theta, phi, n_steps)

    qc_z = measurement(base, 'Z', target)
    qc_x = measurement(base, 'X', target)
    qc_y = measurement(base, 'Y', target)

    circuits = [qc_z, qc_x, qc_y]
    tqc = transpile(circuits, backend, optimization_level=0)

    result = backend.run(tqc, shots=shots).result()

    counts_z = result.get_counts(0)
    counts_x = result.get_counts(1)
    counts_y = result.get_counts(2)

    Ez = expectation(counts_z)
    Ex = expectation(counts_x)
    Ey = expectation(counts_y)
    
    if min_entropy:
        return (1 - (Ex**2 + Ey**2 + Ez**2))
    else:
        return -(1 - (Ex**2 + Ey**2 + Ez**2))


