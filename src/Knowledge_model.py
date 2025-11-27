import numpy as np
import matplotlib.pyplot as plt


def knowledge_model(a=1, n=20):
    """
    a = starting magnitude
    n = number of time steps
    Returns arrays: U(t), N(t), K(t)
    """
    U = np.zeros(n + 1, dtype=float)
    N = np.zeros(n + 1, dtype=float)

    # initial condition: K0 = a + i*(2a)
    U[0] = a
    N[0] = 2 * a  # N >= 2(U)

    for t in range(n):
        K_temp = U[t] + 1j * N[t]  # Previous knowledge value
        U[t + 1] = U[t] + K_temp.real
        N[t + 1] = N[t] + K_temp.imag

    K = U + 1j * N  # Knowledge function
    return U, N, K


# Example usage + plot
if __name__ == "__main__":
    a = 1  # starting value
    n = 10  # number of steps

    U, N, K = knowledge_model(a, n)

    for i in range(n + 1):
        print("t = ", i, " , ", K[i], " = ", U[i], " + j", N[i], "\n")

    t = np.arange(n + 1)
    K_mag = np.abs(K)

    plt.figure(figsize=(8, 4))
    plt.plot(t, U, label="U(t): Understanding")
    plt.plot(t, N, label="N(t): Knowing")
    plt.plot(t, K_mag, label="|K(t)|: Knowledge(Magnitude)")
    plt.xlabel("t")
    plt.ylabel("Value")
    plt.title("Growth of U(t), N(t), and |K(t)|")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.show()
