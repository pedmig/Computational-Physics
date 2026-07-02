import numpy as np
import matplotlib.pyplot as plt

from matplotlib import animation, rc
from IPython.display import HTML

# Parâmetros e constantes
k  =  1e3
L  =    1
x0 =   .3
c  =  300
dx =  .01
dt = dx/c
frame_count  =  195
r  = ((c*dt)/dx)**2

# Grade de coordenadas
X  = np.arange(0, L, dx)
N  = len(X)

# Condições iniciais e de contorno
y0 = np.exp(-k*(X-x0)**2)
y0[0], y0[-1] = 0, 0
y1 = np.copy(y0)

# Cálculo das configurações futuras
Y = []
Y_old, Y_cur = y0, y1
for i in range(frame_count):
    Y_new = np.zeros(N, float)
    for j in range(1, N-1):
        Y_new[j] = r*(Y_cur[j+1] + Y_cur[j-1]) \
                   + 2*(1-r)*Y_cur[j] - Y_old[j]
    Y.append(Y_new)
    Y_old = Y_cur
    Y_cur = Y_new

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
                               frames=frame_count, interval=20, 
                               blit=True)
rc('animation', html='html5')
plt.show()

# Salvar
writergif = animation.PillowWriter(fps=30) 
anim.save("waves.gif", writer=writergif)