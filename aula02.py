import matplotlib.pyplot as plt
import numpy as np

from collections.abc import Callable

RealFunction = Callable[[float, float], float]

def f(x : float, y : float) -> float:
    return -x*y

def fx(x : float, y : float) -> float:
    return -y

def fy(x : float, y : float) -> float:
    return -x

def taylor_2nd(x_values, f : RealFunction, fx : RealFunction, fy : RealFunction) -> list[float]:
    ''' Retorna os valores de y calculados a partir dos 
    valores de x com o método de Taylor (segunda ordem) '''
    y_values : list[float] = []
    for xi in x_values:
        if y_values:
            yi = y_values[-1]
        else:
            yi = y_start
        y_prox = yi + h*f(xi, yi) + (h**2)*(fx(xi, yi) + fy(xi, yi)*f(xi, yi))
        y_values.append(y_prox)

    y_values.insert(0, y_start)
    y_values.pop()
    return y_values

n : int = 1000
x_start : float = 0
x_end : float = 3
y_start : float = 1
x_values = np.linspace(x_start, x_end, n)
h : float = x_values[1] - x_values[0]

y_values = taylor_2nd(x_values, f, fx, fy)
plt.plot(x_values, y_values)

# Método de Euler modificado

y_values : list[float] = []

for xi in x_values:
    if y_values:
        yi = y_values[-1]
    else:
        yi = y_start
    y_prox = yi + h*f(xi + h/2, yi + h*f(xi, yi)/2)
    y_values.append(y_prox)

y_values.insert(0, y_start)
y_values.pop()
plt.plot(x_values, y_values)


plt.title("Exercício 1, 2")
plt.xlabel("x")
plt.ylabel("y")
plt.ylim([-.5, 1.5])
plt.xlim([x_start, x_end])
plt.legend(['Taylor 2a ordem', 'Euler modificado'])
plt.show()