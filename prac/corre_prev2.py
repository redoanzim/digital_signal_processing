import numpy as np
import matplotlib.pyplot as plt
fs=1000
t=np.arange(0,1,1/fs)
a=np.sin(2*np.pi*10*t)
b=np.sign(np.sin(2*np.pi*10*t))
c=np.sin(2*np.pi*20*t)

corre1=np.correlate(a,a,mode="full")
corre2=np.correlate(a,b,mode="full")
corre3=np.correlate(a,c,mode="full")



lags=np.arange(-len(a)+1,len(a))

peak_index = np.argmax(corre1)
estimated_delay = lags[peak_index]

peak_index = np.argmax(corre2)
estimated_delay2 = lags[peak_index]

peak_index = np.argmax(corre3)
estimated_delay3 = lags[peak_index]

plt.subplot(3,1,1)
plt.plot(lags,corre1)
plt.axvline(x=estimated_delay, color='black', linestyle=':',
            label=f'Peak at Lag {estimated_delay}')

plt.subplot(312)
plt.plot(lags,corre2)
plt.axvline(x=estimated_delay2, color='black', linestyle=':',
            label=f'Peak at Lag {estimated_delay2}')

plt.subplot(313)
plt.plot(lags,corre3)
plt.axvline(x=estimated_delay3, color='black', linestyle=':',
            label=f'Peak at Lag {estimated_delay3}')

plt.show()