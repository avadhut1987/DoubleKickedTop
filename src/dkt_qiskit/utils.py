from qiskit import QuantumCircuit
from qiskit.circuit import Parameter
from qiskit.quantum_info import Statevector
import numpy as np


def collective_ZZ_gate(qc, qubits, angle):
    N = len(qubits)
    for l in range(N):
        for m in range(l + 1, N):
            qc.rzz(2 * angle, qubits[l], qubits[m])

def optimized_dkt(N):
    qc = QuantumCircuit(N)
    
    p  = Parameter('p')
    k  = Parameter('k')
    kp = Parameter('kp')
    
    qubits = list(range(N))
    
    # --- U_Jy ---
    for qubit in qubits:
        qc.ry(p, qubit)

    # --- U_Jz^2 ---
    collective_ZZ_gate(qc, qubits, k / (2 * N))
    
    # --- U_Jx^2 ---
    for qubit in qubits:
        qc.h(qubit)
    collective_ZZ_gate(qc, qubits, kp / (2 * N))
    for qubit in qubits:
        qc.h(qubit)

    return qc

def spin_coherent_state(N, theta, phi):
    qc = QuantumCircuit(N)
    
    for qubit in range(N):
        qc.ry(theta, qubit)
        qc.rz(phi, qubit)
        
    return qc

def initial_state(N, theta, phi):
    state = spin_coherent_state(N, theta, phi)
    return Statevector.from_instruction(state)

def single_qubit_entropy(psi, q, N):
    state = psi.data.reshape([2]*N) # reshape into tensor
    state = np.moveaxis(state, q, 0)   # move target qubit to front
    state = state.reshape(2, -1) # reshape into bipartition: (qubit, rest)
    
    rho_q = state @ state.conj().T # reduced density matrix for qubit q
    eigvals = np.linalg.eigvalsh(rho_q)
    eigvals = eigvals[eigvals > 1e-12]
    
    return -np.sum(eigvals * np.log2(eigvals))

def measurement(qc, basis, target):
    qc = qc.copy()

    if basis == 'X':
        qc.h(target)
    elif basis == 'Y':
        qc.sdg(target)
        qc.h(target)

    qc.measure(target, 0)
    return qc


