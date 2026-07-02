import numpy as np
import matplotlib.pyplot as plt

k = 6/5
N = np.array(list(range(100,5000,1)))
f = lambda x : 1/(1+x**2)
w = lambda x : 6/5*(1-x**2/2)
I = []
for n in N:
    pts = []
    s = 0
    while len(pts) < n:
        x = np.random.rand()  # intervalo de integração
        y = k*np.random.rand()  # abaixo da curva w'(x)
        if y < w(x):
            pts.append(x)
            s += f(x)/w(x)
    I.append(s/n)
plt.scatter(N, I, s=.5)
plt.show()