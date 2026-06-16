import matplotlib.pyplot as plt

def plot_kp_vs_k(k_values, kp_values, maxEntropy=False):
    plt.figure()
    plt.plot(k_values, kp_values, marker='o')
    plt.xlabel("k")
    plt.ylabel("Optimal kp")
    if maxEntropy:
        plt.title("Maximized Linear Entropy")
    else:
        plt.title("Minimized Linear Entropy")
    plt.grid()
    plt.show()