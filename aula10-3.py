import numpy as np
import matplotlib.pyplot as plt

# Parâmetros e constantes
n = 500
k =   1
m = 5.5
F_ant = [1]
F = [1, 10]
while len(F) <= 500:
    F_ant, F = F, (F + F_ant)

# Cálculo dos autovalores e autovetores (solução numérica)
M = np.zeros((n, n), float)
K = -2*k*np.identity(n, float)
M[n-1, n-1] = F[n-1]
for i in range(n - 1):
    K[i, i+1] = k
    K[i+1, i] = k
    M[i, i] = F[i]
inv_sqrt_M = np.linalg.inv(np.sqrt(M))
B = - inv_sqrt_M @ K @ inv_sqrt_M
ln, vn = np.linalg.eig(B)
ln_sorted = sorted(np.sqrt(ln))
ln = list(np.sqrt(ln))
modes_n = [
    inv_sqrt_M @ vn[:, ln.index(ln_sorted[0])],
    inv_sqrt_M @ vn[:, ln.index(ln_sorted[1])],
    inv_sqrt_M @ vn[:, ln.index(ln_sorted[2])]
]

# Cálculo dos autovalores e autovetores (solução analítica)
i = np.arange(1, n+1, 1)
la = 2 * np.sqrt(k/m) * np.sin((np.pi*i)/(2*(n + 1)))
la_sorted = sorted(la)
la = list(la)
A = []
for j in i:
    A.append(np.sin((j*i*np.pi)/(n+1)))
modes_a = [
    A[la.index(la_sorted[0])], 
    A[la.index(la_sorted[1])], 
    A[la.index(la_sorted[2])]
]

# Plotagem
plt.scatter(i, ln_sorted, s=.5)
plt.scatter(i, la_sorted, s=.5)
plt.title("Frequências")
plt.legend(["Método numérico", "Método analítico"])
plt.xlabel("n")
plt.ylabel("$\omega$")
plt.show()

plt.scatter(i, modes_n[0], s=.5)
plt.scatter(i, modes_n[1], s=.5)
plt.scatter(i, modes_n[2], s=.5)
plt.title("Amplitudes (método numérico)")
plt.legend(["1° modo normal", "2° modo normal", "3° modo normal"])
plt.show()

plt.scatter(i, modes_a[0], s=.5)
plt.scatter(i, modes_a[1], s=.5)
plt.scatter(i, modes_a[2], s=.5)
plt.title("Amplitudes (método analítico)")
plt.legend(["1° modo normal", "2° modo normal", "3° modo normal"])
plt.show()