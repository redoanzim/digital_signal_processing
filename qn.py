import numpy as np
import matplotlib.pyplot as plt

plx = 3
ply = 1

# --- Parameters ---
Fs = 12000         # Sampling frequency (12000 Hz)
duration = 0.01  # Plotting a short duration to see the cycles clearly
pi = np.pi

## 1. Generating "Original" (Continuous) signal
# High resolution time for smooth plotting
t = np.arange(0, duration, 0.0000001) 
# x(t) = sin(480*pi*t) + 3*sin(720*pi*t)
x = np.sin(480 * pi * t) + 3 * np.sin(720 * pi * t)

plt.figure(figsize=(8, 10))

plt.subplot(plx, ply, 1)
plt.plot(t, x)
plt.title("Original Signal: sin(480πt) + 3sin(720πt)")
plt.grid(True)

## 2. Sampling the signal
Ts = 1 / Fs
ts = np.arange(0, duration, Ts)
xs = np.sin(480 * pi * ts) + 3 * np.sin(720 * pi * ts)

plt.subplot(plx, ply, 3)
plt.stem(ts, xs, markerfmt='go' ) # "ro" for red dots
plt.title(f"Sampled Signal (Fs = {Fs}Hz)")
plt.grid(True)

plt.tight_layout()
plt.show()