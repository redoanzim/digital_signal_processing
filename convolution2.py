#convolution of a signal with shifted impulse response
import numpy as np
import matplotlib.pyplot as plt
plx=3
ply=1
x=[2,3,-1,4,-2,1]
impulse=[0,0,1,0,0,0]
result=np.convolve(x,impulse)

plt.subplot(plx,ply,1)
plt.title('Input Signal')
plt.stem(x,markerfmt='go')

plt.subplot(plx,ply,2)
plt.title('Impulse Response')
plt.stem(impulse,markerfmt='ro')


plt.subplot(plx,ply,3)
plt.title('Convolution Result')
plt.stem(result,markerfmt='bo')
plt.tight_layout()
plt.show()


