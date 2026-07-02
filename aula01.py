import matplotlib.pyplot as plt
import numpy as np

a=1.
V0=1.
r=np.linspace(0.85,50,1000)

def LJ(x,V0,a):
    ''' Retorna o potencial de Lennard-Jones '''
    return 4*V0*((a/x)**(12)-(a/x)**(6))

V=LJ(r,V0,a)

'''
plt.plot(r,V)
plt.title("Figura 1 - Potencial de Lennard-Jones")
plt.xlabel("r")
plt.ylabel("V(r)")
plt.ylim([-1.5,2])
plt.xlim([0.9,50])
plt.show()
'''