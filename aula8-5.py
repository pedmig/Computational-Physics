import numpy as np
import matplotlib.pyplot as plt

# Parâmetros e constantes
k  =  1e3
L  =    1
x0 =   .3   # Executar com .5 e .3
c  =  300
dx =  .01
dt = dx/c
loop_cnt = 3000

# Grade de coordenadas
X  = np.arange(0, L, dx)
N  = len(X)

# Condições iniciais e de contorno
y0 = np.exp(-k*(X-x0)**2)
y1 = np.copy(y0)

# Cálculo das configurações futuras
Y_old, Y_cur = y0, y1
Y, Y_fix = [], [Y_cur[N//2]]
for _ in range(loop_cnt):
    Y_new = np.zeros(N, float)
    for j in range(1, N-1):
        r = ((c*dt)/dx)**2    
        Y_new[j] = r*(Y_cur[j+1] + Y_cur[j-1]) \
                   + 2*(1-r)*Y_cur[j] - Y_old[j]
    Y_fix.append(Y_new[N//2])
    Y.append(Y_new)
    Y_old = Y_cur
    Y_cur = Y_new

# Plotagem (ponto fixo)
T = np.arange(0, loop_cnt*dt + dt/2, dt)
plt.plot(100*T, Y_fix)
plt.xlim(0, 100*T[-1])
plt.ylim(-2, 2)
plt.xlabel("t [$10^{-2}$s]")
plt.ylabel("y [m]")

plt.show()

# Plotagem (transformada de Fourier)
TransFour = np.fft.fft(Y_fix)
frequencies = np.fft.fftfreq(len(Y_fix))
PowerSpectrum = abs(TransFour)**2
fig,ax = plt.subplots()
ax.set_xlim(-.2, .2)
line, = ax.plot(frequencies, PowerSpectrum, lw=1)

plt.show()