import numpy as np
import matplotlib.pyplot as plt

# Parãmetros e constantes
n = 500
m =   1
k =   1

# Cálculo dos autovalores e autovetores (solução numérica)
M = m*np.identity(n, float)
K = -2*k*np.identity(n, float)
for i in range(1, n):
    K[i-1, i] = k
    K[i, i-1] = k
inv_sqrt_M = np.linalg.inv(np.sqrt(M))
B = - inv_sqrt_M @ K @ inv_sqrt_M
ln, vn = np.linalg.eig(B)
ln_sorted = sorted(ln)
ln = list(ln)
modes_n = [
    vn[:, ln.index(ln_sorted[0])],
    vn[:, ln.index(ln_sorted[1])],
    vn[:, ln.index(ln_sorted[2])]
]

# Cálculo dos autovalores e autovetores (solução analítica)
i = np.arange(1, n+1, 1)
la = (2 * np.sqrt(k/m) * np.sin((np.pi*i)/(2*(n + 1)))) ** 2
la_sorted = sorted(la)
la = list(la)
A = []
for j in i:
    A.append(np.sin((j*i*np.pi)/(n+1)))
modes_a = [
    np.sqrt(M) @ A[la.index(la_sorted[0])], 
    np.sqrt(M) @ A[la.index(la_sorted[1])], 
    np.sqrt(M) @ A[la.index(la_sorted[2])]
]

# Plotagem
plt.scatter(i, ln_sorted, s=.5)
plt.scatter(i, la_sorted, s=.5)
plt.title("Autovalores")
plt.legend(["Método numérico", "Método analítico"])
plt.xlabel("n")
plt.ylabel("$\omega^2$")
plt.show()

plt.scatter(i, modes_n[0], s=.5)
plt.scatter(i, modes_n[1], s=.5)
plt.scatter(i, modes_n[2], s=.5)
plt.title("Autovetores (método numérico)")
plt.show()

plt.scatter(i, modes_n[0], s=.5)
plt.scatter(i, modes_n[1], s=.5)
plt.scatter(i, modes_n[2], s=.5)
plt.title("Autovetores (método analítico)")
plt.show()