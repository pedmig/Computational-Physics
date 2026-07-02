import numpy as np
import matplotlib.pyplot as plt

# Parâmetros e constantes
dx      =  0.1
dy      =  0.1
x_start =   -1
x_end   =    1
y_start =   -1
y_end   =    1
epsilon = 1e-5

# Criando uma grade zerada
N = len(np.arange(x_start, x_end+dx/2, dx))
V = np.zeros((N, N), float)

# Criando matrizes de coordenadas
x = np.linspace(x_start,x_end,N)
y = np.linspace(y_start,y_end,N)
X, Y = np.meshgrid(x, y)

# Condições de contorno
for i in range(N):
    for j in range(N):
        if abs(Y[i,j]) <= 0.5:
            if X[i,j] == -0.5:
                V[i,j] = 1
            elif X[i,j] == 0.5:
                V[i,j] = -1

# Método das cores alternadas
acc = N*N*epsilon + 1
while(acc > N*N*epsilon):
    acc = 0
    for k in range(N + 1, N**2 - N):
        i = k % N
        j = k // N
        if (i + j) % 2 == 0:
            continue
        if abs(X[i,j]) == 0.5 and abs(Y[i,j]) <= 0.5:
            continue
        old_V = V[i,j]
        V[i,j] = (V[i+1,j] + V[i-1,j] + V[i,j+1] + V[i,j-1])/4
        acc += abs(V[i,j] - old_V)
    for k in range(N + 1, N**2 - N):
        i = k % N
        j = k // N
        if (i + j) % 2 == 1:
            continue
        if abs(X[i,j]) == 0.5 and abs(Y[i,j]) <= 0.5:
            continue
        old_V = V[i,j]
        V[i,j] = (V[i+1,j] + V[i-1,j] + V[i,j+1] + V[i,j-1])/4
        acc += abs(V[i,j] - old_V)

# Cálculo do campo elétrico
Ex = np.zeros((N,N), float)
Ey = np.zeros((N,N), float)
for i in range(1, N-1):
    for j in range(1, N-1):
        Ex[i,j] = -(V[i,j+1]-V[i,j-1])/(2*dx)
        Ey[i,j] = -(V[i+1,j]-V[i-1,j])/(2*dy)

# Plotagem
plt.quiver(X,Y,Ex,Ey)
plt.show()