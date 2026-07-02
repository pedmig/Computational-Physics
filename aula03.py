import matplotlib.pyplot as plt
import numpy as np

# Parâmetros e condições iniciais
dt      = 1e-4
alpha   = 8e-3
t_start =   .0
t_end   =  1.2
R_start = [.47, 0, 0, 8.2]

# Função vetorial das variáveis do problema
def f(r, t):
    x  = r[0]
    y  = r[1]
    vx = r[2]
    vy = r[3]
    r  = np.sqrt(x**2+y**2)
    # Equações diferenciais
    dx  = vx
    dy  = vy
    dvx = -4*(np.pi**2)*(1/r**3 + alpha/r**5)*x
    dvy = -4*(np.pi**2)*(1/r**3 + alpha/r**5)*y
    return np.array([dx, dy, dvx, dvy], float)

def runge_kutta_4th_order(t_start, t_end, R_start, dt):
    t = np.arange(t_start, t_end, dt)
    n = len(t)
    # Inicializa as condições iniciais
    R = np.zeros((4, n), float)
    for i in range(len(R_start)):
        R[i, 0] = R_start[i]
    # Método de Runge-Kutta
    for i in range(n-1):
        k1 = dt*f(R[:,i], t[i])
        k2 = dt*f(R[:,i] + k1/2, t[i] + dt/2)
        k3 = dt*f(R[:,i] + k2/2, t[i] + dt/2)
        k4 = dt*f(R[:,i] + k3, t[i] + dt)
        R[:,i+1] = R[:,i] + (k1 + 2*k2 + 2*k3 + k4)/6
    return np.array([t, R[0,:], R[1,:]]), n  # [t, x, y], n

movement, n = runge_kutta_4th_order(t_start, t_end, R_start, dt)
# Anota os indices das voltas completas
turn_index = []
for i in range(1, n):
    if movement[2, i] >= 0 and movement[2, i-1] <= 0:
        turn_index.append(i)
# Anota os índices das posições de periélio
per_index = []
dist = np.sqrt(movement[1,:]**2 + movement[2,:]**2)
for j in range(5):
    per_index.append(turn_index[j] + np.argmin(dist[turn_index[j] : turn_index[j+1]]))
# Anota os ângulos e tempos das posições de periélio
theta = []
time  = []
for k in per_index:
    theta.append(np.arccos(movement[1,k]/dist[k]))
    time.append(movement[0,k])

print(per_index)
print(turn_index)

# Plota os pontos (x, y)
plt.scatter(movement[1,:], movement[2,:], s=0.3)
plt.xlabel("x")
plt.ylabel("y")
plt.ylim([-.4, .5])
plt.xlim([-.4, .5])
plt.show()

# Plota os ângulos do períelio em função do tempo
plt.plot(time, theta)
plt.xlabel("theta [rad]")
plt.ylabel("t")
plt.ylim([0, np.pi])
plt.xlim([t_start, t_end])
plt.show()