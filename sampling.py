import numpy as np
import matplotlib.pyplot as plt
plx =3
ply =1
F=250
Fs=2500
pi=np.pi
duration = 0.01
t= np.arange(0,duration,0.000001)
x=np.sin(2*pi*F*t)
plt.subplot(plx,ply,1)
plt.plot(t,x)
plt.title("Original signal")
plt.grid(True)


Ts=1/Fs
ts=np.arange(0,duration,Ts)
xs=np.sin(2*pi*F*ts)
plt.subplot(plx,ply,3)
plt.stem(ts,xs,markerfmt='go',linefmt='g') # "ro" for red dots  
plt.title(f"Sampled Signal (Fs = {Fs}Hz)")
plt.show()