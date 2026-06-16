import pennylane as qml
from pennylane import numpy as np

def reduced_density_matrix(state, target):
    return qml.math.reduce_statevector(state, indices=[target])


def linear_entropy(state, target=0, maxEntropy=False):
    rho = reduced_density_matrix(state, target)
    le = 1 - np.real(np.trace(rho @ rho))
    return -le if maxEntropy else le
    # if maxEntropy:
    #     return -le
    # else: 
    #     return le
