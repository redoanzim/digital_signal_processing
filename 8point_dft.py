import numpy as np
import matplotlib.pyplot as plt

# Sequence from Question 6 
x = np.array([1, 2, 1, 2, 1, 2, 1, 2])

# Compute 8-point FFT [cite: 66]
X_k = np.fft.fft(x, n=8)
magnitude = np.abs(X_k)

# Use integer bins (k) as the x-axis to match the exam question 
k_bins = np.arange(8)

# Plotting magnitude spectrum
plt.figure(figsize=(8, 4))
plt.stem(k_bins, magnitude, basefmt=" ")
plt.title("8-Point FFT Magnitude Spectrum (Question 6)")
plt.xlabel("Frequency Bin (k)") # Matches X[k] terminology 
plt.ylabel("|X[k]|")
plt.grid(True)
plt.show()

print("FFT Coefficients (X[k]):\n", X_k)