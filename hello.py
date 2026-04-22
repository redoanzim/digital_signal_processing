import numpy as np
import matplotlib.pyplot as plt

plx = 3
ply = 1

## generating signal
Fs = 10e3  # sampling frequency
F = 1e3    # 1 kHz
A = 5

pi = 3.14159
T = 1 / F

t = np.arange(0, (1 / F ), 0.000001)
x = A * np.sin(2 * pi * F * t)

plt.subplot(plx, ply, 1)
plt.plot(t, x)
plt.title("original signal")
plt.grid(True)

# sampling the signal
Ts = 1 / Fs
ts = np.arange(0, T , Ts)
xs = A * np.sin(2 * np.pi * F * ts)

plt.subplot(plx, ply, 3)
plt.stem(ts, xs, ".")
plt.title("sampled signal")
plt.grid(True)

plt.show()
