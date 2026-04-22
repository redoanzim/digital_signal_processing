import numpy as np
import matplotlib.pyplot as plt

# 1. Settings
fs = 100  
T = 1     
t = np.arange(0, T, 1/fs)

# 2. Create signals
f1 = 30
f2 = 100
x1 = np.sin(2 * np.pi * f1 * t)
x2 = np.sin(2 * np.pi * f2 * t)

# 3. FFT
X1 = np.fft.fft(x1)
X2 = np.fft.fft(x2)
freq = np.fft.fftfreq(len(t), d=1/fs)

# --- REFINED PLOTTING (Side-by-Side Comparison) ---
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))

# Half-length for plotting only positive frequencies
half = len(t) // 2

# Plot 30 Hz Spectrum
ax1.stem(freq[:half], np.abs(X1)[:half])
ax1.set_title("30 Hz Signal Spectrum")
ax1.set_ylabel("Magnitude")
ax1.grid(True)

# Plot 70 Hz Spectrum
# Notice it lands exactly at 30 Hz because of Aliasing!
ax2.stem(freq[:half], np.abs(X2)[:half], 'r')
ax2.set_title("70 Hz Signal Spectrum (Aliased to 30 Hz)")
ax2.set_xlabel("Frequency (Hz)")
ax2.set_ylabel("Magnitude")
ax2.grid(True)

plt.tight_layout()
plt.show()