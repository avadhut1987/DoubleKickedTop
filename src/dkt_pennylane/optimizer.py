from pennylane import numpy as np
import pennylane as qml
from .metrics import linear_entropy


def optimize_kp_for_k(circuit, k, n_iter=50, n_inits=10, maxEntropy=False):
    
    initial_points = np.linspace(-2, 2, n_inits)   # raw space
    
    best_kp = None
    best_val = np.inf
    
    for init in initial_points:
        x = np.array(init, requires_grad=True)   # raw variable
        opt = qml.AdamOptimizer(stepsize=0.1)
        
        for _ in range(n_iter):
            
            kp = 3 * (np.tanh(x) + 1)   # map raw → physical kp in (0, 6)
            
            x = opt.step(
                lambda v: linear_entropy(circuit(k, 3 * (np.tanh(v) + 1)), maxEntropy=maxEntropy),
                x
            )
        
        kp = 3 * (np.tanh(x) + 1)
        val = linear_entropy(circuit(k, kp), maxEntropy=maxEntropy)
        
        if val < best_val:
            best_val = val
            best_kp = kp
    
    return float(best_kp), float(best_val)


def optimize_state_for_params(make_circuit, dev, N, p, k, kp, n_steps,
                              theta_vals, phi_vals,
                              maxEntropy=False):
    
    best_theta = None
    best_phi = None
    best_val = np.inf
    
    for theta in theta_vals:
        for phi in phi_vals:
            
            circuit = make_circuit(N, theta, phi, p, n_steps, dev)
            state = circuit(k, kp)
            
            val = linear_entropy(state, maxEntropy=maxEntropy)
            
            if val < best_val:
                best_val = val
                best_theta = theta
                best_phi = phi
    
    return best_theta, best_phi, best_val