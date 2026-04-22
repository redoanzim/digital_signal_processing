import numpy as np
import matplotlib.pyplot as plt

# --- Parameters ---
F = 250         # Signal frequency
duration = 0.02 # Increased duration slightly to see the aliasing pattern
pi = np.pi

# 1. Original "Continuous" Signal
t = np.arange(0, duration, 0.000001)
x = np.sin(2 * pi * F * t)

plt.figure(1)

# Subplot 1: Original
plt.subplot(2, 1, 1)
plt.plot(t, x)
plt.title("Original Signal (250 Hz)")
plt.grid(True)

# 2. Upsampling (High Fs)
Fs_up = 5000 
ts_up = np.arange(0, duration, 1/Fs_up)
xs_up = np.sin(2 * pi * F * ts_up)
plt.subplot(2, 1, 2)
plt.stem(ts_up, xs_up, linefmt='g-', markerfmt='go', basefmt='k')
plt.title(f"Upsampled Signal (Fs = {Fs_up} Hz) - High Density")


plt.figure(2)
# 3. Downsampling (Low Fs, but still above Nyquist)
Fs_down = 600 
ts_down = np.arange(0, duration, 1/Fs_down)
xs_down = np.sin(2 * pi * F * ts_down)
plt.subplot(2, 1, 1)
plt.stem(ts_down, xs_down, linefmt='b-', markerfmt='bo', basefmt='k')
plt.title(f"Downsampled Signal (Fs = {Fs_down} Hz) - Still Accurate")

# 4. Aliasing Effect (Fs below Nyquist: Fs < 2*F)
Fs_alias = 300 # 300 is less than 2 * 250 (500)
ts_alias = np.arange(0, duration, 1/Fs_alias)
xs_alias = np.sin(2 * pi * F * ts_alias)
plt.subplot(2, 1, 2)
plt.stem(ts_alias, xs_alias, linefmt='r-', markerfmt='ro', basefmt='k')
plt.plot(ts_alias, xs_alias, alpha=0.5) # Dotted line shows the "fake" slow wave
plt.title(f"Aliasing Effect (Fs = {Fs_alias} Hz) - Signal looks like 50 Hz!")

plt.tight_layout()
plt.show()