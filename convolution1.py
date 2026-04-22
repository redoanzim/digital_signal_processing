#convolution with impulse response
import numpy as np
import matplotlib.pyplot as plt
plx=3
ply=1
x=[2,3,-1,4,-2,1]
impulse=[1,0,0,0,0,0]
result=np.convolve(x,impulse)
t=np.linspace(0,1,len(x))
plt.subplot(plx,ply,1)
plt.stem(t,x,markerfmt='go')


plt.subplot(plx,ply,2)
plt.stem(t,impulse,markerfmt='ro')

plt.subplot(plx,ply,3)
plt.stem(result,markerfmt='bo')
plt.show()