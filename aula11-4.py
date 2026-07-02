import numpy as np
import matplotlib.pyplot as plt

I = []
nums = np.array(list(range(100,8001,10)))
for N in nums:
    wx = np.zeros(N, float)
    for i in range(N):
        y = np.random.rand()
        u = -np.log(1-y)
        wx[i] = u
    # if N==5000:
    #     plt.hist(wx)
    #     plt.show()
    gx = list(map(lambda x : x**2, wx))
    I.append(sum(gx)/N)

plt.scatter(nums, I, s=.5)
plt.show()