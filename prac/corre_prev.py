import numpy as np
import matplotlib.pyplot as plt

f=5 
Fs=1000
delay=10
t=np.arange(0,1,1/Fs)
original_signal = np.sin(2*np.pi*f*t)

del_signal = original_signal[:-delay]
delayed_signal = np.concatenate((np.zeros(delay),del_signal))


# correlation of original and delayed signal

cor=np.correlate(original_signal,delayed_signal,mode="full")
lag=np.arange(-len(original_signal)+1,len(delayed_signal))

plt.subplot(211)
plt.stem(t[:100],original_signal[:100],linefmt='g-',markerfmt='go',label="Original Signal")
plt.stem(t[:100],delayed_signal[:100],linefmt='r-',markerfmt='ro',label="Delayed Signal")
plt.grid(True)
plt.legend()

plt.subplot(212)
plt.plot(lag,cor)
plt.show()


