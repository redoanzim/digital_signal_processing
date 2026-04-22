import numpy as np
import matplotlib.pyplot as plt

# Parameters
fs = 1000
t = np.linspace(0, 1, fs, endpoint=False)

# Generate signals
a = np.sin(2 * np.pi * 10 * t)
b = np.sign(np.sin(2 * np.pi * 10 * t))
c = np.sin(2 * np.pi * 20 * t)

# Compute correlations
corr_aa = np.correlate(a, a, mode='full')
corr_ab = np.correlate(a, b, mode='full')
corr_ac = np.correlate(a, c, mode='full')
lags = np.arange(-len(a) + 1, len(a))

# Plotting
fig, axs = plt.subplots(3, 1, figsize=(10, 10))

axs[0].plot(lags, corr_aa)
axs[0].set_title('Autocorrelation of 10Hz Sine (a)')

axs[1].plot(lags, corr_ab)
axs[1].set_title('Cross-correlation (a) and (b) [10Hz Sine & 10Hz Square]')

axs[2].plot(lags, corr_ac)
axs[2].set_title('Cross-correlation (a) and (c) [10Hz Sine & 20Hz Sine]')
axs[2].set_ylim([-100, 100]) # Zoom in to see the near-zero result

plt.tight_layout()
plt.show()