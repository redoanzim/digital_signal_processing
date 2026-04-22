# x(t)=sin(480*pi*t)+np.sin(720*pi*t) is sampled 600 times per seceond

import numpy as np
import matplotlib.pyplot as plt
plx=3
ply=1
pi=np.pi
t=np.arange(0,0.02,0.000001)
x=np.sin(480*pi*t)+np.sin(720*pi*t)

# sampling
Fs=2500
Ts=1/Fs
ts=np.arange(0,0.02,Ts)
xs=np.sin(480*pi*ts)+np.sin(720*pi*ts)

plt.subplot(plx,ply,1)
plt.plot(t,x,color='green')
plt.grid(True)

# plt.subplot(plx,ply,3)
plt.stem(ts,xs,markerfmt='ro', linefmt='r-')
plt.tight_layout()
plt.show()
