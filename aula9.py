import numpy as np
import matplotlib.pyplot as plt

from matplotlib import animation, rc

# Parâmetros e constantes
k  =  1e3
L  =    1
x0 =   .3
c  =  300
dx =  .01
dt = dx/c

# Condições iniciais
X  = np.linspace(0, L, 100)
U  = np.exp(-k*(X-x0)**2)
V  = 0

# Cálculo dos coeficientes
M = np.arange(0, 50, 1)
A, B = [], []
for m in M:
    fa = (2/L)*np.sin(m*np.pi*X/L)*U
    if m == 0:
        fb = np.zeros(len(X), float)
    else:
        fb = (2/(m*np.pi*c))*np.sin(m*np.pi*X/L)*V
    a  = np.trapz(fa, X)
    b  = np.trapz(fb, X)
    A.append(a)
    B.append(b)

# Solução por série de Fourier
T = np.arange(0, .1, dt)
Y = []
for t in T:
    Y_new = np.zeros(len(X), float)
    for m in M:
        Y_new += np.sin(m*np.pi*X/L)*(
            A[m]*np.cos(m*np.pi*c*t/L) +
            B[m]*np.cos(m*np.pi*c*t/L)
        )
    Y.append(Y_new)

# Métodos relativos à animação
def init():
    line.set_data([], [])
    return (line,)

def animate(i):
    line.set_data(X, Y[i])
    return (line,)

# Plotagem
fig, ax = plt.subplots()
ax.set_xlim(( 0, L))
ax.set_ylim((-2, 2))
line, = ax.plot([], [], lw=2)
anim = animation.FuncAnimation(fig, animate, init_func=init,
                               frames=len(T), interval=30, 
                               blit=True)
rc('animation', html='html5')
plt.show()