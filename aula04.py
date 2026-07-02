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
size = len(np.arange(x_start, x_end+dx/2, dx))
Vn = np.zeros((size, size), float)

# Condições de contorno
Vn[:,0] = np.linspace(-1,-1,size)
Vn[:,-1] = np.linspace(1,1,size)
Vn[0,:] = np.linspace(-1,1,size)
Vn[-1,:] = np.linspace(-1,1,size)

# Método de Jacobi
new_V = np.copy(Vn)
acc = size*size*epsilon + 1
while(acc > size*size*epsilon):
    acc = 0
    for i in range(1, size-1):
        for j in range(1, size-1):
            new_V[i,j] = (Vn[i+1,j] + Vn[i-1,j] + Vn[i,j+1] + Vn[i,j-1])/4
            acc += abs(new_V[i,j] - Vn[i,j]) 
    Vn = np.copy(new_V)

# Plotagem
plt.imshow(Vn, extent=[x_start, x_end, y_start, y_end])
plt.colorbar(label="Volts")
plt.title("Potencial elétrico")
plt.show()