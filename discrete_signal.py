import matplotlib.pyplot as plt
import numpy as np
x=[2,3,-1,4,-2,1]
t=np.arange(len(x))
plt.stem(t, x, linefmt='g--', markerfmt='go')
plt.grid(True)
plt.show()