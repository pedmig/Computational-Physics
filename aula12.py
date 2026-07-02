import numpy as np
import matplotlib.pyplot as plt

# Parâmetros e constantes
T  = 2.0
L  = 10
N  = 1000
J  = 1

# Cálculo da energia do sistema
def E(net):
    E = 0
    for i in range(L):
        for j in range(L):
            E += -J*net[i,j]*net[i,(j+1)%L] 
    for i in range(L):
        for j in range(L):
            E += -J*net[i,j]*net[(i+1)%L,j]
    return E

# Cálculo da magnetização
def M(net):
    return np.sum(net)/(L**2)

# Criando uma rede de spins
s = np.ones((L, L), int)
En = [E(s)]
Mn = [M(s)]

for l in range(N):
    # Iteração na rede
    for i in range(L):
        for j in range(L):
            E_flip = 2*J*s[i,j]*(s[(i+1)%L,j]+
                s[(i-1)%L,j]+s[i,(j+1)%L]+s[i,(j-1)%L])
            if E_flip > 0:
                r = np.random.rand()
                if r > np.exp(-E_flip/T):
                    continue
            s[i,j] *= -1
    En.append(E(s))
    Mn.append(M(s))

# Plotagem da energia e magnetização
plt.scatter(np.arange(0,N+1,1), En, s=.5)
plt.show()
plt.scatter(np.arange(0,N+1,1), Mn, s=.5)
plt.show()
    
            
        