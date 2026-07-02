import numpy as np

N = 5000
f = lambda x, y : 0 if (1 - x**2 - y**2 <= 0) else 4

s  = 0
s2 = 0
for _ in range(N):
    num = np.random.rand(2)
    theta = f(num[0], num[1])
    s += theta
    s2 += theta**2

I = s/N
sigma = np.sqrt((s2/N - I**2)/N)

print(f'I = {I-sigma:.5} - {I+sigma:.5}')