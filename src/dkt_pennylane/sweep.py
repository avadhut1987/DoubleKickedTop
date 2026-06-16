from pennylane import numpy as np
from .optimizer import optimize_kp_for_k, optimize_state_for_params


def kp_vs_k(circuit, k_values, n_iter=50, n_inits=10, maxEntropy=False):
    
    kp_list = []
    entropy_list = []
    
    for k in k_values:
        print(f"Running k = {k:.3f}")
        
        kp_opt, ent = optimize_kp_for_k(circuit, k, n_iter=n_iter, n_inits=n_inits, maxEntropy=maxEntropy)
        
        kp_list.append(kp_opt)
        entropy_list.append(ent)
    
    return np.array(kp_list), np.array(entropy_list)

def state_vs_k(make_circuit, dev, N, p, k, kp, n_steps,
               theta_vals, phi_vals, maxEntropy=False):
    
    # theta_opt = []
    # phi_opt = []
    
    # for k in k_vals:
    theta, phi, _ = optimize_state_for_params(
        make_circuit, dev, N, p, k, kp, n_steps,
        theta_vals, phi_vals,
        maxEntropy=maxEntropy
    )
        
    # theta_opt.append(theta)
    # phi_opt.append(phi)
    
    return theta, phi