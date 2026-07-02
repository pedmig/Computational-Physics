import numpy as np
import matplotlib.pyplot as plt

# Parâmetros e constantes
h       =     0.2
length  =       2
alpha   =     1.7
epsilon =    1e-5
x_start = -length
x_end   =  length
y_start = -length
y_end   =  length
z_start = -length
z_end   =  length

# Criando uma grade de potencial
N = len(np.arange(x_start, x_end+h/2, h))
V = np.zeros((N, N, N), float)

# Criando matrizes de coordenadas
x = np.linspace(x_start,x_end,N)
y = np.linspace(y_start,y_end,N)
z = np.linspace(z_start,z_end,N)
Y, Z, X = np.meshgrid(y, z, x) 

# Método de Gauss-Seidel para cálculo do potencial
acc = epsilon*N**3 + 1
while(acc > epsilon*N**3):
    acc = 0
    V_copy = V.copy()
    for i in range(1, N-1):
        for j in range(1, N-1):
            for k in range(1, N-1):
                old_V = V[i,j,k]
                if abs(X[i,j,k]) < h/2 and abs(Y[i,j,k]) < h/2 and abs(Z[i,j,k]) < h/2:
                    V[i,j,k] = (V[i+1,j,k] + V[i-1,j,k] + V[i,j+1,k] + V[i,j-1,k] + V[i,j,k+1] + V[i,j,k-1] + 1/h)/6
                else:
                    V[i,j,k] = (V[i+1,j,k] + V[i-1,j,k] + V[i,j+1,k] + V[i,j-1,k] + V[i,j,k+1] + V[i,j,k-1])/6
                V[i,j,k] = alpha*V[i,j,k] + (1-alpha)*V_copy[i,j,k]
                acc += abs(V[i,j,k] - old_V)

# Plotagem de equipotenciais
lim = .5
fig, ax = plt.subplots()
CS = ax.contour(X[N//2], Y[N//2], V[N//2])
ax.clabel(CS, inline=False, fontsize=10 )
ax.set_title(f"Curvas de níveis equipotenciais")
ax.set_xlabel("x (m)"); ax.set_ylabel("y (m)")
ax.set_xlim([-lim, lim]); ax.set_ylim([-lim, lim])
plt.show()

# Comparação com método analítico
R = np.sqrt(X**2+Y**2+Z**2)
V_an = 1/(4*np.pi*R[N//2, N//2, N//2+1:])
plt.plot(X[N//2, N//2, N//2+1:], V[N//2, N//2, N//2+1:])
plt.plot(X[N//2, N//2, N//2+1:], V_an)
plt.title("Potencial elétrico (V) ao\nlongo de x")
plt.xlabel("x (m)")
plt.ylabel("V (Volts)")
plt.legend(["Método numérico", "Método analítico"])
plt.show()

# Cálculo do campo elétrico
Ex = np.zeros((N,N), float)
Ey = np.zeros((N,N), float)
for i in range(1, N-1):
    for j in range(1, N-1):
        Ex[i,j] = -(V[N//2,i,j+1]-V[N//2,i,j-1])/(2*h)
        Ey[i,j] = -(V[N//2,i+1,j]-V[N//2,i-1,j])/(2*h)
plt.title("Campo elétrico em z=0")
plt.xlabel("x (m)")
plt.ylabel("y (m)")
plt.quiver(X[N//2],Y[N//2],Ex,Ey)
plt.show()