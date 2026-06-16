import pennylane as qml
from pennylane import numpy as np

def initial_state(N, theta, phi):
    single = np.array([
        np.cos(theta/2),
        np.exp(1j * phi) * np.sin(theta/2)
    ])
    
    psi = single
    for _ in range(N - 1):
        psi = np.kron(psi, single)
    
    return psi


def collective_ZZ(N, angle):
    for l in range(N):
        for m in range(l + 1, N):
            qml.IsingZZ(2 * angle, wires=[l, m])


def dkt_layer(N, k, kp, p):
    for i in range(N):
        qml.RY(p, wires=i)

    collective_ZZ(N, k / (2 * N))

    for i in range(N):
        qml.Hadamard(wires=i)

    collective_ZZ(N, kp / (2 * N))

    for i in range(N):
        qml.Hadamard(wires=i)


def make_circuit(N, theta, phi, p, n_steps, dev):
    
    @qml.qnode(dev)
    def circuit(k, kp):
        psi0 = initial_state(N, theta, phi)
        qml.StatePrep(psi0, wires=range(N))
        
        for _ in range(n_steps):
            dkt_layer(N, k, kp, p)
        
        return qml.state()
    
    return circuit