import numpy as np
import matplotlib.pyplot as plt

fs = 100  # Sampling frequency
f = 10    # Sine wave frequency

# --- CASE 1: 1.0 Second (Integer Cycles) ---
t1 = np.arange(0, 1.0, 1/fs)
x1 = np.sin(2 * np.pi * f * t1)
m1 = np.abs(np.fft.fft(x1))
freqs1 = np.fft.fftfreq(len(x1), 1/fs)

# --- CASE 2: 0.95 Seconds (Spectral Leakage) ---
t2 = np.arange(0, 0.85, 1/fs)
x2 = np.sin(2 * np.pi * f * t2)
m2 = np.abs(np.fft.fft(x2))
freqs2 = np.fft.fftfreq(len(x2), 1/fs)

# --- CASE 3: 0.95 Seconds + Hamming Window ---
# We use the same x2 signal but multiply by the window
x3 = x2 * np.hamming(len(x2))
m3 = np.abs(np.fft.fft(x3))
freqs3 = np.fft.fftfreq(len(x3), 1/fs)

# --- PLOTTING ---
plt.figure(figsize=(10, 8))

plt.subplot(3, 1, 1)
plt.stem(freqs1[:len(x1)//2], m1[:len(x1)//2])
plt.title('1.0s Duration: Perfect Integer Cycles')

plt.subplot(3, 1, 2)
plt.stem(freqs2[:len(x2)//2], m2[:len(x2)//2])
plt.title('0.95s Duration: Non-Integer Cycles (Leakage)')

plt.subplot(3, 1, 3)
plt.stem(freqs3[:len(x3)//2], m3[:len(x3)//2])
plt.title('0.95s Duration: Hamming Window Applied')

plt.tight_layout()
plt.show()