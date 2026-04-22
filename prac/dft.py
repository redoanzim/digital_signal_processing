import numpy as np
import matplotlib.pyplot as plt

# 1. Define Parameters
f_signal = 100    # Frequency of the sine wave (Hz)
fs = 1000         # Sampling frequency (Hz)
N = 8             # Number of points for the DFT (Matches Question 6) 

# 2. Generate Time Vector and Signal
# We need exactly N samples to avoid the "broadcast" error
n = np.arange(N)
t = n / fs        # t and n now have length 8
x = np.sin(2 * np.pi * f_signal * t)

# 3. Compute FFT
X_k = np.fft.fft(x, n=N)
magnitude = np.abs(X_k)

# 4. Create Frequency Axis
freqs = np.fft.fftfreq(N, 1/fs)

# 5. Plotting
plt.figure(figsize=(12, 5))

# Plot the Time-Domain Signal (Discrete samples)
plt.subplot(1, 2, 1)
plt.stem(t, x) 
plt.title(f"Time Domain (N={N})")
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.grid(True)

# Plot the Frequency-Domain
plt.subplot(1, 2, 2)
plt.stem(freqs, magnitude) 
plt.title("8-Point DFT Magnitude Spectrum")
plt.xlabel("Frequency (Hz)")
plt.ylabel("|X[k]|")
plt.grid(True)

plt.tight_layout()
plt.show()

print(f"Peak found at: {freqs[np.argmax(magnitude[:N//2])]} Hz")