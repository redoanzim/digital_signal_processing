import numpy as np
import matplotlib.pyplot as plt

def manual_dft(x):
    N = len(x)
    X = np.zeros(N, dtype=complex)
    for k in range(N):
        summation = 0
        for n in range(N):
            # Applying Euler's: x[n] * (cos(theta) - j*sin(theta))
            theta = -2j * np.pi * k * n / N
            summation += x[n] * np.exp(theta)
        X[k] = summation
    return X

# --- 1. Signal Definition ---
x = np.array([1, 2, 3, 4, 2, 1]) 
N = len(x)
k_axis = np.arange(N)

# --- 2. Computation ---
X_manual = manual_dft(x)
magnitude = np.abs(X_manual)

# Clean small noise for clean Phase Plot
X_manual_cleaned = X_manual.copy()
X_manual_cleaned[magnitude < 1e-10] = 0 
phase = np.angle(X_manual_cleaned)

# --- 3. Plotting ---
plt.figure(figsize=(10, 8))

# Time Domain Plot
plt.subplot(3, 1, 1)
plt.stem(x, linefmt='g-', markerfmt='go', basefmt='k')
plt.title(r"Time Domain Signal $x[n]$")
plt.grid(True, alpha=0.3)

# Magnitude Spectrum
plt.subplot(3, 1, 2)
plt.stem(k_axis, magnitude, linefmt='r-', markerfmt='ro', basefmt='k')
plt.title(r"Magnitude Spectrum $|X[k]|$")
plt.ylabel("Amplitude")
plt.grid(True, alpha=0.3)

# Phase Spectrum
plt.subplot(3, 1, 3)
plt.stem(k_axis, phase, linefmt='b-', markerfmt='bo', basefmt='k')
plt.title(r"Phase Spectrum $\angle X[k]$ (Radians)")
plt.ylabel("Phase (rad)")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()